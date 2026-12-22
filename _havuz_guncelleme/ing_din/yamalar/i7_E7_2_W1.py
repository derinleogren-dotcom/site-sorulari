# İngilizce 7 · E7.2.W1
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
1: onar("Yedi gün işaretli satırı boş sanır; Ali her gün futbol oynar.", "Doğru zarfı bulur ama 'I' öznesiyle fiile -s ekler.", "Doğru zarfı bulur ama asıl fiilden sonra yazar.", "C",
  veri="Çizelgede futbol satırında yedi günün yedisi de işaretlidir; every day = always."),
2: yen("KG15", "köpek oteli formu", "1, 6, 11 ve 20 ile aynı haftalık ikon çizelgesi",
  "Beril is going on holiday, and her dog Pati is going to stay at a pet hotel. The hotel sends this form. Beril uses it to write a short note about Pati.\n\n**Which note matches the form?**",
  sec("C", "Pati always eats twice a day. He rarely barks, but he is often afraid of other dogs.", [
    ("Pati always eats once a day. He rarely barks, and he is never afraid of other dogs.", "Yemek ve korku satırlarını yanlış okur; formda günde iki kez ve sık korktuğu yazar."),
    ("Pati always eats twice a day. He often barks, but he is rarely afraid of other dogs.", "Havlama ile korku satırlarının zarflarını yer değiştirir."),
    ("Pati never eats in the evening. He rarely barks, but he is often afraid of people.", "Akşam yemeğini atlar, korktuğu canlıyı da köpek yerine insan yazar.")]),
  "Formdaki her satır nottaki bir bilgiyle eşlenir; zarfın hangi davranışa ait olduğuna bakılır.", "Food: every day, 8 a.m. ve 6 p.m. = twice a day. Barking: rarely. Afraid of other dogs: often.", "Üç bilgiyi de doğru aktaran not C'dir.",
  lambda y: F.tablo(y, "PET HOTEL · Information about your pet", ["Name: Pati", "Dog, 3 years old"], [["Food", "every day at 8 a.m. and 6 p.m."], ["Barking", "rarely"], ["Afraid of other dogs", "often"], ["Afraid of people", "never"]], renk="#3BA3A3", boy=38), "form", "Pati'nin alışkanlıkları yalnız otel formundadır."),
3: yen("KG7", "ağabeyin mesajını yazıya dökme", "O2, SI1 ve SP1'deki saatli rutin resimleriyle aynı",
  "Onur is writing about his brother for the school magazine. His brother sends him this message about his job.\n\n**Which sentence should Onur write in the magazine?**",
  sec("A", "He always sleeps in the morning because he bakes bread at night.", [
    ("I always sleep in the morning because I bake bread at night.", "Mesajı aynen kopyalar; yazan Onur olduğu için 'I' yanlış kişiyi anlatır."),
    ("He always sleep in the morning because he bake bread at night.", "Özneyi 'he' yapar ama fiillere -s eklemez."),
    ("He always bakes bread in the morning because he sleeps at night.", "Uyku ve iş zamanlarını yer değiştirir.")]),
  "Başka birinin rutini yazılırken 'I' → 'he' olur ve fiil -s alır; bilgi değişmez.", "Mesaj: 'I always sleep in the morning because I bake bread at night.' → He always sleeps ... he bakes ...", "Hem kişi hem bilgi yönünden doğru cümle A'dır.",
  lambda y: F.sohbet(y, "My brother", [("Onur", "sag", "I'm writing about your job. Do you get up early?", "13:05"), ("Kaya", "sol", "Haha, no! I always sleep in the morning because I bake bread at night.", "13:20")], boy=42, renk="#B5651D"), "sohbet", "Ağabeyin rutini yalnız telefon mesajındadır."),
4: onar("Zarfı bütün fiillerin önüne koyar; 'is' bu kuralın dışındadır.", "Zarfı sıfattan sonra yazar; 'usually' sıfattan önce gelmelidir.", "Zaman bildiren sözcükleri 'after' ile yan yana getirir.", "B",
  veri="Cümlede asıl fiil yerine 'is' vardır: She is usually tired after school."),
