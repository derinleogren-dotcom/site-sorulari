# İngilizce 7 · E7.2.SI1
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, zorluk=None, tip=None, istem=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran,
             gorsel_kaynak=None, cizim_tarif=None, tip=tip or ("Görselli · " if g else "Bağlam · ") + alan, kok_tipi="olumlu", **k)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    if zorluk: d["zorluk"] = zorluk
    if istem: d["istem"] = istem
    return d
def onar(a, b, c, harf, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [14]
BO = []
def _basket(x, y, w, h):
    a, b, r = x + w / 2, y + h / 2 + 15, 112; s = 'fill="none" stroke="#3A2A20" stroke-width="6"'
    return F.circle(a, b, r, "#E8792B", sw=6) + f'<path d="M{a - r},{b} H{a + r} M{a},{b - r} V{b + r} M{a - 78},{b - 80} Q{a - 10},{b} {a - 78},{b + 80} M{a + 78},{b - 80} Q{a + 10},{b} {a + 78},{b + 80}" {s}/>'


T = {
1: onar("Yanıttaki 'sea' sözcüğünü görüp yer sorusu arar; yanıt sıklık bildirir.", "'I love the sea' cümlesini soruya verilen yanıt sanır; ilk cümleyi atlar.", "'Three times' ifadesindeki 'time' sözcüğünü saat sanır.", "C",
  kok="Two friends meet on the beach on a Saturday morning, and one of them asks a question.\n\n**Which question completes the conversation in the picture?**"),
2: onar("Çizelgede olmayan bir etkinliği sorar; 'every day' yanıtla da uyuşmaz.", "Yüzme üç gündür; pazartesi, çarşamba ve cuma işaretlerine bakmaz.", "Bisikleti yalnız pazar günü olduğu hâlde haftada iki kez sanır.", "A"),
3: onar("İlk günün otobüs resmine bakar, salı ve cuma günlerini görmez.", "'Do you' ile başlayan soruya 'am' ile yanıt verir.", "Araba günlerini görür, pazartesi, çarşamba ve perşembe günlerini atlar.", "B",
  secenekler=["Yes, always. I never go by car.", "No, not always. I sometimes go by car.", "Yes, I am. I'm always on the bus.", "No, never. I always go by car."],
  uyaran="tablo", gorsel_islev="Elif'in haftalık ulaşımı yalnız plandadır.",
  g=lambda y: F.plan(y, "How I go to school · Elif", ["Mon", "Tue", "Wed", "Thu", "Fri"], ["this week"], [["bus", "car", "bus", "bus", "car"]], renk="#2B5C8A", boy=32, ikonlar=[["otobus", "araba_mavi", "otobus", "otobus", "araba_mavi"]], ikon_boy=88), gorsel_kaynak=None),
4: yen("KG6", "sokak röportajı", "19 ve O2 ile aynı saatli rutin şeridi",
  "A reporter asks three drivers the same question in the street. The magazine prints only their answers.\n\n**What was the reporter's question?**",
  sec("C", "How often do you wash your car?", [
    ("How often do you go on a long trip?", "Handan'ın yanıtındaki 'trip' sözcüğüne takılır; öteki yanıtlar yolculukla ilgili değildir."),
    ("How often does it rain in your city?", "Selim'in 'rain' sözcüğünü konu sanır; 'dirty' ve 'does it for me' ifadelerini açıklamaz."),
    ("When did you buy your car?", "Üç kişinin de sürücü olmasına bakar; yanıtlarda satın alma zamanı yoktur.")]),
  "Soru, üç yanıtın hepsine birden uymalıdır.", "'Once a month' sıklık; 'before a long trip' ne zaman yapıldığı; 'The rain does it' arabayı yağmurun temizlediği şakasıdır.", "Üç yanıta da uyan soru arabayı yıkama sıklığıdır.",
  lambda y: F.tablo(y, "STREET INTERVIEW · Three drivers answer", ["Driver", "Answer"], [["Murat", "\"Once a month, when it looks dirty.\""], ["Handan", "\"Always before a long trip. I like it clean.\""], ["Selim", "\"Never! The rain does it for me.\""]], ilk_gen=300, renk="#C0392B", boy=36), "tablo", "Üç yanıt yalnız dergi sayfasındadır.", "zor"),
5: onar("Uyku ya da yatma saati hiçbir resimde yokken bu etkinliği sorar.", "Kahvaltı I. resimdedir; resim numarasını karıştırır.", "Cumartesi günü okula gidildiğini varsayar; resimlerde ulaşım yoktur.", "D", neden="doğru şık resimdeki basketbol yerine futbolu soruyordu",
  secenekler=["How often do you go to bed late?", "What do you eat for breakfast?", "How do you go to school?", "How often do you play basketball?"],
  sonuc="IV. resimde saat 15.00'te basketbol vardır; ona uygun soru basketbolun sıklığını sorar. Cevap D.",
  gorsel_islev="Dört etkinlik ve saatleri yalnız resimlerdedir.",
  g=lambda y: F.paneller(y, [lambda x, y, w, h: F.K.ikon("yemek_sofrasi")(x + w / 2, y + h / 2 + 10, 250), lambda x, y, w, h: F.K.ikon("zeynep_yan_yuzen")(x + w / 2, y + h / 2 + 10, 250), lambda x, y, w, h: F.avatar("nine", x + w / 2, y + h / 2 + 15, 250), _basket],
    sutun=4, etiketler=["I", "II", "III", "IV"], alt_yazilar=["08.00 · breakfast", "10.00 · swimming course", "13.00 · lunch with Grandma", "15.00 · basketball"], H=400, boy=28), gorsel_kaynak=None),
6: onar("III. soru 'where' ile yer sorar; 'usually' sözcüğü onu sıklık sorusu yapmaz.", "Yalnız 'How often' kalıbını tanır ama I'i de kaçırır; IV'teki 'ever' de sıklık sorar.", "'Usually' geçtiği için III'ü alır, 'How often' ile başlayan I'i atlar.", "C"),
7: yen("KG8", "kantinde salata sayısı", "2 ve 13 ile aynı haftalık çizelge",
  "The school canteen throws away a lot of salad every Friday. The cook wants to know how many salads to make in a week, so she is preparing one question for the students.\n\n**Which question will help the cook most?**",
  sec("C", "How often do you eat salad at school?", [
    ("What do you usually put in your salad?", "Salatayla ilgili olduğu için seçer; malzeme bilgisi sayıyı vermez."),
    ("How often do you eat lunch at home?", "Sıklık sorusu olmasını yeterli sayar; evde yenen yemek kantini ilgilendirmez."),
    ("Do you like the salad in our canteen?", "Beğenme bilgisini yeterli bulur; seven bir öğrenci de seyrek yiyebilir.")]),
  "İyi soru, istenen bilgiyi doğrudan veren sorudur: haftalık sayı için sıklık gerekir.", "Aranan bilgi: okulda haftada kaç salata yendiği → konu salata, yer okul, bilgi türü sıklık.", "Üçünü birden soran tek soru C'dir."),
8: yen("KG4", "dağ kurtarma ekibi", "1 ve 10 ile aynı 'How often' boşluğu",
  "Class 7-A interviews a mountain rescuer and sends the text to the school newspaper. The editor sees that one answer doesn't match its question.\n\n**Which question has got the wrong answer?**",
  sec("B", "Question 2", [
    ("Question 1", "'When it snows a lot' ifadesinin de sıklık anlatabileceğini düşünmez."),
    ("Question 3", "'Who' sorusuna verilen kişi yanıtını yanlış sanır."),
    ("Question 4", "'Ever' ile sorulan soruya 'rarely' ile yanıt verilebileceğini bilmez.")]),
  "Her soru sözcüğünün istediği bilgi türü yanıtla karşılaştırılır.", "2. soru 'How often' ile sıklık sorar, yanıt 'In the mountains' yer bildirir. 1: sıklık, 3: kişi, 4: sıklık.", "Yanıtı uymayan soru 2. sorudur.",
  lambda y: F.belge(y, "Interview with a Mountain Rescuer", "1. How often do people call you? – Almost every day when it snows a lot.\n2. How often do you train? – In the mountains near our centre.\n3. Who do you work with? – With five friends and two dogs.\n4. Are you ever afraid? – Rarely. I trust my team.", boy=40, renk="#1D7FA8"), "belge", "Soru ve yanıtlar yalnız söyleşi metnindedir."),
9: onar("Yemek konusunu görür; grafikte yemek adları değil sıklık zarfları vardır.", "Öğle yemeği yerini sorar; grafikte yer adı yoktur.", "Evet/hayır sorusu seçer; 'usually, sometimes' böyle bir soruya yanıt değildir.", "A"),
10: onar("'How often' ile 'where' sorularını karıştırır, yer söyler.", "'How often' ile 'who with' sorularını karıştırır, kişi söyler.", "'How often' sorusunu 'why' gibi yanıtlar, neden söyler.", "D",
  secenekler=["In the school garden.", "With my older brother.", "Because it's great fun.", "Every day after school."],
  istem="A small neighbourhood street with a green metal fence and a few trees. A boy with curly black hair and glasses in a purple hoodie, leaning on his bicycle, talks to a boy with short brown hair in an orange T-shirt who bounces a football on his knee. Both are 13. Leave empty space in the upper left and upper right corners for two speech bubbles. Do not draw speech bubbles, clocks or calendars."),
11: onar("Cumartesi ve pazarı saymaz; bilgi 'twice a week' yanıtını verir.", "'On Saturdays and Sundays' ifadesinin 'when' sorusuna yanıt olduğunu görmez.", "Pazar gününün cümlede geçtiğini fark etmez; yanıt 'Yes, I do' olur.", "A",
  veri="Kerem yalnız etkinliği (cycling) ve günleri (Saturdays and Sundays) söyler; yanında kimin olduğunu söylemez."),
12: onar("Soru cümlesinde yardımcı fiili unutur, düz cümle sırası kullanır.", "'Your sister' öznesini çoğul sanıp 'do' kullanır.", "'Does' varken fiile bir kez daha -s ekler.", "A"),
13: yen("KG15", "cumartesi günü vapur", "2 ve 7 ile aynı haftalık çizelge",
  "It is Saturday morning. A tourist is at the harbour and asks Zeynep, \"How often do the ferries leave?\" Zeynep looks at the board.\n\n**What should Zeynep say?**",
  sec("D", "Every hour, until eight in the evening.", [
    ("Every twenty minutes, until eleven at night.", "İlk satırı okur; o satır hafta içi içindir, bugün cumartesidir."),
    ("Every hour, until eleven at night.", "Sıklığı doğru satırdan, son saati hafta içi satırından alır."),
    ("Twice a day, at eight and at nine.", "İlk ve son sefer saatlerini günlük sefer sayısı sanır.")]),
  "'How often' sorusunun yanıtı, güne uygun satırdan okunur.", "Cumartesi hafta sonudur: 'every hour', ilk vapur 9 a.m., son vapur 8 p.m.", "Turiste her saat başı, akşam sekize kadar vapur olduğu söylenir.",
  lambda y: F.tablo(y, "FERRY TIMES", ["", "How often?", "First ferry", "Last ferry"], [["Monday – Friday", "every 20 minutes", "6 a.m.", "11 p.m."], ["Weekend", "every hour", "9 a.m.", "8 p.m."]], renk="#1B4F8A", boy=36, ilk_gen=380), "tablo", "Seferlerin sıklığı yalnız iskele tahtasındadır."),
15: yen("KG3", "etkinlik tahmin oyunu", "17 ile aynı haftalık çizelge",
  "Can and Ece are playing a guessing game. Ece thinks of an activity, and Can asks questions.\n\n<i>Can: How often do you do it?\nEce: Twice a day.\nCan: How long does it take?\nEce: Only two minutes.\nCan: Do you need anything for it?\nEce: Yes, something small. I change it every three months.</i>\n\nNow Can is sure about the activity.\n\n**What will Can ask?**",
  sec("D", "Is it brushing your teeth?", [
    ("Is it having a shower?", "Her gün yapılan kişisel bakımı düşünür; duş iki dakika sürmez, değiştirilen küçük bir araç da istemez."),
    ("Is it washing your hands?", "Kısa sürmesine bakar; eller günde iki kereden çok yıkanır, araç da gerekmez."),
    ("Is it making your bed?", "Her sabah yapılan bir işi seçer; günde iki kez yapılmaz, araç da istemez.")]),
  "Sıklık, süre ve araç bilgileri birlikte tek etkinliği gösterir.", "Günde iki kez + iki dakika + üç ayda bir değişen küçük araç = diş fırçası.", "Etkinlik diş fırçalamaktır."),
16: onar("Tanışma sorularını seçer; hafta sonu alışkanlığıyla ilgili bilgi vermez.", "'Yesterday' ile tek bir geçmiş olayı sorar, alışkanlığı sormaz.", "'Now' ile şu anda yapılan işi sorar; rutin geniş zamanla sorulur.", "C",
  secenekler=["What's your full name? Where are you from, and where do you live now?", "Did you go to the cinema yesterday? Was the film interesting?", "What do you usually do at weekends? How often do you see your friends?", "Are you doing your homework now? Is the first question difficult?"],
  sonuc="Alışkanlığı 'usually' ve 'How often' ile soran grup C'dir."),
17: yen("KG14", "röportaj planı", "13 ve 15 ile aynı haftalık çizelge",
  "Lale is learning to interview people, and she follows this plan. She starts her interview with a musician:\n\n<i>Lale: Do you play the violin?\nMusician: Yes, I do.</i>\n\n**What should Lale ask next?**",
  sec("B", "How often do you practise?", [
    ("Why do you like the violin?", "Üçüncü adıma atlar; plana göre önce sıklık sorulur."),
    ("Can you play the violin?", "Birinci adımı yineler; evet/hayır sorusu zaten sorulmuştur."),
    ("Where is your violin now?", "Konuyla ilgilidir ama planda yer sorusu yoktur.")]),
  "Sorulan soru plandaki adımla eşlenir, bir sonraki adıma geçilir.", "'Do you play the violin?' 1. adımdır (yes/no question). 2. adım: frequency → How often...?", "Lale çalışma sıklığını sormalıdır.",
  lambda y: K8.akis(y, ["Ask a yes / no question.", "Ask about frequency.", "Ask for a reason.", "Say thank you."], baslik="How to interview a person"), "şema", "Soruların sırası yalnız plandadır.", "kolay"),
18: onar("Numara sırasını izler; konuşmayı bir yanıtla başlatır.", "'Do you go alone?' sorusunu, sıklık sorusu yanıtlanmadan araya koyar.", "'Do you go alone?' ile başlatır; nereye gidildiği henüz bilinmiyor.", "D"),
19: yen("KG5", "komşunun çiçeği", "4 ve O2 ile aynı saatli rutin resimleri",
  "Umut looks after his neighbour's violet for a month. There is a card next to the flower. In the second week, Umut calls his neighbour: \"The leaves are yellow. How often do I water it now?\"\n\n**What will the neighbour answer?**",
  sec("B", "Once a week.", [
    ("Twice a week.", "Kartın ilk satırını uygular; yaprakların sarardığını hesaba katmaz."),
    ("Three times a week.", "Sararmayı susuzluk sanır, sıcak hava satırını seçer."),
    ("Once a month.", "'For a month' ifadesini sulama sıklığı sanır.")]),
  "Karttaki koşullardan hangisinin gerçekleştiği bulunur, o satırın sıklığı söylenir.", "Yapraklar sarı → 'Yellow leaves: too much water! Once a week.'", "Komşu haftada bir kez sulamasını söyler.",
  lambda y: F.afis(y, "HOW TO WATER ME", [("Usually", "twice a week"), ("In very hot weather", "three times a week"), ("Yellow leaves", "Too much water! Once a week.")], ana_ikon="cicek_saksi_mor", renk="#8E5BB5", boy=40), "kart", "Hangi durumda ne sıklıkla sulanacağı yalnız karttadır."),
20: onar("Az önce söylenen sıklığı yeniden sorar; dinlemediğini gösterir.", "Her sabah yüzdüğünü söyleyen birine yüzüp yüzmediğini sorar.", "'I go' ile anlatılan alışkanlığı şu anda yapılan iş sanır.", "A",
  veri="Defne sıklığı (every morning) ve zamanı (before school) söyledi; bu kadar erken yüzen birinin kalkış saati merak edilir."),
}
O = {
1: dict(karar="onar", kurgu="KG6", parts=[
  ("Write the question for this answer: \"Every day.\"", "How often does Yusuf ride his bike?", 3, (1, "Doğru kişi ve etkinliği yazıp 'does' kullanmayan soru 1 puan alır.")),
  ("Write the question for this answer: \"Twice a week.\"", "How often does Selin play tennis?", 3, (1, "Doğru kişi ve etkinliği yazıp 'does' kullanmayan soru 1 puan alır.")),
  ("Mert wants to be a chess champion. Ask him a question about his chess days, and write a friendly suggestion. Use the chart.", "How often do you play chess? You play only once a week, so you should practise more often.", 4, (2, "Yalnız soruyu ya da yalnız öneriyi yazan cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG6", parts=[
  ("Write question (1).", "What time do you usually get up?", 2, (1, "\"What time\" yerine \"When\" ile başlayıp yardımcı fiili unutan soru 1 puan alır.")),
  ("Write question (2).", "How do you go to school?", 2, (1, "\"How\" ile başlayıp 'do' kullanmayan soru 1 puan alır.")),
  ("Write answer (3). Use the pictures.", "Twice a week, on Tuesdays and Thursdays.", 2, (1, "Yalnız günleri ya da yalnız sıklığı yazan cevap 1 puan alır.")),
  ("The classmate wants to play with Elif at 4 p.m. on Thursday. Write Elif's answer with a reason.", "Sorry, I can't. I have a piano lesson at four on Thursdays.", 4, (2, "Daveti reddedip piyano dersini gerekçe göstermeyen cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG6", parts=[
  ("Write Mr Aydın's question for the graph.", "How often do you play computer games?", 3, (1, "Konuyu doğru yazıp \"How often\" kullanmayan soru 1 puan alır.")),
  ("Write one sentence about the graph. Use \"sometimes\".", "Ten students sometimes play computer games.", 3, (1, "'sometimes' zarfını doğru yazıp sayıyı yanlış okuyan cevap 1 puan alır.")),
  ("Mr Aydın wants to understand why three students never play. Write one question that he can ask these students. Explain why this question is useful.", "Why don't you play computer games? It is useful because the graph doesn't show the reasons.", 4, (2, "Uygun soruyu yazıp grafikte nedenin bulunmadığını belirtmeyen cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG4", parts=[
  ("Correct the question: \"How often you play basketball?\"", "How often do you play basketball?", 2, None),
  ("Correct the question: \"How often does she goes swimming?\"", "How often does she go swimming?", 2, None),
  ("Correct the question: \"Do your brother ever play tennis?\"", "Does your brother ever play tennis?", 2, None),
  ("Write a short note to Kerem's little brother. Explain when he should use \"does\", and give a new example.", "Use \"does\" with he, she and it. For example: How often does your dad cook?", 4, (2, "Kuralı yazıp yeni örnek soru vermeyen ya da yalnız örnek veren cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG8", parts=[
  ("Write three frequency questions for the athlete. Ask about training, food and sleep.", "How often do you train? Do you ever eat fast food? How often do you go to bed late?", 6, (4, "Üç konudan ikisi için doğru sıklık sorusu yazan cevap 4, yalnız biri için yazan cevap 2 puan alır.")),
  ("The newspaper has space for only one question. Choose your best question and explain your choice.", "\"How often do you train?\" is the best question because many students want to be athletes and they can learn from the answer.", 4, (2, "Soruyu seçip okurlara yararını ya da ilgi çekici yanını açıklamayan cevap 2 puan alır."))]),
}
