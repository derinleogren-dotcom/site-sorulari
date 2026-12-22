# İngilizce 6 · ENG.6.4_Konusma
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
1: R(sec("B", "Short notes about the job, workplace and routine", [("A long text about the job, workplace and routine", "Karttaki 'Don't read a long text!' uyarısını gözden kaçırır."), ("Short notes about her own school day", "'Daily routine' ifadesini kendi günü sanır; konu annesinin işidir."), ("A list of all the jobs in her family", "'A Family Member's Job' başlığında tek kişi istendiğini atlar.")]),
  "Konuşma hazırlığı, görev kartındaki konulara ve ipucuna uygun olmalıdır.", "Kart: the job, the workplace, the daily routine; 'Prepare short notes.'", "Ece bu üç konu için kısa notlar hazırlamalıdır.", kurgu="KG15"),
2: R(sec("D", "What does your father do?", [("Where does your father work?", "İş yerini sorar; formda istenen bilgi 'job', yani meslektir."), ("What does your mother do?", "Formda dolu olan satırı sorar; annenin mesleği 'nurse' yazılı."), ("When does your father start work?", "Mesleği değil çalışma saatini sorar; formda saat satırı yok.")]),
  "Eksik bilgi önce formda bulunur, sonra o bilgiyi isteyen soru seçilir.", "Boş satır: 'Father's job: ?' Meslek 'What does … do?' ile sorulur.", "Kerem'in sorması gereken soru D'dir.", kurgu="KG9"),
3: R(sec("B", "She works at a bank in the city centre.", [("She starts work at nine in the morning.", "Kartın son satırını okur; 'Where' saat değil yer sorar."), ("She is a bank clerk, and she likes it.", "Mesleği söyler; soru iş yerini soruyor."), ("Yes, she does. She works every day.", "Soru sözcüğüyle başlayan soruya 'yes' ile cevap verir.")]),
  "'Where' ile başlayan soruya yer bildiren cevap verilir.", "Kart: 'Workplace: a bank in the city centre'.", "Sorunun ve kartın birlikte gerektirdiği cevap B'dir.", kurgu="KG15"),
4: R({"B": "Konuşmayı cevapla başlatır; 'He's a pilot' bir soruya verilen cevaptır.", "C": "'Wow!' tepkisini meslek söylenmeden önceye koyar.", "D": "'Yes, he flies …' cevabını, sorusu sorulmadan önce söyletir."},
  "Her cevap kendi sorusundan hemen sonra gelir; tepki de duyulan bilgiden sonradır.", "3 (soru) → 1 (meslek) → 2 (tepki ve yeni soru) → 4 (cevap).", "Doğru sıra 3 – 1 – 2 – 4'tür.", kurgu="KG17"),
5: R(sec("B", "My cousin wants to be a pilot.", [("Firefighters work at fire stations.", "'Where do firefighters work?' sorusunun cevabı olduğunu fark etmez."), ("They put out fires and save people.", "'Put out fires' ifadesini bilmediği için konu dışı sanır."), ("I want to be brave and help people.", "Slayttaki 'Why do I want this job?' sorusunu okumaz.")]),
  "Sunumdaki her cümle, slayttaki sorulardan birine cevap vermelidir.", "Sorular: itfaiyeciler nerede çalışır, her gün ne yapar, bu işi neden istiyorum.", "Kuzenin istediği meslek bu soruların hiçbirine cevap değildir.", kurgu="KG15",
  kok="Kerem is presenting \"My Dream Job: Firefighter\" with this slide.\n\n**Which sentence does NOT answer a question on the slide?**"),
6: R(sec("A", "There's a hospital across the street. Look, it's on the right.", [("Doctors work at hospitals, and they usually wear white coats.", "Doktor hakkında bilgi verir ama yer göstermez."), ("There's a hospital in the next town. You can go there by bus.", "Resimde yakında duran hastaneyi görmez."), ("My doctor is very friendly, and she always answers my questions.", "'Doctor' sözcüğüne bakıp kendi doktorunu anlatır.")]),
  "Yol soran kişiye en yararlı cevap, bulunduğu yere göre yeri tarif eder.", "Resimde Zeynep, yolun karşısında sağdaki hastaneyi gösteriyor.", "Adama en çok yardım eden cevap A'dır.", kurgu="KG15"),
