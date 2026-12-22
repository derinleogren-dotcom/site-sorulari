# İngilizce 7 · E7.3.SP1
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
1: onar("Saati doğru okur ama geçmiş gün için geniş zaman kullanır.", "Futbol oynadığı 11 a.m. satırını müze satırı sanır.", "Kahvaltı saatini akşamki filmin saati sanır.", "A",
  veri="Çizelgede 2 p.m. satırında 'visited the museum' yazar ve olay geçen cumartesi olmuştur.", sonuc="I visited the museum at 2 p.m."),
2: yen("KG17", "tiyatroda elektrik kesintisi", "1, 13 ve O1 ile aynı saatli gün çizelgesi",
  "Defne is an actress. She describes an evening in her theatre with three notes, but one note is missing.\n\n**What does Defne say for the missing part?**",
  sec("C", "We finished the play with the lights of our phones.", [("We learned our words two months before the play.", "Oyundan önceki hazırlığı anlatır; ışıklar söndükten sonrasını değil."), ("We are going to play again in the same theatre.", "Gelecekteki bir planı söyler; boşluk geçmiş bir olay ister."), ("We went home early because nobody came to the play.", "Alkışlayan izleyicilerle çelişir; salonda insanlar vardır.")]),
  "Eksik olay bir öncekinin sonucu, bir sonrakinin nedeni olmalıdır.", "Işıklar söndü → ? → izleyiciler beş dakika alkışladı. Alkışın nedeni oyunu sürdürmeleridir.", "Zinciri tamamlayan cümle C'dir.",
  lambda y: K8.akis(y, ["The lights in the theatre went out in the middle of the play.", "?", "Everybody stood up and clapped for five minutes."], baslik="My best evening"), "akış", "Eksik parçanın önündeki ve arkasındaki olaylar yalnız şemadadır."),
3: onar("Üç fotoğrafı sondan başa doğru anlatır.", "Birinci ve ikinci fotoğrafın yerini değiştirir.", "Tek bir tatil gününü her gün yapılan bir iş gibi anlatır.", "A",
  secenekler=["First we went to the beach. Then we swam. Finally, we had dinner.", "First we had dinner. Then we swam. Finally, we went to the beach.", "First we swam. Then we went to the beach. Finally, we had dinner.", "First we go to the beach. Then we swim. Finally, we have dinner."],
  sonuc="Fotoğrafların sırasını geçmiş zamanla veren cümle A'dır."),
4: onar("'Last year' ifadesine karşın fiili yalın bırakır.", "Geniş zaman -s ekini 'I' öznesiyle kullanır.", "-ing biçimini yardımcı fiil olmadan kullanır.", "D",
  veri="'Last year' geçmiş zaman ister; make düzensizdir ve geçmiş biçimi made'dir. 'put' da geçmiştedir."),
5: yen("KG7", "ilk uçak yolculuğu", "7, 18 ve O3 ile aynı yaşam zaman çizelgesi",
  "Lale flew for the first time last week. Her cousin asks, \"How did you feel?\" Lale draws this graph and then describes her journey. In the graph, 1 means \"very scared\" and 5 means \"very happy\".\n\n**Which description matches Lale's graph?**",
  sec("B", "I was happy at home, but I was very scared when the plane took off. In the air I felt better, and I was very happy when we landed.", [
    ("I was scared at home, but I was very happy when the plane took off. In the air I felt bad, and I was very scared when we landed.", "Ölçeği ters okur; 1'i mutlu, 5'i korkmuş sanır."),
    ("I was happy at home and very happy when the plane took off. In the air I was scared, and I felt better when we landed.", "Kalkıştaki en düşük noktayı en yüksek nokta sanır."),
    ("I was happy at home, but I was very scared when the plane took off. In the air I felt worse, and I was still scared when we landed.", "Kalkıştan sonra çizginin yükseldiğini görmez.")]),
  "Çizginin her noktası ölçekteki duyguyla eşlenip sırayla anlatılır.", "Home: 4; take-off: 1; in the air: 3; landing: 5.", "Mutlu → çok korkmuş → daha iyi → çok mutlu sırası B'dedir.",
  lambda y: F.cizgi(y, "My first flight", ["at home", "take-off", "in the air", "landing"], [("Lale", [4, 1, 3, 5])], birim="feeling", ymax=5, adim=1, H=760), "grafik", "Lale'nin duyguları yalnız grafiktedir.", "zor"),