5: onar("'Usually' asıl fiilden önce doğru yerdedir; saat bilgisini hata sanır.", "'Often play' sırası doğrudur; 'with my dad' bölümünü hata sanır.", "'Sometimes watch' sırası doğrudur; en kısa cümleyi eksik sanır.", "B",
  secenekler=["Sentence I", "Sentence II", "Sentence III", "Sentence IV"],
  veri="II. cümlede 'never' sözcüğü 'am'den önce yazılmış; doğrusu 'I am never late for school.'"),
6: yen("KG14", "alışkanlık defteri", "1, 2, 11 ve 20 ile aynı haftalık ikon çizelgesi",
  "Umay keeps a habit notebook. She uses stars, and she wrote the first two sentences:\n\n<i>\"I always drink water in the morning. I rarely eat chocolate.\"</i>\n\nNow she wants to write a sentence about the last two habits.\n\n**Which sentence is correct?**",
  sec("C", "I usually help my dad, but I never use my phone in bed.", [
    ("I rarely help my dad, but I always use my phone in bed.", "Yıldızları ters okur; çok yıldızı seyrek, yıldızsızı sık sanır."),
    ("I always help my dad, and I rarely use my phone in bed.", "Dört yıldızı beş, sıfır yıldızı bir yıldız gibi okur."),
    ("I never help my dad, but I usually use my phone in bed.", "İki satırın yıldızlarını yer değiştirir.")]),
  "Yıldızların anlamı yazılmış iki cümleden çıkarılır: 5 yıldız = always, 1 yıldız = rarely.", "Babama yardım: 4 yıldız, always'ten bir az → usually. Telefon: yıldız yok → never.", "Kurala uyan cümle C'dir.",
  lambda y: F.tablo(y, "MY HABITS", ["Habit", "Stars (0 – 5)"], [["drinking water in the morning", "* * * * *"], ["eating chocolate", "*"], ["helping my dad", "* * * *"], ["using my phone in bed", "–"]], renk="#8E5BB5", boy=40, ilk_gen=850), "tablo", "Yıldız sayıları yalnız defterdedir.", "zor"),
7: onar("Bisikletle ilgili ilk sorunun yanıtının 'No' olduğunu görmez.", "'How do you go to school?' yanıtı 'on foot' iken yürümediğini yazar.", "Kaykayın yalnız hafta sonu kullanıldığını atlar.", "B"),
8: onar("Kimden söz edildiğini bildiren 2. karttan önce sabahı anlatır.", "Okuldan sonrasını sabah kalkmaktan önce yazar.", "'Finally' ile başlayan son cümleyi ortaya koyar.", "D",
  veri="'My name is' tanıtır, 'in the morning', 'After school' ve 'Finally' günün sırasını gösterir."),
9: yen("KG1", "iki sınıfın kahvaltısı", "O4 ve 10 ile aynı 'tek çubuğu oku' işi",
  "Kerem asks 7-A and 7-B, \"How often do you have breakfast?\" There are twenty-five students in each class. He writes a report about the two classes with this graph.\n\n**Which sentence should Kerem write in his report?**",
  sec("D", "Students in 7-B have breakfast more often than students in 7-A.", [
    ("Students in 7-A have breakfast more often than students in 7-B.", "İki sınıfın renklerini karıştırır; 'always' sütunları 11 ve 18'dir."),
    ("Most students in both classes sometimes have breakfast.", "Ortadaki çubukları en yüksek sanır; 8 ve 5, yarıdan azdır."),
    ("The same number of students in both classes never have breakfast.", "'Never' sütunlarını eşit sanır; 6 ve 2 öğrencidir.")]),
  "İki sınıfın mevcudu eşit olduğu için sütunlar doğrudan karşılaştırılır.", "Always: 7-A 11, 7-B 18. Never: 7-A 6, 7-B 2. 7-B'de kahvaltı edenler daha çok, etmeyenler daha azdır.", "7-B öğrencileri kahvaltıyı daha sık yapar.",
  lambda y: K8.cift_cubuk(y, "How often do you have breakfast?", ["always", "sometimes", "never"], ["7-A", "7-B"], [[11, 8, 6], [18, 5, 2]], 20, 4), "grafik", "İki sınıfın yanıtları yalnız grafiktedir."),