7: R(sec("B", "When does she sleep?", [("Where does she work?", "'Workplace: Şehir Hospital' satırını okumaz; bu bilgi kartta var."), ("When does she start work?", "'8 p.m. – 8 a.m.' bilgisinin başlama saatini verdiğini görmez."), ("What does she do?", "Ayşe'nin söylediği 'My mum is a nurse' cümlesini kaçırır.")]),
  "İyi bir devam sorusu, söylenmemiş ve kartta bulunmayan bilgiyi ister.", "Kartta iş, iş yeri ve çalışma saati var; 'Sleeps: ?' boş.", "Eksik bilgiyi soran cümle 'When does she sleep?' cümlesidir.", kurgu="KG9"),
8: N("KG8", "bir dakikalık konuşma notu", "Tarladaki çiftçi resmi dört birimde yineleniyor; öteki şıklar resimle ilgisizdi",
  "Can is going to talk about his dad's job for one minute. Ms Kaya says, \"Don't write full sentences on your note card. Write key words about the job, the workplace and the time.\"\n\n**Which note card follows Ms Kaya's advice?**",
  sec("D", "Dad: cook – hotel by the lake – 4 p.m. to midnight", [("My dad is a cook, and he works at a hotel by the lake.", "Tam cümle yazar; saat bilgisini de unutur."), ("Dad: very good cook – soup, fish, cakes – yummy!", "Kısa sözcükler kullanır ama iş yerini ve saati yazmaz."), ("Dad: hotel by the lake – blue door – twenty rooms", "Yalnız iş yerini ayrıntılı yazar; mesleği ve saati atlar.")]),
  "Konuşma notu, istenen bilgileri anahtar sözcüklerle ve eksiksiz verir.", "Üç bilgi gerekli: meslek (cook), iş yeri (hotel), saat (4 p.m. to midnight).", "Üçünü de kısa sözcüklerle veren kart D'dir.",
  uyaran="metin"),
9: R(sec("D", "I understand. Maybe you can video-call him every evening.", [("My dad works in an office very near our home.", "Kendi babasından söz eder; bu Yusuf'u daha çok üzebilir."), ("You're lucky! Your house is quiet in the evenings.", "Yusuf'un 'I miss him a lot' sözündeki üzüntüyü anlamaz."), ("Which city does he work in? Is it big?", "Bilgi ister; duyguyu anladığını göstermez.")]),
  "Üzgün birine verilen yanıt, duygusunu anladığını gösterir ve yardımcı olur.", "Yusuf: 'My dad works in another city now. I miss him a lot.'", "Hem anlayış hem öneri içeren yanıt D'dir.", kurgu="KG8"),
10: R(sec("A", "Most students want to live in a detached house.", [("Most students want to live in a flat.", "İlk sıradaki sütunu en uzun sanır; flat 7 kişidir."), ("Fewer students chose a flat than a wooden house.", "'Fewer' yönünü ters kurar; 7, 4'ten fazladır."), ("Seven students want to live in a wooden house.", "Flat sütununun sayısını yandaki sütuna yazar.")]),
  "Grafik sözlü anlatılırken sayılar ve karşılaştırma yönü doğru olmalıdır.", "detached house 12, flat 7, wooden house 4 öğrenci.", "En çok seçilen ev müstakildir; A cümlesi doğrudur.", kurgu="KG7"),
11: R({"A": "Profildeki 'farm animals' bilgisini okumadan III'ü doğru sayar.", "C": "'Loves animals' maddesini öneriye dönüştüremez, I'i atlar.", "D": "Profille çelişen III. öneriyi de uygun sayar."},
  "Öneri, meslek profilinde yazan özelliklerle uyuşmalıdır.", "Profil: 'loves animals' → I. 'studies Science at university' → II. 'works with cats, dogs and farm animals' → III çelişir.", "Profile uyan öneriler I ve II'dir.", kurgu="KG15",
  kok="Your cousin wants to be a vet. You read a job profile together, and then you give her advice.\n\nI. You should love animals.\nII. You should study Science hard.\nIII. You shouldn't go near cows and sheep.\n\n**Which pieces of advice match the job profile?**"),