6: onar("III. cümleyi atlar; Can 'it was fun' diye yazmıştır.", "Havanın eksi on beş derece olduğunu görmez, II'yi doğru sayar.", "Kayak ve eğlenceyi doğru bulur, hava bilgisini denetlemez.", "A"),
7: yen("KG4", "kendi kendisiyle çelişen dağ öyküsü", "5, 18 ve O3 ile aynı yaşam zaman çizelgesi",
  "Tarık tells his friends about a day in the mountains. His sister Nil listens and says, \"One of your sentences can't be true!\"\n\n<i>\"We left all our phones at home that day. (I) We walked to the top of the mountain in three hours. (II) I sent a photo to my mum from there. (III) On the way back, it started to rain. (IV) We came home at six, and our clothes were wet.\"</i>\n\n**Which sentence can't be true?**",
  sec("B", "II", [("I", "Üç saatlik yürüyüşte öykünün geri kalanıyla çelişen bir şey yoktur."), ("III", "Yağmurun IV'teki ıslak giysileri açıkladığını görmez."), ("IV", "Islak giysilerin nedenini III. cümlede bulamaz.")]),
  "Bir öyküdeki her cümle daha önce verilen bilgilerle tutarlı olmalıdır.", "İlk cümle: 'We left all our phones at home.' II: 'I sent a photo to my mum from there.' Telefonsuz fotoğraf gönderilemez.", "Çelişen cümle II'dir."),
8: onar("Programda şarkı söyleyen kişi Ece'dir, Emre değildir.", "Gitar çalan Can'ın satırını Emre'nin satırı sanır.", "'Everyone clapped' sözünü Emre'nin alkışladığı biçiminde anlar.", "C"),
9: onar("Geçmişteki günü şimdiki zamanla anlatır, korkuyu da atlar.", "Günlükte geçmeyen kızgınlık ve sıkılma duygularını ekler.", "Yaşanmış bir günü gelecek zamanla anlatır.", "B",
  secenekler=["I am excited about my new school.", "I was excited but a little scared.", "I was angry and bored in class.", "I will be happy at my new school."]),
10: yen("KG18", "felaket bir yemek dersi", "4 ve 16 ile aynı tek sözcüklük boşluk doldurma",
  "On Monday, Arda tells his friends about his first cooking lesson:\n\n<i>\"My first cooking lesson was a disaster! ______ Everybody drank three glasses of water after the first bite.\"</i>\n\n**Which sentence supports Arda's idea?**",
  sec("C", "I put salt in the cake, not sugar.", [("There were ten students in the kitchen.", "Dersle ilgili bir sayı verir ama kötü geçtiğini göstermez."), ("Our teacher gave us a cake recipe.", "Dersin nasıl başladığını anlatır; 'disaster' görüşünü desteklemez."), ("The lesson finished at five o'clock.", "Bitiş saatini söyler; dersin nasıl geçtiğini göstermez.")]),
  "Bir görüşü destekleyen cümle, o görüşün nedenini gösteren bir olay anlatır.", "Görüş: 'It was a disaster.' Sonraki cümle: herkes su içti. Pastaya şeker yerine tuz koymak ikisini de açıklar.", "Destekleyen cümle C'dir."),
11: onar("Grafiğin en kısa sütununu en uzun sütun sanır; o sütun 2'dir.", "'Relatives' sütunundaki sekiz öğrenciyi görmez.", "Evde kalan 6 ile denize giden 12 öğrenciyi ters karşılaştırır.", "C",
  secenekler=["Most students went abroad last summer.", "Nobody visited their relatives.", "The seaside was the most popular place.", "More students stayed at home than went to the seaside."]),
12: onar("Genel bir beğenisini söyler; belirli bir günü anlatmaz.", "Daha yaşanmamış, yarınki bir günden söz eder.", "Şu anki sınıfını söyler; bir anısını anlatmaz.", "D",
  secenekler=["I like Sundays the most because I can sleep late in the morning.", "Tomorrow is my birthday, and my friends are going to come.", "I am in the seventh grade, and I have got a baby brother.", "It was the day my baby brother was born. I held him first."],
  veri="'Was' ile sorulan en güzel gün yaşanmış bir gündür; D'de 'was born' ve 'held' geçmiş zamandadır.", sonuc="Geçmiş bir deneyimi anlatan yanıt D'dir."),
13: onar("12.30'daki yemeğin kendisini yemekten sonraki iş sanır.", "Sabah 07.30'daki yolculuğu öğleden sonraya yerleştirir.", "Kale ziyaretinin yemekten önce, 10.00'da olduğunu görmez.", "D"),
14: onar("'Went' fiilinin 'go'nun doğru geçmişi olduğunu bilmez.", "'Met' fiilinin 'meet'in doğru geçmişi olduğunu bilmez.", "'Had' fiilinin 'have'in doğru geçmişi olduğunu bilmez.", "B",
  secenekler=["Sentence I", "Sentence II", "Sentence III", "Sentence IV"],
  veri="'Read' düzensiz bir fiildir; geçmişte de 'read' yazılır, yalnız okunuşu değişir: I read two books."),
