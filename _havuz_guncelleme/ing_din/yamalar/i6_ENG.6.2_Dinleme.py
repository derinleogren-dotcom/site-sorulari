# İngilizce 6 · ENG.6.2_Dinleme
def R(h, cd, ilke, veri, sonuc, **k): return dict(karar="onar", celdiriciler=dict(zip([x for x in "ABCD" if x != h], cd)), ilke=ilke, veri=veri, sonuc=sonuc, **k)
def RS(s, ilke, veri, sonuc, **k): return dict(karar="onar", **s, ilke=ilke, veri=veri, sonuc=sonuc, **k)
def N(kg, alan, neden, kok, s, ilke, veri, sonuc, **k):
    assert "g" in k or "gorsel" in k, kok[:40]
    k.setdefault("uyaran", "metin")
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, **k)
def P(kg, *parts, **k): return dict(karar="onar", kurgu=kg, parts=list(parts), **k)
def ON(kg, alan, neden, kok, *parts, **k):
    assert "g" in k or "gorsel" in k, kok[:40]
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, parts=list(parts), **k)
BT = []; BO = []
T = {
1: N("KG3", "yeni gelenler için hazırlık", "Resimde masa ve nesneler havada; şıkları bariz (hayvanat bahçesi, doğum günü)",
  "In the project lesson, Naz's group is working on something. Listen to Naz: <i>\"OK, I'm drawing the library here, next to the stairs. Mert, can you write the names of the rooms? Good. Now let's colour the canteen green. The new students can hold it in their hands on the first day and find their classrooms easily.\"</i>\n\n**What is Naz's group making?**",
  sec("C", "a map of the school", [
    ("a list of the new students", "'The new students' ifadesini konu sanır; onlar yapılan şeyi kullanacak kişilerdir."),
    ("a plan of the library", "Yalnız ilk cümleyi dinler; kantin, merdiven ve sınıflar da çiziliyor."),
    ("a timetable of the first day", "'On the first day' ifadesine takılır; konuşmada saat ya da ders yoktur.")]),
  "Söylenmeyen konu, bütün ipuçları birlikte kullanılarak bulunur.", "Çizilen yerler: kütüphane, merdiven, kantin; yazılan: oda adları; amaç: sınıfı kolay bulmak.", "Yerleri gösteren ve yol bulduran şey okulun haritasıdır.", gorsel=None),
2: R("D", ["Yüzler ile onlar basamağının yerini değiştirir: three hundred = 300.", "'Twenty' sözcüğünü 'two' gibi duyar; 302 'three hundred and two' diye okunur.", "'Twenty' ile 'twelve' sözcüklerini karıştırır; ikisi de 'twe-' ile başlar."],
  "Üç basamaklı sayı 'yüzler + and + kalan' biçiminde okunur.", "three hundred → 300; and twenty → 20.", "Sayfa numarası 300 + 20 = 320'dir."),
3: R("D", ["'Twenty-third' sözcüğünü 'thirteenth' ile karıştırır; twenty bölümünü kaçırır.", "Aynı duyurudaki öteki tarihi seçer; o tarih bilim şenliğinindir.", "Günü doğru duyar, ayı ikinci cümleden alır."],
  "Tarih, sıra sayısı ile ay adının aynı cümleden birlikte alınmasıyla bulunur.", "'library … twenty-third of September', 'science fair … fifteenth of October'.", "Kütüphane 23 Eylül'de açılır."),
4: R("C", ["II. cümleyi doğrular; 'Then I read' bölümünün III'ü de doğruladığını görmez.", "Pazar sütunundaki yüzmeyi ders çalışma sanır; III'ü de denetlemez.", "'On Sundays, I don't study' cümlesindeki olumsuzluğu kaçırır."],
  "Her cümle hem konuşmayla hem de plandaki sütunla karşılaştırılır.", "Pazar: swimming, no study. Öteki günler: 1st Maths, 2nd storybook.", "I yanlış, II ve III doğrudur."),
5: R("D", ["'First' ile söylenen adımı seçer; eşleşme ilk iştir.", "'Then' ile gelen okuma adımını son adım sanır.", "Soruları yanıtlayınca işin bittiğini düşünür; 'Finally' cümlesini kaçırır."],
  "First, then, after that ve finally sözcükleri adımların sırasını verir.", "I eşleşme, II birlikte okuma, III yazma, IV sınıfa anlatma.", "'Finally, share your answers' adımı IV. resimdir."),
6: RS(sec("D", "II", [("I", "İlk duyduğu sayıyı alır; 450 öykü kitaplarına aittir."), ("III", "Son duyduğu sayıyı alır; 150 çizgi romanlara aittir."), ("II and III", "'Three hundred and one hundred and fifty' bölümünü tek türün sayısı sanır.")]),
  "Duyulan sayı, grafikte aynı değere ulaşan çubukla eşleştirilir.", "storybooks 450 → I; science books 300 → II; comics 150 → III.", "Bilim kitaplarını II. çubuk gösterir."),
7: R("B", ["Çalışma yerini denetlemez; 'I always study at my desk' cümlesi bunu doğrular.", "'Turn off' ifadesini 'açmak' sanır; Elif telefonunu kapatır.", "'I need a quiet room' cümlesiyle bağ kuramaz; bilgi doğrudur."],
  "Doğru olmayan cümle, konuşmayla ve karttaki işaretle çelişen cümledir.", "'Do you study with music?' – 'No, I don't.' Kartta müzik satırı No sütunundadır.", "Elif müzikle çalışmaz; B yanlıştır."),
8: N("KG8", "okul sonrası çalışma grupları", "5 ve 15 ile aynı resim seçme işi; resimlerde nesneler havada",
  "Kerem wants to join a study group and talks to Ms Kaya: <i>\"I need some help with vocabulary work. I play football on Tuesdays, and I can't come before four o'clock.\"</i>\n\n**Which group is the best choice for Kerem?**",
  sec("A", "Group 1", [
    ("Group 2", "Konu ve saate bakar; salı günü futbolu olduğunu kaçırır."),
    ("Group 3", "Konu ve gün uyar; 3.30 saatinin dörtten önce olduğunu atlar."),
    ("Group 4", "Gün ve saat uyar; bu grup sözcük değil dil bilgisi çalışır.")]),
  "Seçilecek grup, konuşmadaki üç koşulu birlikte sağlamalıdır.", "Koşullar: vocabulary, Tuesday olmayan gün, 4.00 ya da sonrası. Grup 1: Thursday, 4.15, word games.", "Üç koşula yalnız Grup 1 uyar.",
  uyaran="tablo", gorsel_islev="Grupların günü, saati ve konusu yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "STUDY GROUPS", ["Group", "Day", "Time", "Work on"], [["Group 1", "Thursday", "4.15", "vocabulary games"], ["Group 2", "Tuesday", "4.15", "vocabulary cards"], ["Group 3", "Thursday", "3.30", "vocabulary cards"], ["Group 4", "Thursday", "4.30", "grammar exercises"]], ilk_gen=0.2, renk="yesil", H=700)),
9: RS(sec("C", "He missed the bus because his alarm didn't ring.", [("He missed the bus because he went back to bed.", "'I woke up late' cümlesinin nedenini kendisi uydurur; neden alarmdır."), ("He was on time for the bus, but the bus was late.", "'Late' sözcüğünü servise bağlar; geç kalan Yusuf'tur."), ("He woke up at seven, but he walked to school.", "Şeritteki 7.00'yi uyanma saati sanır; 7.40'ta uyanmıştır.")]),
  "Neden-sonuç zinciri 'because' ve 'so' ile kurulan olaylardan geriye doğru izlenir.", "Alarm çalmadı → 7.40'ta uyandı → servis 7.45'te gitti → okula 8.50'de geldi.", "Gecikmenin nedeni çalmayan alarm ve kaçan servistir."),
10: R("C", ["Listede ilk söylenen adı ararken Ece'nin satırını okur.", "'Second' ile 'third' sözcüklerini karıştırır; ikinci Kerem'dir.", "Tablonun son satırını okur; dördüncü Yusuf'tur."],
  "Önce konuşmadan kişinin sırası, sonra tablodan o sıranın süresi bulunur.", "Ayşe finished third → 3rd satırı: 1 minute 5 seconds.", "Ayşe'nin süresi 1 dakika 5 saniyedir."),
11: RS(sec("A", "Study for twenty-five minutes, rest for five minutes.", [("Study for three hours, rest for five minutes.", "Molanın kısa olmasına bakar; arada üç saat aralıksız çalışma vardır."), ("Study for five minutes, rest for twenty-five minutes.", "Sürelerin yerini değiştirir; mola çalışmadan uzun olur."), ("Study for twenty-five minutes, then stop for the day.", "Çalışma süresini doğru seçer; mola değil bitiş vardır.")]),
  "Görüşteki iki ölçüt aranır: molalar kısa olmalı ve çalışma sürmeli.", "'Short breaks help me remember more.' 25 dakika çalışma + 5 dakika mola.", "Kısa molalı plan A seçeneğidir."),
12: N("KG2", "misafirli bir hafta", "Tablodaki yanlış hücreyi bulma işi 6.1 ile aynı; piyano-satranç bağlamı yineleniyor",
  "Derya talks about her study routine in a class podcast: <i>\"I normally study in my room after dinner. This week my little cousins are staying with us, so I'm studying at the library right after school. I'm still using my word cards, and I'm still taking a break every twenty minutes.\"</i>\n\n**What is different in Derya's routine this week?**",
  sec("A", "the place and the time", [
    ("the place and the breaks", "Yeri doğru bulur; 'still taking a break' ifadesinin değişmeyeni anlattığını kaçırır."),
    ("the time and the word cards", "Zamanı doğru bulur; 'still using' ifadesini değişiklik sanır."),
    ("the word cards and the breaks", "'Still' ile söylenenleri seçer; bunlar aynı kalan iki şeydir.")]),
  "'Normally' ile 'this week' karşılaştırılır; 'still' aynı kalan işi gösterir.", "Yer: oda → kütüphane. Zaman: yemekten sonra → okuldan hemen sonra. Kart ve mola aynı.", "Değişenler yer ve zamandır.", gorsel=None),
13: N("KG18", "sözcük kartları üzerine görüşler", "Şıkları tek bakışta çözülen farklı sözcük sorusu (beach)",
  "Ms Kaya says, <i>\"Word cards are an effective method.\"</i> Four students talk about the cards:\n\nAli: <i>\"I like them because they are colourful.\"</i>\nNaz: <i>\"Many students in 6B make word cards.\"</i>\nCan: <i>\"Without the cards, I remember eight of twenty words. With the cards, I remember eighteen.\"</i>\nElif: <i>\"I make my cards on Sundays, and it takes an hour.\"</i>\n\n**Which student gives the best evidence for Ms Kaya's idea?**",
  sec("C", "Can", [
    ("Ali", "Beğeniyi kanıt sayar; renkli olması öğrettiğini göstermez."),
    ("Naz", "Çok kişinin kullanmasını kanıt sayar; sonuç hakkında bilgi yoktur."),
    ("Elif", "Harcanan süreyi kanıt sayar; süre yöntemin işe yaradığını göstermez.")]),
  "Bir yöntemin etkili olduğunu en iyi, onunla ve onsuz alınan sonuçların karşılaştırması gösterir.", "Can: kartsız 8/20, kartla 18/20 sözcük.", "Ölçülebilir karşılaştırma yapan öğrenci Can'dır.", gorsel=None),
14: RS(sec("B", "230", [("250", "Kızların toplamını bulur, okul sayısından çıkarmayı unutur."), ("295", "Yalnız ilk üç sınıfın kızlarını toplar: 480 − 185."), ("480", "Konuşmada duyduğu sayıyı yazar; bu bütün öğrencilerin sayısıdır.")]),
  "Erkek sayısı, duyulan toplamdan tablodaki kız sayısı çıkarılarak bulunur.", "Kızlar: 60 + 65 + 60 + 65 = 250. Okul: four hundred and eighty = 480.", "480 − 250 = 230 erkek öğrenci vardır."),
15: N("KG15", "kütüphanede kitap arama", "5 ve 8 ile aynı resim seçme işi; şıklar tek sözcükle çözülüyor",
  "Ayşe is looking for the book \"The Night Train\". The librarian says: <i>\"We have two copies. The old one is number three hundred and seven, but Can is reading it now. You can take the new one. Its number is two hundred and fifty-seven.\"</i>\n\n**Which shelf does Ayşe go to?**",
  sec("B", "Shelf II", [
    ("Shelf I", "'Fifty' sözcüğünü 'fifteen' gibi duyar ve 217'yi arar."),
    ("Shelf III", "Onlar ile birler basamağının yerini değiştirir ve 275'i arar."),
    ("Shelf IV", "İlk söylenen 307'yi alır; o kitap şu anda Can'dadır.")]),
  "Önce hangi kitabın alınabileceği, sonra numarasının hangi rafa düştüğü bulunur.", "Yeni kitap: two hundred and fifty-seven = 257; II. raf 250–274.", "Ayşe II. rafa gider.",
  uyaran="tablo", gorsel_islev="Rafların numara aralıkları yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "LIBRARY · STORYBOOKS", ["Shelf", "Book numbers"], [["Shelf I", "200 – 249"], ["Shelf II", "250 – 274"], ["Shelf III", "275 – 299"], ["Shelf IV", "300 – 349"]], ilk_gen=0.4, renk="turuncu", H=680)),
16: RS(sec("A", "Ece felt confident because she studied regularly.", [("Ece felt nervous because she studied only on Friday.", "Tablodaki sınav gününü tek çalışma günü sanır; her gün tik vardır."), ("Ece felt relaxed because the quiz had fourteen questions.", "'Forty' ile 'fourteen' sayılarını karıştırır; sınav 40 sorudur."), ("Ece felt proud because she studied for forty minutes.", "Soru sayısını çalışma süresi sanır; çizelgede 30 dakika yazar.")]),
  "Mesajdaki duygu ile çizelgedeki alışkanlık arasında neden-sonuç ilişkisi kurulur.", "Çizelge: pazartesi–cuma her gün 30 dakika. Mesaj: 'so I wasn't nervous', 'proud'.", "Düzenli çalışma Ece'ye güven vermiştir."),
17: N("KG9", "sunum günü mesajı", "Şıkları ilgisiz (büyükanne, tatil); belgeye bakmadan çözülüyor",
  "Ece is ill today. Her friend Selin leaves a voice message: <i>\"Hi Ece! We're giving our talks on the twenty-first of November in Room 12. Every group has a different task: a poster, a dialogue or a quiz. You're in Group 3 with me and Emre. Ms Kaya is choosing the tasks this afternoon. Get well soon!\"</i> Ece wants to start her work this evening.\n\n**Which question does Ece still need to ask Selin?**",
  sec("C", "Which task does our group have?", [
    ("Which day are the talks?", "'The twenty-first of November' bilgisini kaçırır; tarih mesajda vardır."),
    ("Which group am I in?", "'You're in Group 3' cümlesini duymaz; grubu bellidir."),
    ("Where are we giving the talks?", "'In Room 12' bilgisini kaçırır; yer mesajda söylenmiştir.")]),
  "Sorulacak soru, işe başlamak için gereken ama mesajda bulunmayan bilgiyi ister.", "Var olanlar: tarih, oda, grup numarası, grup üyeleri. Eksik: Grup 3'ün görevi.", "Ece grubunun hangi görevi aldığını sormalıdır.", gorsel=None),
18: N("KG1", "sayı kartı oyunu", "2 ile aynı 'duyduğun sayıyı seç' işi; görselde yalnız şıkların yinelemesi var",
  "In a number game, there are four cards on the desk: 375, 385, 390 and 395. Mert holds one of them and gives two clues: <i>\"My number is more than three hundred and eighty-five. When you say it, the last word is 'five'.\"</i>\n\n**Which number is on Mert's card?**",
  sec("D", "395", [
    ("375", "Yalnız ikinci ipucunu kullanır; 375, 385'ten küçüktür."),
    ("385", "'More than' ifadesini 'eşit de olabilir' diye anlar."),
    ("390", "Yalnız ilk ipucunu kullanır; 390 'ninety' sözcüğüyle biter.")]),
  "Aranan kart iki ipucunu aynı anda sağlayan karttır.", "385'ten büyük olanlar: 390, 395. 'Five' ile biten: three hundred and ninety-five.", "Mert'in kartı 395'tir.", gorsel=None),
19: R("B", ["'Morning' sözcüğünü en son duyar ve onu çoğunluk sanır; o grup üç kişidir.", "Yedi sayısını doğru duyar, yanlış zamana bağlar; onlar yemekten sonra yapar.", "Yirmi sayısını doğru duyar, ikinci zaman ifadesine bağlar."],
  "Anket sonucunda her sayı, aynı cümledeki zaman ifadesiyle eşleştirilir.", "Okuldan hemen sonra 20, yemekten sonra 7, sabah 3; toplam 30.", "30 öğrencinin 20'si, yani çoğu, ödevini okuldan hemen sonra yapar."),
20: R("A", ["'Thirty-first' ile 'thirteenth' sözcüklerini karıştırır.", "'Thirty' bölümünü duyar, 'first' bölümünü kaçırır; 30th 'thirtieth' diye okunur.", "'First' bölümünü duyar, 'thirty' yerine 'twenty' yazar."],
  "Birleşik sıra sayısında yalnız son bölüm sıra bildirir ve rakama iki harfle eklenir.", "thirty-first → 30 + first → 31 + st.", "Nota '31st' yazılır."),
}
O = {
1: P("KG7",
  ("Write the numbers for storybooks, comics and science books in words.", "three hundred / two hundred / one hundred", 3, (2, "Sayılardan ikisini doğru yazan cevap 2 puan; birini doğru yazan cevap 1 puan alır.")),
  ("Write which type of book is the most popular. Explain how you know.", "Storybooks are the most popular because students read three hundred storybooks. It is the biggest number.", 3, (1, "Yalnız \"Storybooks\" yazıp sayıya ya da çubuğa dayanmayan cevap 1 puan alır."))),
2: P("KG2",
  ("Write what Yusuf does at half past four.", "He does his homework.", 2, (1, "\"do homework\" gibi özne ya da -s eki eksik cevap 1 puan alır.")),
  ("Write how long he reads after dinner.", "He reads for thirty minutes.", 2, (1, "Yalnız \"thirty\" yazıp süre birimini belirtmeyen cevap 1 puan alır.")),
  ("Compare your routine with Yusuf's. Write one difference.", "I do my homework after dinner, but Yusuf does it at half past four.", 3, (1, "Yalnız kendi rutinini yazıp Yusuf'unkiyle karşılaştırmayan cevap 1 puan alır."))),
3: P("KG7",
  ("Write the names for the three places on the podium.", "1st Kerem, 2nd Ece, 3rd Yusuf", 3, (1, "Her doğru yer 1 puandır; 2nd ile 1st basamağının yerini karıştıran cevap 1 puan alır.")),
  ("Complete the sentence with a word: \"Ayşe finishes in the ____ place.\" Explain why her name isn't on the podium.", "fourth. The podium is only for the first three students.", 3, (1, "Yalnız \"fourth\" yazıp nedenini açıklamayan ya da \"four\" yazan cevap 1 puan alır."))),
4: ON("KG18", "okuma yöntemi üzerine podcast", "16. testle aynı konuşma ve aynı soru yineleniyor",
  "Deniz talks about a reading method in a school podcast: <i>\"My brother and I read aloud in turns every evening. He reads one page, and I read the next page. When one of us reads a word wrongly, the other stops and helps. Our first book takes ten evenings. Our second book is as long as the first one, but it takes only six evenings.\"</i>",
  ("Write how Deniz and her brother read together.", "They read aloud in turns. He reads one page, and she reads the next page.", 2, (1, "Yalnız \"They read a book\" yazıp sırayla okuduklarını belirtmeyen cevap 1 puan alır.")),
  ("Write what they do when one of them makes a mistake.", "The other one stops and helps.", 2, (1, "\"They stop\" yazıp yardım ettiklerini belirtmeyen cevap 1 puan alır.")),
  ("Decide if this method is effective for them. Give evidence from the podcast.", "Yes, it is effective. The first book takes ten evenings, but the second book takes only six evenings.", 4, (2, "Yöntemin etkili olduğunu söyleyip gece sayılarını kanıt göstermeyen cevap 2 puan alır.")),
  gorsel=None),
5: P("KG3",
  ("Write three words you expect to hear in the video.", "experiment, microscope, test tube (konuya uygun başka sözcükler de kabul edilir: laboratory, scientist, plant)", 3, (1, "Her uygun sözcük 1 puandır; \"book, pen\" gibi her derste geçebilecek sözcükler sayılmaz.")),
  ("Write one question you want the video to answer. Explain why this question is suitable for the title.", "What experiment do the students do? It is suitable because the title says \"Science Lesson\".", 3, (2, "Konuya uygun soruyu yazıp başlıkla ilişkisini açıklamayan cevap 2 puan alır."))),
}