10: onar("Zarfları saymaz; usually, always, sometimes ve never dört ayrı zarftır.", "'Usually wake up at 7' cümlesini hafta sonu sanır; metinde gün yoktur.", "İlk iki yargıyı doğrular, 'mornings' sözcüğünü hafta sonuyla sınırlar.", "A",
  veri="Metinde dört zarf vardır ve hepsi asıl fiilden önce gelir; hafta sonu ya da gün bilgisi yoktur."),
11: yen("KG4", "büyükannenin sağlıklı günü", "1, 2, 6 ve 20 ile aynı haftalık ikon çizelgesi",
  "Tuna's grandma is eighty-five and very healthy. He takes notes while she talks, and then he writes this paragraph:\n\n<i>(I) My grandma usually goes to bed at midnight. (II) She always gets up at six o'clock. (III) She often works in her garden. (IV) She sometimes drinks tea with her neighbours.</i>\n\n**Which sentence should Tuna correct, according to his notes?**",
  sec("A", "Sentence I", [
    ("Sentence II", "'Every morning' notunun 'always' ile yazılabileceğini düşünmez."),
    ("Sentence III", "Haftada dört günün 'often' anlamına geldiğini bilmez."),
    ("Sentence IV", "Haftada iki günün 'sometimes' ile yazıldığını fark etmez.")]),
  "Paragraftaki her zarf ve saat notlarla karşılaştırılır.", "Not: 'asleep before 10 p.m. every night'. I. cümle: 'goes to bed at midnight' → uyuşmuyor. II, III, IV notlarla tutarlı.", "Düzeltilmesi gereken cümle I'dir.",
  lambda y: F.belge(y, "Grandma's healthy life", "- gets up at 6 every morning\n- garden: 4 days a week\n- tea with neighbours: Tuesday and Friday\n- asleep before 10 p.m. every night", ust="Tuna's notes", boy=42, renk="#6AA84F"), "not", "Büyükannenin alışkanlıkları yalnız notlardadır."),
12: yen("KG8", "yedi sözcüklük öykü", "4, 5 ve 14 ile aynı zarf yeri işi",
  "The school magazine has a competition: \"Tell us your habit in seven words!\" Your sentence must have exactly seven words and a frequency adverb.\n\n**Which sentence can join the competition?**",
  sec("D", "I never sleep without my old teddy.", [
    ("I love my little brother very much.", "Yedi sözcüğü sayar, sıklık zarfı bulunmadığını atlar; 'very much' sıklık bildirmez."),
    ("I always talk to my cat.", "Zarfı görür, cümlede altı sözcük olduğunu saymaz."),
    ("My dad usually sings in the shower at night.", "Zarfı görür, sözcük sayısının dokuz olduğunu fark etmez.")]),
  "İki koşul birlikte denetlenir: tam yedi sözcük ve sıklık zarfı.", "A: 7 sözcük, zarf yok. B: 'always' var, 6 sözcük. C: 'usually' var, 9 sözcük. D: 'never' var, 7 sözcük.", "Yarışmaya katılabilecek cümle D'dir."),
13: onar("Metinde ad yazmasa da listede 'name' satırı Yes'tir; tabloyu okumaz.", "'At seven' ifadesinin saat bilgisi olduğunu görmez.", "'Go to school' ve 'play tennis' birer etkinliktir; bunları saymaz.", "C",
  veri="Listede yalnız 'frequency adverbs' satırında No vardır; metinde always, often gibi bir zarf geçmez."),
