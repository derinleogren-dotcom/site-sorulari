# İngilizce 7 · E7.2.SP1
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, zorluk=None, tip=None, istem=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran,
             gorsel_kaynak=None, cizim_tarif=None, tip=tip or ("Görselli · " if g else "Bağlam · ") + alan, kok_tipi="olumlu", **k)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    if zorluk: d["zorluk"] = zorluk
    if istem: d["istem"] = istem
    return d
def onar(a, b, c, harf, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [5, 14]
BO = []
T = {
1: yen("KG3", "okula yürüme nedenleri", "4, 5, 13 ve 18 ile aynı haftalık ikon çizelgesi",
  "Some students in 7-D usually walk to school. Ela asks them why, shows the answers on a pie chart and reports the results to the class.\n\n**Which sentence can Ela say, according to the pie chart?**",
  sec("B", "More students walk because it is healthy than because it is cheap.", [
    ("More than half of these students walk because it is healthy.", "En büyük dilimi yarıdan büyük sanır; yüzde 40, yarıdan azdır."),
    ("Students walk because their friends walk more often than because it is healthy.", "'Friends' ile 'healthy' dilimlerini ters karşılaştırır; 20, 40'tan küçüktür."),
    ("Fewer students walk because the school is near than because it is cheap.", "'Fewer' sözcüğünü 'more' gibi okur; 30, 10'dan büyüktür.")]),
  "Karşılaştırma cümlesindeki iki neden grafikte bulunur ve yüzdeleri karşılaştırılır.", "It's healthy %40, school is near %30, friends walk %20, it's cheap %10. 40 > 10.", "Sağlık nedeni para nedeninden daha çok söylenmiştir.",
  lambda y: F.pasta(y, "Why do you usually walk to school? (7-D)", ["It is healthy.", "The school is near.", "My friends walk, too.", "It is cheap."], [40, 30, 20, 10]), "grafik", "Nedenlerin oranı yalnız daire grafiktedir.", "zor"),
2: yen("KG5", "hava durumuna göre değişen plan", "O2 ile aynı saatli rutin resimleri",
  "Ayla plays sports with her cousin after school. She uses this table to decide what to do. A friend asks her, \"What do you usually do when it rains?\"\n\n**What should Ayla say?**",
  sec("A", "I usually play table tennis then because the hall is dry.", [
    ("I usually ride my bike then because the park is quiet.", "'Sunny' satırını okur; soru yağmurlu günle ilgilidir."),
    ("I usually play table tennis then because I love snow.", "Etkinliği doğru satırdan, nedeni başka bir havadan alır."),
    ("I usually stay at home then because the hall is closed.", "Yağmurda spor yapılmayacağını varsayar; tabloda salonun açık olduğu yazar.")]),
  "Sorudaki koşul (rain) tabloda bulunur; aynı satırdaki etkinlik ve neden söylenir.", "Rainy satırı: table tennis · in the sports hall · 'It's dry and open until six.'", "Yağmurlu günlerde salonda masa tenisi oynar.",
  lambda y: F.tablo(y, "Ayla's after-school sports", ["Weather", "Sport", "Why?"], [["sunny", "cycling in the park", "The park is quiet."], ["rainy", "table tennis in the sports hall", "It's dry and open until six."], ["snowy", "skiing on the hill", "We love snow!"]], renk="#3BA3A3", ilk_gen=280, boy=36), "tablo", "Havaya göre yapılan spor ve nedeni yalnız tablodadır."),
3: onar("Kola satırının boş olduğunu görmez, bağlaca bakarak seçer.", "Zarfı doğru bulur ama nedeni 'but' ile bağlar; 'but' karşıtlık bildirir.", "Meyve suyu satırını kola sanır, 'so' ile neden yerine sonuç yazar.", "D"),
4: yen("KG15", "zeytin üreticisinin yılı", "1, 5 ve 13 ile aynı haftalık ikon çizelgesi",
  "Cemal Bey grows olives in Ayvalık. A student asks him about his year for a video, and he prepares this table before he speaks.\n\n**Which sentence can Cemal Bey say?**",
  sec("A", "I never water the trees in winter because it often rains.", [
    ("I never water the trees in summer because it is very hot.", "Yaz ile kışın sulama satırlarını karıştırır; sıcakta her gün sular."),
    ("I always collect the olives in spring because they are ready.", "Hasat mevsimini ilkbahar sanır; tabloda sonbahar yazar."),
    ("I rarely work in autumn because the trees are sleeping.", "Kış satırındaki nedeni sonbahara taşır; sonbahar hasat zamanıdır.")]),
  "Mevsim, iş, sıklık zarfı ve neden aynı satırda tutmalıdır.", "Winter satırı: watering 'never', weather 'It often rains.'; sonbahar: collecting olives 'every day'.", "Bütün bilgileri tabloyla uyuşan cümle A'dır.",
  lambda y: F.tablo(y, "Cemal Bey's year", ["Season", "Watering the trees", "Collecting olives", "Weather"], [["spring", "sometimes", "never", "It is mild."], ["summer", "every day", "never", "It is very hot."], ["autumn", "rarely", "every day", "It is cool."], ["winter", "never", "rarely", "It often rains."]], renk="#8E9B2C", ilk_gen=260, boy=36), "tablo", "Üreticinin mevsimlere göre işleri yalnız tablodadır.", "zor"),
6: onar("Sıklığı doğru söyler ama nedenini belirtmez; ankette 'Why?' sütunu vardır.", "Ali'nin satırındaki nedeni Can'a ait sanır.", "Genel bir bilgi söyler; Can'ın sıklığını ve nedenini aktarmaz.", "B",
  secenekler=["I often play football after school with Ali.", "I often play football because I love my team.", "I often play football because it keeps me fit.", "I love football because it is a team sport."]),
7: onar("Erken kalkma bilgisini bulur, 'never miss' ifadesinin 'her zaman gitmek' olduğunu görmez.", "'Sometimes play' ile 'every day' ifadelerini aynı sıklık sayar.", "Piyano bilgisini doğrular, masa tenisindeki 'sometimes' zarfını atlar.", "C"),
8: onar("'Because' geldiği için cümleyi mantıklı sayar; sevilen bir şey seyrek yapılmaz.", "'Rarely' ile 'every day' ifadelerinin çeliştiğini fark etmez.", "Çizgi film sevmeyi az izlemenin nedeni sanır; tersine çok izlemenin nedenidir.", "C"),
9: onar("Paten ile voleybol çubuklarının değerlerini yer değiştirir; 1, 4'ten azdır.", "Yoga çubuğunu küçük görüp sıfır sayar; yoga iki gündür.", "En yüksek çubuğu 'always' sanır; dört gün her gün demek değildir.", "B"),
10: onar("Zarfı 'play' gibi asıl fiillerdeki yerine, 'is'ten önce koyar.", "Zarfı sıfattan sonra yazar; 'late' zarftan sonra gelmelidir.", "Türkçedeki 'Her zaman Emre…' sırasını İngilizceye taşır.", "B"),
11: onar("Park konusunu görür ama geçmişte bir kez yapılan geziyi anlatır.", "Takvimdeki tekrar eden günler yerine yalnız yarınki planı söyler.", "Pazar günkü büyükanne ziyaretini bütün hafta sonu sanır; cumartesi park vardır.", "C",
  secenekler=["I went there last year because it was my birthday.", "I'm going there tomorrow because the weather is nice.", "I go there every Saturday because I like being outdoors.", "I never go there at weekends because I visit Grandma."]),
12: onar("'Usually' zarfının 'most mornings' ile aynı sıklığı anlattığını bilmez.", "'Because I need energy' cümlesini kahvaltının yararı olarak okumaz.", "Arda'nın düzenli kahvaltı etmesinden buna önem verdiğini çıkaramaz.", "A",
  veri="Arda 'usually' yani çoğu sabah büyük bir kahvaltı eder; 'never eats breakfast' bununla çelişir."),
13: yen("KG8", "konuşma sınavı puan kartı", "1, 4 ve 5 ile aynı haftalık ikon çizelgesi",
  "In the speaking exam, the topic is \"My eating habits\". The teacher gives points with this card.\n\n**Which student gets three points?**",
  sec("A", "Tolga: \"I rarely eat chips because they make me thirsty.\"", [
    ("Irmak: \"I rarely eat chips at school or at my friend's house.\"", "Zarfı ve konuyu görür, neden bildiren bölümün eksik olduğunu atlar."),
    ("Kuzey: \"I eat an apple in the morning because it is healthy.\"", "'Because' cümlesine bakar, sıklık zarfı kullanılmadığını görmez."),
    ("Yasemin: \"I often run in the park because it is relaxing.\"", "Zarf ve nedeni bulur, konunun yeme alışkanlığı olmadığını fark etmez.")]),
  "Her cümle karttaki üç ölçütle ayrı ayrı puanlanır.", "Tolga: konu (chips) + zarf (rarely) + neden (because...) = 3. Irmak 2, Kuzey 2, Yasemin 2 puan.", "Üç puanın hepsini alan Tolga'dır.",
  lambda y: F.tablo(y, "SPEAKING EXAM · Points", ["The student ...", "Point"], [["speaks about the topic", "1"], ["uses a frequency adverb", "1"], ["gives a reason", "1"]], renk="#C2569B", ilk_gen=1000, boy=40), "tablo", "Puan ölçütleri yalnız sınav kartındadır.", "zor"),
15: onar("Zaman bilgisiyle ilgili bir neden uydurur; sunumda böyle bir cümle yoktur.", "Hafta sonu dinlendiğini duymaz, koşmayı nedenle karıştırır.", "Takım üyesi olmasını duyar ama takımı sevmediğini kendisi ekler.", "D",
  veri="'I never eat fast food because I want to be healthy' cümlesinde 'because'den sonraki bölüm nedendir."),
16: yen("KG17", "geç gelen otobüs", "SI1'deki okula gidiş çizelgesiyle aynı",
  "Every student in the English club explains one habit. Nazlı's friends don't hear the middle part of her talk:\n\n<i>\"I live far from school, and my bus often comes late. ______ That's why I'm never late for the first lesson.\"</i>\n\n**Which sentence is Nazlı's missing sentence?**",
  sec("C", "So I always leave home half an hour early.", [
    ("So I usually wait for the next bus at home.", "Otobüsün geç gelmesine bağlar ama bu davranış okula geç kalmaya yol açar."),
    ("So my teacher is often angry with the driver.", "'So' ile bağlanabildiği için seçer; derse geç kalmamayı açıklamaz."),
    ("So I sometimes miss the first lesson.", "İlk cümlenin beklenen sonucunu yazar; son cümledeki 'never late' ile çelişir.")]),
  "Eksik cümle hem öncekinin sonucu hem sonrakinin nedeni olmalıdır.", "Otobüs sık sık gecikir → erken çıkar → derse hiç geç kalmaz.", "İki yandaki cümleyi de bağlayan C'dir."),
17: onar("Yorgunluğu açıklamaz; uygulamadaki gece saatleriyle de çelişir.", "Sabahları sevmeyi yorgunluğun nedeni sanır; tabloya bakmaz.", "'How are you?' sorusuna verilen kalıp yanıtı seçer; neden sorulmuştur.", "A",
  secenekler=["Because I often play computer games until midnight.", "Because I always go to bed early on school nights.", "Because I like mornings and I love your lessons.", "I'm fine, thanks. I'm never tired in the mornings."]),
18: yen("KG2", "okul zamanı ve tatil", "1, 4 ve 13 ile aynı haftalık ikon çizelgesi",
  "Ilgaz compares his days in school time with his days in the holidays. He wants to tell the class about a habit that never changes.\n\n**Which sentence should Ilgaz say?**",
  sec("B", "I always walk my dog at six because he gets bored at home.", [
    ("I always get up at seven because I don't like sleeping late.", "Okul zamanı sütununu okur; tatilde ondan önce kalkmaz."),
    ("I always read before I sleep because it is relaxing.", "Tatil sütununu okur; okul zamanında uyumadan önce çantasını hazırlar."),
    ("I always have lunch at school because the food is delicious.", "Öğle yemeğinin iki sütunda da bulunmasına bakar, yerin değiştiğini görmez.")]),
  "Değişmeyen alışkanlık, iki sütunda da aynı olan satırdır.", "Get up: 7.00 / 10.00. Lunch: at school / at Grandma's. 6 p.m.: walk the dog / walk the dog. Before sleep: – / read.", "İki dönemde de aynı olan, saat altıda köpeği gezdirmektir.",
  lambda y: F.tablo(y, "Ilgaz's day", ["", "School time", "Holidays"], [["get up", "7 a.m.", "10 a.m."], ["lunch", "at school", "at Grandma's house"], ["6 p.m.", "walk the dog", "walk the dog"], ["before sleep", "check the school bag", "read a book"]], renk="#6AA84F", ilk_gen=320, boy=36), "tablo", "İki dönemin alışkanlıkları yalnız tablodadır."),
19: yen("KG6", "nedenden alışkanlığa", "SI1, W1 ve R1'de de bulunan cümle sıralama işi",
  "In a speaking game, one student reads only the reason, and the others guess the habit. Atlas reads this card:\n\n<i>\"... because the loud music hurts my ears.\"</i>\n\n**Which habit matches Atlas's reason?**",
  sec("D", "I never sit near the speakers at a concert ...", [
    ("I often go to rock concerts with my brother ...", "Konserle ilgili olduğu için seçer; rahatsız olan biri buna sık gitmez."),
    ("I usually play the drums in the evening ...", "Müzikle ilgili bir alışkanlık arar; davul sesi rahatsızlığı artırır."),
    ("I always turn up the radio in the car ...", "'Turn up' ifadesini 'sesi kısmak' sanır.")]),
  "Alışkanlık, nedenin mantıklı sonucu olmalıdır; olumsuz bir neden kaçınma davranışına götürür.", "Yüksek ses kulağını acıtan kişi ses kaynağından uzak durur: never sit near the speakers.", "Atlas'ın nedenine uyan alışkanlık D'dir."),
20: onar("'Hardly ever eat sweets' ifadesini 'severek yer' diye anlar.", "'After dinner' ifadesini akşam yemeğini atlamak sanır.", "'Hardly ever' ifadesindeki 'ever' sözcüğüne bakıp her gün anlamını çıkarır.", "C",
  veri="Tatlıyı neredeyse hiç yemez (hardly ever), yemekten sonra genellikle meyve yer (usually eat fruit)."),
}
O = {
1: dict(karar="onar", kurgu="KG7", parts=[
  ("Write a sentence about Selin. Use a frequency adverb.", "Selin often goes cycling.", 3, (1, "Doğru zarfı yazıp fiile '-es' eklemeyen cümle 1 puan alır.")),
  ("Write a sentence about Mert. Use a frequency adverb.", "Mert sometimes plays tennis.", 3, (1, "Doğru zarfı yazıp fiile '-s' eklemeyen cümle 1 puan alır.")),
  ("Mert wants to be better at tennis. Give him one suggestion with a frequency adverb, and explain it with \"because\".", "You should often play tennis because two days a week aren't enough.", 4, (2, "Öneri yazıp nedenini 'because' ile açıklamayan cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG15", parts=[
  ("Write about Deniz's mornings. Use two pictures.", "I usually get up at quarter past seven. I have breakfast at quarter to eight.", 4, (2, "İki resimden yalnız birini doğru anlatan cevap 2 puan alır.")),
  ("Write about his afternoons. Use the days in the picture and give a reason.", "I often play basketball on Mondays, Wednesdays and Fridays because I love it.", 3, (2, "Günleri ya da sıklığı doğru yazıp neden vermeyen cevap 2 puan alır.")),
  ("Deniz wants to sleep nine hours and a half. Decide if his bedtime is right. Explain with the times in the pictures.", "It isn't right. He goes to bed at 10 p.m. and gets up at 7.15 a.m., so he sleeps nine hours and fifteen minutes.", 3, (1, "Kararını yazıp yatma ve kalkma saatlerini kullanmayan cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG17", parts=[
  ("Complete the sentence with a reason: \"I always brush my teeth because ______.\"", "I want healthy teeth. / I don't want to go to the dentist.", 3, (1, "Dişle ilgili sözcük yazıp cümle kurmayan cevap (\"healthy teeth\") 1 puan alır.")),
  ("Complete the sentence with a reason: \"I often go to the library because ______.\"", "I like reading. / it is quiet there.", 3, (1, "Kütüphaneyle ilgili sözcük yazıp cümle kurmayan cevap 1 puan alır.")),
  ("A student writes, \"I never eat fast food because I eat it every weekend.\" Explain the problem in this sentence. Then write a better reason.", "\"Never\" and \"every weekend\" don't match. I never eat fast food because it is unhealthy.", 4, (2, "Çelişkiyi açıklayıp yeni neden yazmayan ya da yalnız yeni neden yazan cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG3", parts=[
  ("Write a sentence about Selin's cycling. Use a frequency adverb.", "She often goes cycling. (three days a week)", 3, (1, "Doğru zarfı yazıp fiile '-es' eklemeyen cümle 1 puan alır.")),
  ("Compare chess and dancing. Use \"more often than\".", "She dances more often than she plays chess.", 3, (1, "Hangisinin daha sık olduğunu yazıp 'more often than' kullanmayan cevap 1 puan alır.")),
  ("Selin says, \"I'm lazy. I never do any sports.\" Write if you agree. Use two pieces of information from the graph.", "I don't agree. She plays basketball five days a week and she goes cycling three days a week.", 4, (2, "Görüşünü yazıp grafikten yalnız bir bilgi kullanan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG7", parts=[
  ("Write notes for your talk. Choose three daily activities and one frequency adverb for each activity.", "breakfast – always; homework – usually; computer games – rarely", 3, (2, "Üç etkinlikten ikisine uygun zarf yazan cevap 2 puan alır.")),
  ("Write your talk for the video (4 sentences). Use your three frequency adverbs and one reason with \"because\".", "I always have breakfast at seven. I usually do my homework after school. I rarely play computer games because I like playing outside. I go to bed at ten.", 7, (4, "İki zarfı doğru yerde kullanan ama neden cümlesi bulunmayan konuşma 4 puan alır."))]),
}