12: N("KG8", "eve gelen konuk", "Kısa cevap (Yes, they do) Dil Bilgisi T5'te de vardı; programdaki günlük kalıplar hiç yoktu",
  "Kerem's new neighbour, Bora, visits his home for the first time. Bora is standing in the entrance with his coat on, and he looks shy. Kerem wants him to feel comfortable.\n\n**What should Kerem say to Bora?**",
  sec("C", "Please make yourself at home!", [("Keep that secret in the family, please!", "'Family' sözcüğüne bakıp kalıbı seçer; bu söz sır saklatmak içindir."), ("Can you lend me a hand, please?", "Kibar bir söz seçer ama konuktan yardım istemiş olur."), ("My father works all hours!", "Evdekileri tanıttığını düşünür; bu söz babasının çok çalıştığını anlatır.")]),
  "'Make yourself at home' konuğun kendini evinde gibi hissetmesi için söylenir.", "Bora ilk kez geliyor ve çekingen; Kerem onu rahatlatmak istiyor.", "Uygun söz 'Please make yourself at home!'dur.",
  uyaran="metin"),
13: R(sec("A", "Excuse me, what does an architect do?", [("Excuse me, what time does your talk start?", "Saatin afişte yazdığını görmez (10.30)."), ("Excuse me, where is your talk?", "'Place: school hall' satırını okumaz."), ("Excuse me, what is your name?", "Konuşmacının adı afişte yazılıdır: Mr Kaan Er.")]),
  "Sorulacak soru, afişte bulunmayan ve gerçekten bilinmeyen bilgiyi ister.", "Afişte ad, meslek adı, saat ve yer var; 'architect'in ne iş yaptığı yazmıyor.", "Ali A sorusunu sormalıdır.", kurgu="KG9"),
14: R(sec("C", "I think being a doctor is difficult but important.", [("I think being a doctor is difficult and tiring.", "Çiftçi için yazılan 'tiring' görüşünü doktora ekler."), ("I think being a farmer is difficult but exciting.", "Üç satırdaki sıfatları karıştırır; çiftçi için yalnız 'tiring' yazıyor."), ("I think being a pilot is important but tiring.", "Pilot satırındaki 'exciting' sıfatını okumaz.")]),
  "Görüş cümlesindeki meslek ve sıfatlar aynı satırdan alınır.", "doctor: difficult, important; pilot: exciting; farmer: tiring.", "Tabloya uyan görüş C'dir.", kurgu="KG7"),
15: R(sec("D", "Where do you work? · When do you start? · What do you do every day?", [("Where do you work? · When do you start? · How old are your children?", "Son soruyu plandan değil kendi merakından ekler."), ("Where do you live? · When do you start? · What do you do every day?", "'Workplace' yerine evin yerini sorar."), ("What do you do? · Where do you work? · Do you like your job?", "Planda olmayan soruları ekler, başlama saatini unutur.")]),
  "Röportaj soruları, plandaki başlıkların her birini karşılar.", "Plan: workplace, start time, daily routine.", "Üç başlığı da soran liste D'dir.", kurgu="KG7"),
16: N("KG7", "ev tanıtım videosu", "Not kartındaki sözcükleri cümlede bulma işi Tema 3 T18 ile aynı",
  "Ayşe is making a video about her new home. She is going to show the rooms to her friends. This is the plan of the house.\n\n**Which sentence can Ayşe say in her video?**",
  sec("C", "The kitchen is between the living room and the entrance.", [("The bathroom is downstairs, next to the kitchen.", "'Downstairs' ile 'upstairs' satırlarını karıştırır."), ("My bedroom is upstairs, next to the study room.", "Katı doğru bulur, aradaki banyoyu görmez."), ("The study room is upstairs, above the living room.", "Üst kattaki odayı alttaki yanlış odayla hizalar; altında giriş var.")]),
  "Yer anlatırken önce kat, sonra yanındaki oda söylenir.", "Upstairs: my bedroom – bathroom – study room. Downstairs: living room – kitchen – entrance.", "Mutfak, oturma odası ile girişin arasındadır; C doğrudur.",
  uyaran="tablo", gorsel_islev="Odaların katı ve yan yana dizilişi yalnız plandadır.",
  g=lambda y: F.plan(y, "Ayşe's New Home", ["", "", ""], ["Upstairs", "Downstairs"], [["my bedroom", "bathroom", "study room"], ["living room", "kitchen", "entrance"]], boy=38)),