15: yen("KG15", "fişten bir günü anlatma", "SI1'deki heykel sahnesiyle aynı resim ve olay",
  "Derin keeps all the receipts from her holidays. Her friend finds one in her bag and asks, \"What did you do that day?\"\n\n**Which sentence can Derin say, according to the receipt?**",
  sec("D", "We visited the aquarium in the morning, and later we bought a toy shark.", [("We bought a toy shark in the morning, and later we visited the aquarium.", "İki saatin sırasını ters okur; oyuncak öğleden sonra alınmıştır."), ("We visited the aquarium in the evening, and we didn't buy anything.", "11.20'yi akşam sanır ve hediyelik satırını görmez."), ("We visited the aquarium with three adults and one student.", "Yetişkin ve öğrenci sayılarının yerini değiştirir.")]),
  "Fişteki saat, sayı ve ürün bilgileri geçmiş zamanlı anlatıma çevrilir.", "11.20 tickets: 3 students, 1 adult; 14.05 gift shop: 1 toy shark.", "Sırayı ve olayları doğru anlatan cümle D'dir.",
  lambda y: F.afis(y, "SEA WORLD · RECEIPT", [("Date", "17 August"), ("11.20", "aquarium tickets: 3 students, 1 adult"), ("14.05", "gift shop: 1 toy shark"), ("Total", "740 TL")], renk="#1B7F9C", boy=42), "fiş", "O günün saatleri ve alınanlar yalnız fiştedir."),
16: yen("KG2", "aynı konser, iki anlatım", "4 ve 10 ile aynı tek sözcüklük boşluk doldurma",
  "Ela and Mert went to the same concert. They describe it to their friends at school.\n\n<i>Ela: The concert was amazing! The singer wore a white dress. It rained, but we danced all night.\nMert: I didn't like it. The music was too loud, and the singer wore a red dress. My shoes got wet because of the rain.</i>\n\n**Which information is the same in both descriptions?**",
  sec("D", "It rained at the concert.", [("The concert was amazing.", "Yalnız Ela'nın görüşüdür; Mert konseri beğenmemiştir."), ("The music was too loud.", "Yalnız Mert söyler; Ela müziğin sesinden söz etmez."), ("The singer's dress was white.", "Ela'nın bilgisini alır; Mert kırmızı elbise der.")]),
  "İki anlatımdaki bilgiler yan yana konur; ikisinde de geçen aranır.", "Ela: 'It rained.' Mert: 'My shoes got wet because of the rain.'", "İki anlatımda da ortak olan bilgi yağmurdur."),
17: onar("Büyükannenin bilgisayarı olmadığını söylediğini kaçırır.", "'I played outside every day' cümlesinin tersini seçer.", "'We made our own toys' cümlesini satın almak diye anlar.", "A",
  secenekler=["Children's lives were different in the past.", "Grandma had a computer when she was a child.", "Grandma never played outside with friends.", "Grandma bought all her toys from a shop."]),
18: yen("KG8", "bir dakikalık öykü", "5, 7 ve O3 ile aynı yaşam zaman çizelgesi",
  "The school podcast wants short stories from students. The podcast team shares these rules.\n\n**Which story can the team choose?**",
  sec("B", "I saw a dolphin near Kaş last July. I was so happy!", [("I saw a dolphin last July. It was big and grey.", "Zamanı yazar ama yeri ve duyguyu unutur."), ("I often see dolphins near Kaş. They make me happy.", "Bir alışkanlık anlatır; yaşanmış tek bir olay yoktur."), ("I was very happy last July. We had a great time.", "Zamanı ve duyguyu yazar, yeri söylemez.")]),
  "Öyküde kuralların hepsi birlikte aranır: geçmiş olay, yer, duygu.", "B: saw, last July → geçmiş; near Kaş → yer; so happy → duygu.", "Bütün kurallara uyan öykü B'dir.",
  lambda y: F.afis(y, "ONE-MINUTE STORIES", ["Tell us about ONE past event.", "Say where it was.", "Say how you felt."], ana_ikon="radyo", renk="#D1495B", alt="School Podcast", boy=46), "kural", "Öykülerin uyması gereken kurallar yalnız duyurudadır.", "zor"),
