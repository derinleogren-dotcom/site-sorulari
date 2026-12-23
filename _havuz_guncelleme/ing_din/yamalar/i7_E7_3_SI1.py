# İngilizce 7 · E7.3.SI1
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, zorluk=None, tip=None, istem=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran,
             gorsel_kaynak=None, cizim_tarif=None, tip=tip or ("Görselli · " if g else "Bağlam · ") + alan, kok_tipi="olumlu", **k)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    if zorluk: d["zorluk"] = zorluk
    if istem: d["istem"] = istem
    return d
def onar(a, b, c, harf, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = []
BO = []
T = {
1: onar("Yanıtta bir tarih varken yer soran bir soru seçer.", "Yaş ile doğum tarihini karıştırır; yanıtta sayı değil tarih vardır.", "Tarih bildiren yanıtı meslek sorusuyla eşler.", "C",
  veri="Kızın yanıtı 'On 5 April 2013. And you?' biçimindedir; tarih doğumla ilgili bir 'when' sorusu ister."),
2: onar("Yılı doğru bulur ama geçmiş olay için geniş zaman kullanır.", "Dükkânı açtığı 1987 yılını evlilik yılı sanır.", "Liseyi bitirdiği 1976 yılını evlilik yılı sanır.", "A"),
3: yen("KG9", "veterinerin soruları", "2, 10, 19 ve O1 ile aynı yaşam zaman çizelgesi",
  "Lara takes her cat, Boncuk, to the vet and says: \"Boncuk is ill. She is three years old. She didn't eat anything this morning. Her last meal was some fish yesterday evening, and she started to cough last night.\" The vet has a list of things to learn before he helps the cat.\n\n**Which question should the vet ask Lara?**",
  sec("B", "When was her last visit to a vet?", [("When did she start to cough?", "Lara 'last night' diyerek bunu söylemiştir."), ("When was her last meal?", "Kedinin dün akşam balık yediği bilgisini kaçırır."), ("How old is your cat?", "Kedinin üç yaşında olduğu ilk cümlelerde söylenmiştir.")]),
  "Listedeki her satır için Lara'nın sözlerinde bilgi aranır; bilgisi olmayan satır sorulur.", "Age: three; last meal: yesterday evening; start of the cough: last night. Last visit to a vet söylenmedi.", "Veteriner son muayene zamanını sormalıdır.",
  lambda y: F.belge(y, "Before you help a cat", "1. age\n2. last meal\n3. start of the illness\n4. last visit to a vet", ust="Pet Clinic · Dr Uzun's list", boy=44, renk="#2A9D8F"), "liste", "Veterinerin hangi bilgilere gerek duyduğu yalnız listededir."),
4: onar("Kısa yanıtı olumlu verir; müze kapalı olduğu için gitmemişlerdir.", "Anlamı doğru kurar ama 'did' sorusunu 'were' ile yanıtlar.", "Hem yardımcı fiili hem de anlamı yanlış seçer.", "A"),
5: onar("III. sorudaki 'usually' sözcüğüne bakmaz; soru bugünkü alışkanlığı sorar.", "II'yi doğru bulur, 'do you usually' ile sorulan III'ü geçmiş sanır.", "IV'ü doğru bulur, III'teki geniş zamanı görmez.", "D"),
6: onar("Doğum sorusunu seçer; onun yanıtı 1938'dir.", "Yer soran bir soruya yıl ile yanıt verilebileceğini sanır.", "Meslek sorusuna yıl ile yanıt verilebileceğini sanır.", "A"),
7: onar("Sıklık soran bir soruyu seçer; yanıtta belirli bir yıl vardır.", "Rize fotoğrafının yılına bakmaz; orası 2023 ve üç gündür.", "Evet/hayır sorusu seçer; yanıtta 'yes' ya da 'no' yoktur.", "B"),
8: onar("Soruda 'did' yardımcı fiilini kullanmayı unutur.", "'Did' geldiği hâlde fiili geçmiş biçimde bırakır.", "'Do' ile geçmiş zaman fiilini aynı soruda birleştirir.", "B",
  veri="Geçmişteki bir başlangıç soruluyor: When + did + you + start.", sonuc="Doğru soru 'When did you start learning English?' cümlesidir."),
9: yen("KG15", "evde bulunamayan kargo", "6, 16 ve O3 ile aynı ünlü kişi bilgi kartı",
  "Mr Işık finds this note on his door, and he calls the post office about it.\n\n<i>Officer: When did our driver come to your house?\nMr Işık: ______</i>\n\n**Which answer should Mr Işık give?**",
  sec("D", "He came on Tuesday afternoon.", [("He comes on Tuesday afternoon.", "Günü doğru okur ama geçmiş bir olayı geniş zamanla anlatır."), ("He came on Tuesday morning.", "Nottaki 2.30 p.m. saatini öğleden önce sanır."), ("He came to 12 Park Street.", "'When' sorusunu 'where' sorusu gibi yanıtlar.")]),
  "Soru geçmişteki bir zamanı sorar; yanıt hem nottaki güne ve saate hem de geçmiş zamana uymalıdır.", "Not: Tuesday, 4 June, 2.30 p.m. → Tuesday afternoon; fiil: came.", "He came on Tuesday afternoon.",
  lambda y: F.afis(y, "SORRY, WE MISSED YOU!", [("Address", "12 Park Street"), ("Day", "Tuesday, 4 June"), ("Time", "2.30 p.m."), ("Your packet", "at the post office")], ana_ikon="telgraf", renk="#C9791B", alt="Please call us: 0 312 000 00 00", boy=42), "not", "Sürücünün geldiği gün ve saat yalnız kapıdaki nottadır."),
10: yen("KG4", "asansörde kalan komşu", "2, 3, 19 ve O1 ile aynı yaşam zaman çizelgesi",
  "Pelin interviews her neighbour for the building's newsletter, but one answer in her text is wrong.\n\n<i>(I) When did the lights go out? – At nine o'clock last night.\n(II) Where were you at that time? – I was in the lift!\n(III) How long did you stay there? – Last Monday evening.\n(IV) Who opened the door? – Two firefighters.</i>\n\n**Which answer does NOT match its question?**",
  sec("C", "III", [("I", "'When' sorusuna saatle yanıt verilebileceğini düşünmez."), ("II", "'Where' sorusunun yanıtının bir yer olduğunu görmez."), ("IV", "'Who' sorusunun yanıtının kişiler olduğunu görmez.")]),
  "Her soru sözcüğü belirli bir bilgi türü ister: when zaman, where yer, how long süre, who kişi.", "III. soru süre sorar; 'Last Monday evening' ise süre değil zamandır. Uygun yanıt 'For forty minutes' gibi olurdu.", "Sorusuyla uyuşmayan yanıt III'tür."),
11: onar("Defne 'last week' diyerek zamanı söylediği hâlde yeniden sorar.", "İlk ziyaret olduğunu duymaz, alışkanlık sorusu sorar.", "Geçen haftaki geziyi şu anda oluyor sanır.", "D"),
12: yen("KG7", "tren biletini okuma", "4 ile aynı müze gezisi, SP1'deki heykel resmiyle aynı sahne",
  "Doruk finds an old train ticket in his coat, and his sister asks, \"When did you go to Ankara?\"\n\n**What should Doruk say?**",
  sec("A", "On the third of March, at quarter past nine.", [("On the third of March, at quarter to nine.", "9.15'i 'quarter to nine' diye okur; o saat 8.45'tir."), ("On the third of May, at quarter past nine.", "Ay numarası olan 03'ü mayıs sanır."), ("On the thirteenth of March, at quarter past nine.", "'Third' ile 'thirteenth' sözcüklerini karıştırır.")]),
  "Biletteki sayılar sözle anlatıma çevrilir: gün sıra sayısıyla, 15 dakika 'quarter' ile söylenir.", "Bilet: 03.03.2025, 09.15 → the third of March, quarter past nine.", "Hem tarihi hem saati doğru söyleyen A'dır.",
  lambda y: F.afis(y, "TRAIN TICKET", [("From", "Eskişehir"), ("To", "Ankara"), ("Date", "03.03.2025"), ("Time", "09.15")], ana_ikon="tren", renk="#2F5D8A", boy=44), "bilet", "Yolculuğun tarihi ve saati yalnız bilettedir."),
13: onar("Yanıtı sorusundan önce söyletir.", "Neyin öğrenildiği belli olmadan 'Who taught you?' diye başlar.", "İki soruyu art arda koyup yanıtları kaydırır.", "C",
  veri="2. sorunun yanıtı yıl bildiren 1; 3. sorunun yanıtı kişi bildiren 4. cümledir."),
14: yen("KG8", "sıcak koltuk oyunu", "L1'deki Naim Süleymanoğlu bilgileriyle ve 2, 19 ile aynı zaman çizelgesi",
  "In the \"Hot Seat\" game, students write question cards for a classmate. The teacher shows the rules and chooses only one of these cards.\n\n**Which card follows all the rules?**",
  sec("D", "What did you do on your last birthday?", [("What do you do in the evenings?", "Geniş zamanda bir alışkanlık sorar; kural geçmişi ister."), ("Did you go abroad last summer?", "Geçmişi ve zamanı uygundur ama evet/hayır ile yanıtlanır."), ("What was your favourite toy?", "Geçmişi sorar ama belirli bir zaman söylemez.")]),
  "Üç kural her karta uygulanır: geçmiş zaman, belirli zaman, evet/hayır sorusu olmaması.", "D: did → geçmiş; on your last birthday → belirli zaman; What → evet/hayır sorusu değil.", "Bütün kurallara uyan kart D'dir.",
  lambda y: F.afis(y, "HOT SEAT · RULES", ["Ask about the past.", "Say a definite time.", "Don't ask yes / no questions."], ana_ikon="kupa", renk="#8E44AD", boy=46), "kural", "Kartların uyması gereken kurallar yalnız afiştedir.", "zor"),
15: onar("Pazartesi herkes sınıftayken şu anki yeri soran soruyu seçer.", "Grafik tek bir hafta sonunu gösterirken alışkanlık sorusu seçer.", "Geçen hafta sonuna ait grafiği gelecek planı sanır.", "B"),
16: onar("Yanıtı 2009 olan soruyu meslek sorusu sanır.", "Yanıtı İstanbul olan yer sorusunu seçer.", "2009'da ölen birinin mesleğini şimdiki durumla sorar.", "C"),
17: onar("'A long time ago' ifadesinin kesin bir tarih olmadığını görmez.", "'Usually' ile bir alışkanlık anlatır; belirli zaman vermez.", "Gelecekte kazanmayı istediği madalyayı anlatır.", "D",
  secenekler=["I won it a long time ago, but I don't remember the day.", "I usually win my medals in summer, because I run better then.", "I'm going to win another medal at the next championship.", "I won it on 12 July 2019, at the European Championship."],
  veri="'On 12 July 2019' gün, ay ve yılı söyler; öteki yanıtlarda kesin bir geçmiş zaman yoktur.",
  sonuc="Kesin bir tarih veren tek yanıt D'dir."),
18: onar("'When' ile sorulan kamp zamanına 'Last summer' yanıtı uyar.", "Kuzenlerini ziyaret zamanı 'Last summer' ile yanıtlanabilir.", "Son tatilin zamanı 'Last summer' ile yanıtlanabilir.", "A",
  veri="'How often' sıklık sorar: once a year, every summer gibi bir yanıt ister; 'Last summer' tek bir zamandır."),
19: yen("KG5", "geciken uçak", "2, 3, 10 ve O1 ile aynı yaşam zaman çizelgesi",
  "Ece and her father flew from Van to İzmir last Friday. The flight usually takes two hours. In the evening, her grandma asks on the phone, \"What time did you arrive?\"\n\n**What does Ece say, according to the airport screen?**",
  sec("C", "We arrived at seven o'clock.", [("We arrived at five o'clock.", "Uçağın kalktığı yeni saati varış saati sanır."), ("We arrived at six o'clock.", "İki saati eski kalkış saatine ekler; bir saatlik gecikmeyi unutur."), ("We arrived at eight o'clock.", "Uçuş süresini iki yerine üç saat sayar.")]),
  "Kalkış saati değişince varış saati de aynı süre kadar değişir.", "Ekran: old time 16.00, new time 17.00. Uçuş süresi iki saat: 17.00 + 2 = 19.00.", "19.00, yani seven o'clock.",
  lambda y: F.tablo(y, "VAN AIRPORT · Friday departures", ["To", "Old time", "New time"], [["Ankara", "15.30", "15.30"], ["İzmir", "16.00", "17.00"], ["Antalya", "16.45", "18.00"]], renk="#1F3A5F", boy=42), "ekran", "Uçağın yeni kalkış saati yalnız havaalanı ekranındadır."),
20: yen("KG17", "ıslak ayakkabılar", "4, O2 ve SP1'deki 'How was your weekend?' konuşmasıyla aynı durum",
  "Oya sees Can in front of the school early in the morning.\n\n<i>Oya: Can, your shoes are very wet! What happened?\nCan: ______\nOya: Oh no! Did you catch her?\nCan: Yes. She was under a car, and she was wet, too.</i>\n\n**Which sentence completes the conversation?**",
  sec("B", "I ran after my cat in the rain this morning.", [("I always feed my cat before school.", "Bir alışkanlık anlatır; ayakkabıların neden ıslandığını açıklamaz."), ("I'm going to look for my cat after school.", "Gelecek planı söyler; kedi zaten yakalanmıştır."), ("I took my cat to the vet last week.", "Geçmiş zamandır ama geçen haftaki olay bu sabahki ıslaklığı açıklamaz.")]),
  "Boşluk hem önceki soruyu yanıtlamalı hem de sonraki 'Did you catch her?' sorusuna neden olmalıdır.", "Wet shoes → rain; catch her → ran after my cat; 'this morning' olayın zamanıdır.", "Zinciri tamamlayan cümle B'dir."),
}
O = {
1: dict(karar="onar", kurgu="KG6", parts=[
  ("Write Ali's question for this answer: \"In 1953.\"", "When were you born?", 3, (1, "Doğru soru sözcüğünü yazıp \"When you were born?\" gibi sırası yanlış bir cümle kuran cevap 1 puan alır.")),
  ("Write Ali's question for this answer: \"In 1979. It was in Kayseri.\"", "When did you open your shoe shop?", 3, (1, "\"When did you opened…?\" gibi fiili yanlış bırakan cevap 1 puan alır.")),
  ("Ali wants to ask, \"How long did you work as a shoemaker?\" Write Grandpa Hasan's answer. Explain it with two years from the timeline.", "I worked for forty-four years because I started in 1971 and retired in 2015.", 4, (2, "İki yılı doğru yazıp süreyi yanlış hesaplayan cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG17", parts=[
  ("Write question (1).", "Where did you go (last summer)?", 3, (1, "Doğru soru sözcüğünü seçip \"Where you went\" yazan cevap 1 puan alır.")),
  ("Write question (2).", "Who did you go with?", 3, (1, "\"Who\" sözcüğünü seçip yardımcı fiili yazmayan cevap 1 puan alır.")),
  ("Write answer (3). Give a reason for it.", "Yes, I did, because the lake was beautiful.", 4, (2, "Doğru kısa yanıtı yazıp neden belirtmeyen cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG15", parts=[
  ("Write a question about Mrs Doğan's birthplace and answer it.", "Where was she born? – She was born in Kastamonu.", 3, (1, "Soru ile yanıttan yalnız birini doğru yazan cevap 1 puan alır.")),
  ("Write a question about the school library and answer it.", "When did she open the school library? – She opened it in 1978.", 3, (1, "Soru ile yanıttan yalnız birini doğru yazan cevap 1 puan alır.")),
  ("A student wants to ask Mrs Doğan, \"Did you work at our school in 1975?\" Write her answer and explain it with the card.", "No, I didn't, because I came to this school in 1976.", 4, (2, "\"No, I didn't\" yazıp 1976 bilgisini kullanmayan cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG7", parts=[
  ("Write the year when you started primary school. Use a full sentence.", "I started primary school in 2019.", 3, (1, "Yılı yazıp cümleyi geçmiş zamanla kurmayan cevap 1 puan alır.")),
  ("Write where you were last Sunday and what you did there.", "I was at my uncle's house, and we played chess.", 3, (1, "Yer ile etkinlikten yalnız birini geçmiş zamanla yazan cevap 1 puan alır.")),
  ("Now ask your teacher a question about her past, too. Use a definite time and explain why you want to know.", "What did you do last summer? I want to know because I like travel stories.", 4, (2, "Belirli zamanlı doğru bir soru yazıp nedenini açıklamayan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG8", parts=[
  ("Write three questions for your grandparent. Use a definite past time in each question.", "When did you start school? Where did you live in 1975? What did you do on your tenth birthday?", 6, (4, "Belirli zamanlı yalnız iki doğru soru yazan cevap 4 puan alır.")),
  ("Choose the best question for the class project. Explain your choice.", "\"Where did you live in 1975?\" is the best because we can learn about old houses and streets.", 4, (2, "Bir soru seçip projeyle ilgili bir neden yazmayan cevap 2 puan alır."))]),
}