14: onar("Zarfı doğru yere koyar, 'Elif' öznesiyle fiile -s eklemez.", "'Doesn't' ile 'never'ı birlikte kullanıp iki kez olumsuz yapar.", "Fiile -s ekler ama zarfı fiilden sonra yazar.", "C"),
15: onar("'Never' ile fotoğraftaki maçı ve nottaki günleri yok sayar.", "Fotoğraftaki spor futboldur; yüzmeyi kendisi ekler.", "Fotoğraf ve notla ilgisi olmayan bir etkinlik yazar.", "D",
  secenekler=["Can and I never play football after school.", "Can and I always go swimming on Mondays.", "Can and I play chess every day after school.", "Can and I often play football after school."],
  veri="Not kâğıdında 'football after school' ve dört gün (Mon, Tue, Thu, Fri) yazar; dört gün 'often' demektir.",
  sonuc="Etkinliği, zamanı ve sıklığı doğru yazan altyazı D'dir.",
  istem="A photo taken on a grass pitch behind a school at sunset. Two 13-year-old boys play football: one with short brown hair in an orange T-shirt runs with the ball, the other with curly black hair and glasses in a purple hoodie tries to take it. School bags and jackets lie next to a small goal. The upper left corner is plain sky so that a sticky note can be added. No writing, no scoreboard."),
16: onar("Grafikteki yürüyüş sürelerini görmez; 'very active' ile de çelişir.", "En kısa çubuğa bakar; yedi günün hepsinde yürüyüş vardır.", "Fiili olumsuz yapmak ister; 'doesn't walks' yapısı da yanlıştır.", "B"),
17: onar("Üç bilginin de karşıtını yazar; notları okumamış olur.", "Fiilleri çekimsiz bırakır, saat ve yüzme günlerini de yanlış aktarır.", "Saati 7.00 yapar, 'every day' ve 'never' notlarını başka zarflarla değiştirir.", "D",
  secenekler=["Yusuf never gets up at half past six. He always goes swimming on Tuesdays. He often plays video games.", "Yusuf always get up at half past six. He sometimes go swimming on Tuesdays. He never play video games.", "Yusuf usually gets up at seven. He rarely goes swimming on Thursdays. He sometimes plays video games.", "Yusuf always gets up at half past six. He sometimes goes swimming, on Tuesdays and Thursdays. He never plays video games."],
  sonuc="Bilgileri doğru zarf ve doğru fiil çekimiyle yazan paragraf D'dir."),
18: onar("Metindeki geniş zamanı görmez; geçmiş bir tatil anlatılmıyor.", "Gelecekle ilgili bir plan arar; metin her günkü işleri anlatır.", "Hayvanlarla ilgili hiçbir sözcük yokken genel bir başlık seçer.", "A",
  veri="Metin kalkma, kahvaltı, okula gidiş, futbol ve yatma saatini always, usually, often, never ile anlatır."),
19: onar("'Usually' zarfını görür ama futbol, anne babaya yardım değildir.", "'Never' zarfını görür ama yatma saati soruyla ilgili değildir.", "'Parents' sözcüğünü görür; cümlede ne yardım ne sıklık vardır.", "B",
  secenekler=["I usually play football at weekends.", "I usually set the table for dinner.", "I never go to bed late at night.", "My parents are teachers in Ankara."],
  veri="'How often' sıklık, 'help your parents' yardım ister; sofrayı kurmak evde yardımdır."),