19: onar("'Didn't go' olumsuz fiilini olumlu gibi okur.", "'I was ill' cümlesinin sağlıklı anlamına geldiğini sanır.", "Dünkü olayı her gün yapılan bir iş gibi yorumlar.", "A",
  secenekler=["Ece wasn't at school yesterday.", "Ece went to school yesterday.", "Ece was healthy yesterday.", "Ece goes to school every day."],
  veri="'I didn't go to school yesterday because I was ill.' cümlesi, dün okulda olmadığını ve nedenini söyler.", sonuc="Ece wasn't at school yesterday."),
20: onar("Geçen hafta sonu sorulurken her hafta yaptığını anlatır.", "Geçmiş sorulurken yarınki planını söyler.", "Kendi hafta sonunu anlatmak yerine yeni bir soru sorar.", "C",
  secenekler=["I go to birthday parties every weekend.", "I am going to go to a party tomorrow evening.", "I went to my cousin's party and danced.", "Do you like birthday parties, too?"],
  veri="Soru 'How was your weekend?' biçimindedir; 'It was great!' yanıtından sonra geçmiş zamanlı bir ayrıntı gelir.", sonuc="I went to my cousin's party and danced."),
}
O = {
1: dict(karar="onar", kurgu="KG17", parts=[
  ("Write two sentences about Emre's morning. Use the times.", "He had breakfast at half past eight. He went swimming at ten.", 3, (1, "Yalnız bir etkinliği doğru saat ve geçmiş zamanla yazan cevap 1 puan alır.")),
  ("Write one sentence about his afternoon and evening. Use \"and then\".", "He visited his cousins at three, and then he played chess at eight.", 3, (1, "İki etkinlikten yalnız birini geçmiş zamanla yazan cevap 1 puan alır.")),
  ("Emre says, \"I was very hungry after my second activity.\" Explain why. Use the table.", "He went swimming, and he had breakfast before that, so he needed food again.", 4, (2, "Yalnız \"he went swimming\" yazıp açlıkla ilişkisini kurmayan cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG4", parts=[
  ("Write the past forms of these verbs: go, see, have.", "went, saw, had", 3, (2, "Üç fiilden yalnız ikisinin geçmiş biçimini doğru yazan cevap 2 puan alır.")),
  ("Write two sentences for Kerem's zoo story. Use two of these verbs.", "We went to the zoo last Sunday. I saw a baby elephant.", 4, (2, "İki cümleden yalnız birini doğru geçmiş zamanla kuran cevap 2 puan alır.")),
  ("Kerem writes, \"I didn't saw the lions.\" Correct the sentence and explain the rule.", "I didn't see the lions. We use the first form of the verb after \"didn't\".", 3, (1, "Cümleyi düzeltip kuralı yazmayan cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG7", parts=[
  ("Write Grandma Nermin's life story in three sentences. Start with \"Grandma Nermin was born\".", "Grandma Nermin was born in Sinop in 1956. She started working at the post office in 1975. She got married in 1979.", 6, (4, "Çizelgedeki olaylardan yalnız ikisini doğru yıl ve geçmiş zamanla yazan cevap 4 puan alır.")),
  ("Yusuf says, \"My grandma got married in İzmir.\" Decide if the timeline supports this. Explain with the years.", "It doesn't, because she got married in 1979, but she moved to İzmir in 1988.", 4, (2, "Desteklemediğini yazıp iki yılı karşılaştırmayan cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the place where most students went.", "Their grandparents' village.", 2, None),
  ("Write one sentence to compare two places in the graph. Use the past tense.", "More students went to a ski resort than went abroad.", 4, (2, "Sayıları doğru verip karşılaştırma yapmayan bir cümle 2 puan alır.")),
  ("Ms Arslan says, \"Most of you travelled during the holiday.\" Decide if she is right. Explain with the numbers.", "She is right because sixteen students travelled, and only seven stayed at home.", 4, (2, "Haklı olduğunu yazıp 16 ve 7 sayılarını karşılaştırmayan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG8", parts=[
  ("Describe an unforgettable day in your life in four sentences. Write when it was, where you were, what happened and how you felt.", "It was 12 June last year. I was at my grandpa's farm in Tokat. A baby horse was born that morning. I was surprised and very happy.", 7, (4, "Dört bilgiden ikisini ya da üçünü geçmiş zamanla yazan cevap 4 puan alır.")),
  ("Explain why you will never forget that day. Write one sentence with \"because\".", "I will never forget it because I gave the baby horse its name.", 3, (1, "Yalnız duygusunu yineleyip yeni bir neden yazmayan cevap 1 puan alır."))]),
}