17: R(sec("A", "That's great! You can see the whole city from there.", [("That's great! You can play in your own garden.", "'Near the park' bilgisini evin bahçesi sanır."), ("Oh no! You have to climb the stairs every day.", "10. katı görür, ilandaki 'a lift' bilgisini atlar."), ("Oh no! Your family needs more than one bedroom.", "'3 bedrooms' bilgisini okumaz.")]),
  "Tepki, ilandaki gerçek bir özelliğe dayanmalıdır.", "İlan: 10. kat, tüm şehrin manzarası, 3 yatak odası, asansör, parka yakın.", "Manzarayla ilgili A tepkisi ilana uygundur.", kurgu="KG15"),
18: R(sec("B", "Hello, can I speak to Mrs Demir, please?", [("Hello, are you Mrs Demir's son?", "Kendisiyle ilgili bilgiyi karşısındakine soru olarak yöneltir."), ("Hello, this is Mrs Demir's office.", "Arayan yerine telefonu açan görevlinin sözünü söyler."), ("Hello, I want my mum now!", "Annesinin adını vermez, resmî yerde kaba bir istek kullanır.")]),
  "Bir iş yerini arayan kişi, görüşmek istediği kişinin adını kibarca söyler.", "Karttaki ad: Mrs Leyla Demir, Manager; telefonu görevli açıyor.", "Ali'nin söylemesi gereken cümle B'dir.", kurgu="KG8"),
19: N("KG18", "kariyer günü sonrası söyleşi", "Öz değerlendirme cümlesi bulma işi Tema 3 T19 ile aynı kalıptı",
  "On Career Day, a dentist talked to class 6A. Now the students are talking about it. Ms Kaya says, \"Tell your friends your <b>own feeling</b> about this job, and give a <b>reason</b>.\"\n\n**Which student does what Ms Kaya wants?**",
  sec("C", "I'd like to be a dentist because I enjoy helping people.", [("Dentists look after our teeth because healthy teeth are important.", "'Because' görünce yeterli sayar; kendi duygusunu söylemez."), ("I'd like to be a dentist, and my aunt has got a clinic.", "Duygusunu söyler ama ikinci cümle isteğinin nedenini vermez."), ("The dentist talked for ten minutes and showed us a big toothbrush.", "Konuşmada olanları anlatır, kendi düşüncesini eklemez.")]),
  "Kişisel görüş, 'I'd like / I enjoy' gibi sözlerle ve 'because' ile verilen nedenle tamamlanır.", "A genel bilgi, B nedensiz istek, D olay anlatımı; C istek ve neden içeriyor.", "İstenen cümle C'dir.",
  uyaran="metin"),