20: yen("KG9", "mektup arkadaşına yanıt", "1, 2, 6 ve 11 ile aynı haftalık ikon çizelgesi",
  "Ekin's pen friend Lucy asks him three questions in her e-mail. Ekin starts his answer:\n\n<i>\"Hi Lucy! I see my grandparents every summer because they live in Sinop. On Sundays I usually go to the market with my mum. ______\"</i>\n\n**Which sentence should Ekin add to answer all of Lucy's questions?**",
  sec("A", "I sometimes make pancakes for my family.", [
    ("I often phone my grandparents in Sinop.", "Büyükanne ve büyükbabayla ilgili soru zaten yanıtlanmıştır."),
    ("I never get up early on Sundays.", "Pazar gününü soran soruya ikinci kez yanıt verir."),
    ("I usually write long e-mails to you.", "Sıklık zarfı vardır ama Lucy'nin sorularından hiçbirinin yanıtı değildir.")]),
  "E-postadaki sorular tek tek işaretlenir; taslakta yanıtı bulunmayan soru aranır.", "1. büyükanne/büyükbaba → every summer. 2. pazar → market. 3. 'Do you ever cook?' → yanıt yok.", "Yemek yapmayla ilgili sıklık cümlesi eklenmelidir.",
  lambda y: F.eposta(y, "Lucy", "Ekin", "Three questions!", "Hi Ekin,\nHow often do you see your grandparents? What do you do on Sundays? And do you ever cook?\nWrite soon!", boy=40, renk="#4A7FC1"), "e-posta", "Lucy'nin üç sorusu yalnız e-postadadır."),
}
O = {
1: dict(karar="onar", kurgu="KG7", parts=[
  ("Write a sentence about Mert's homework.", "He usually does his homework.", 2, (1, "Doğru zarfı yazıp 'do' fiilini çekimlemeyen cümle 1 puan alır.")),
  ("Write one sentence about Mert's grandma and the cinema. Use \"but\".", "He rarely visits his grandma, but he never goes to the cinema.", 4, (2, "İki sıklıktan yalnız birini doğru zarfla yazan ya da 'but' kullanmayan cevap 2 puan alır.")),
  ("Mert's grandma says, \"You always do your homework, but you don't have time for me!\" Write Mert's answer. Use the chart and one plan for next week.", "I'm sorry, Grandma. I visit you only on Wednesdays, but I don't do homework on Sundays. I can come on Sundays, too.", 4, (2, "Büyükanneye yanıt yazıp çizelgedeki boş günü ya da ziyaret gününü kullanmayan cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG7", parts=[
  ("Write a paragraph about Can's day as Can (3 sentences). Use the times in the pictures and two different frequency adverbs.", "I usually get up at quarter to seven. I always have breakfast at quarter past seven. I sometimes go swimming at five.", 6, (3, "Saatleri doğru yazıp yalnız bir sıklık zarfı kullanan ya da bir resmi atlayan paragraf 3 puan alır.")),
  ("Can wants to study English for one hour on Tuesdays. Suggest a time to Can and explain it with the pictures.", "You can study at seven in the evening because you go swimming at five and go to bed at quarter to ten.", 4, (2, "Uygun saati yazıp resimlerdeki etkinliklerle açıklamayan cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG14", parts=[
  ("Rewrite the sentence with \"never\": \"I am late for school.\"", "I am never late for school.", 2, None),
  ("Rewrite the sentence with \"always\": \"My dad drinks coffee.\"", "My dad always drinks coffee.", 2, None),
  ("Look at your two sentences and write the rule for the place of frequency adverbs.", "The adverb comes after \"am / is / are\", but it comes before other verbs.", 4, (2, "Kuralın yalnız bir yarısını ('be' ile ya da öteki fiillerle) yazan cevap 2 puan alır.")),
  ("Write a new sentence about your family with \"is\" and \"sometimes\".", "My sister is sometimes angry in the morning.", 2, (1, "'sometimes' sözcüğünü 'is'ten önce yazan anlamlı cümle 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG3", parts=[
  ("Write a sentence about the students who always read books. Use the number in the graph.", "Four students always read books.", 2, (1, "Yalnız sayıyı yazan cevap 1 puan alır.")),
  ("Write a sentence to compare \"often\" and \"sometimes\" in the graph.", "More students often read books than sometimes. / Nine students often read books, but six students sometimes read books.", 4, (2, "İki sayıyı doğru okuyup karşılaştırma yapan bir cümle kurmayan cevap 2 puan alır.")),
  ("The librarian wants to put one of these sentences on the class door: \"7-C loves books!\" or \"7-C never reads!\" Choose one and explain your choice with the graph.", "\"7-C loves books!\" because thirteen students always or often read books, but only two students never read.", 4, (2, "Doğru cümleyi seçip grafikteki sayıları kullanmayan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG7", parts=[
  ("Write your e-mail to your pen friend in Canada about your weekends (5–6 sentences). Use at least four different frequency adverbs.", "Hi Emma! I always get up late on Saturdays. I usually have breakfast with my family. I often meet my friends in the park. I sometimes go to the cinema. I never do homework on Sundays! Write soon, Elif", 7, (4, "Üç farklı zarfı doğru yerde kullanan ya da selam ve kapanışı eksik olan e-posta 4 puan alır.")),
  ("Add one sentence to explain one of your weekend habits. Use \"because\".", "I never do homework on Sundays because I finish it on Friday.", 3, (1, "Neden belirtip onu bir hafta sonu alışkanlığına bağlamayan cümle 1 puan alır."))]),
}