20: R(sec("D", "Good morning! Can I help you?", [("Good morning! We open at ten.", "Tabeladaki 8.00 açılış saatini okumaz."), ("Good evening! We're closing now.", "Saat 9 a.m. bilgisini akşam sanır."), ("Good morning! What's your job?", "Günün saatini doğru bulur ama satıcının işine uygun soruyu sormaz.")]),
  "Satıcı, müşteriyi günün saatine uygun biçimde karşılar ve yardım önerir.", "Dükkân 8.00–20.00 açık; müşteri sabah 9'da geliyor.", "Uygun ilk söz D'dir.", kurgu="KG15"),
}
O = {
1: P("KG7", [
  ("Write three sentences that you will say: his job, his workplace and his routine.", "He is a factory worker. He works at a car factory. He starts work at seven every day.", 6, (4, "Doğru ve resme uygun her cümle 2 puandır; iki cümle yazan cevap 4 puan alır.")),
  ("A friend asks, \"Why does he wear a helmet?\" Write your answer.", "He wears a helmet because there are big machines in the factory, and it keeps his head safe.", 3, (1, "\"It is a rule\" gibi güvenliği açıklamayan cevap 1 puan alır."))]),
2: Y("KG1", "iki kiralık daire arasında seçim", "Profil kartından meslek ve yer kopyalama işi; konuşmaya özgü bir görev değildi",
  "The Çelik family is moving to Eskişehir. There are four people in the family. Grandma can't climb stairs, and Mr Çelik walks to his office every morning. They ask you, \"Which flat is better for us?\"",
  [("Compare the two flats. Say two differences between them.", "Flat A has got a lift, but Flat B hasn't got a lift. Flat B is bigger than Flat A.", 4, (2, "Tabloya uygun her fark 2 puandır.")),
   ("Write what you say to the family. Choose one flat and give two reasons from their life.", "I think Flat A is better for you because your grandma can use the lift, and the office is near.", 4, (2, "Doğru daireyi seçip yalnız bir neden söyleyen cevap 2 puan alır.")),
   ("The family likes Flat B's balcony very much. Write one polite sentence to explain the problem with Flat B.", "The balcony is lovely, but your grandma can't climb the stairs to the third floor.", 3, (1, "Yalnız \"It is bad\" yazan ya da sorunu aileyle ilişkilendirmeyen cevap 1 puan alır."))],
  uyaran="tablo", gorsel_islev="Dairelerin özellikleri yalnız tablodadır.",
  g=lambda y: F.tablo(y, "Two Flats for Rent", ["", "Flat A", "Flat B"], [["Floor", "4th floor, with a lift", "3rd floor, no lift"], ["Bedrooms", "2", "3"], ["To the office", "5 minutes on foot", "40 minutes by bus"], ["Extra", "a small kitchen", "a big balcony"]], boy=34)),
3: P("KG17", [
  ("Write how many hours Kerem's mum is out of the house. Use the chart.", "Twelve hours (from 7.00 to 19.00).", 2, (1, "Saatleri doğru okuyup süreyi yanlış hesaplayan cevap 1 puan alır.")),
  ("Write two things that you say to Kerem to help his mum.", "You can cook dinner with her. You should tidy the house before she comes home.", 4, (2, "Uygun her öneri 2 puandır.")),
  ("Explain why one of your suggestions is useful. Use a time in the chart.", "She comes home at 19.00 and cooks at 20.00, so she can rest if you help with dinner.", 3, (1, "Öneriyi yineleyip çizelgedeki bir saatle ilgisini kurmayan cevap 1 puan alır."))]),
4: P("KG9", [
  ("Write two questions about the nurse's job routine.", "When do you start work? What do you do in the mornings?", 4, (2, "Doğru kurulan her soru 2 puandır; yardımcı fiili eksik soru 1 puan alır.")),
  ("The nurse says, \"Mondays are always the busiest days.\" Write a follow-up question to learn more.", "Why are Mondays the busiest days?", 3, (1, "Pazartesiyle ilgisi olmayan ama doğru kurulan soru 1 puan alır."))]),
5: P("KG8", [
  ("Write one thing that you did well in your talk about your dream job.", "I looked at my friends and gave many details.", 2, (1, "\"It was good\" gibi, neyin iyi olduğunu söylemeyen cevap 1 puan alır.")),
  ("Your friend says, \"I couldn't hear your last sentences.\" Write what you will do in your next talk and why.", "I will speak more loudly at the end because my friends want to hear everything.", 4, (2, "Ne yapacağını yazıp nedenini söylemeyen cevap 2 puan alır."))]),
}
O[1]["istem"] = "One man aged about 40 with a white helmet, an orange safety vest and dark blue work clothes stands on the pavement in front of the gate of a car factory. The factory building with a tall chimney stands on the ground behind him, and three new blue cars are parked in a row next to the building. No other people, no sign, no clock."
