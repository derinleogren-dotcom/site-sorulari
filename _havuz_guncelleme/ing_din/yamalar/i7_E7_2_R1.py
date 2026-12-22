# İngilizce 7 · E7.2.R1
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, zorluk=None, tip=None, istem=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran,
             gorsel_kaynak=None, cizim_tarif=None, tip=tip or ("Görselli · " if g else "Bağlam · ") + alan, kok_tipi="olumlu", **k)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    if zorluk: d["zorluk"] = zorluk
    if istem: d["istem"] = istem
    return d
def onar(a, b, c, harf, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [1, 8, 13, 17]
BO = []
T = {
2: onar("Aynı metindeki çalışma süresini lakabın nedeni sanır.", "Madalya sayısını neden sayar; lakap başarıyla değil boy ve güçle ilgilidir.", "'Strong' sözcüğünü bulur ama boy bilgisini tersine çevirir.", "D"),
3: yen("KG17", "goalball maçında sessizlik", "1 ve 2 ile aynı Naim Süleymanoğlu metni",
  "A sports magazine introduces goalball:\n\n<i>Goalball is a team sport for people who can't see well. All the players wear dark masks, so nobody can see anything. The ball is heavy, and there are small bells in it. The players try to stop the ball with their bodies. During the game, the audience must be quiet.</i>\n\n**Why must the audience be quiet during the game?**",
  sec("C", "Because the players find the ball by its sound.", [
    ("Because the players are tired of the heavy ball.", "Topun ağırlığını sessizlik kuralına bağlar; metinde yorgunluktan söz edilmez."),
    ("Because the players can't see the audience well.", "Maske bilgisini doğrudan seyirciye bağlar, ziller arasındaki ilişkiyi atlar."),
    ("Because the players stop the ball with their bodies.", "Oyunun oynanışını yineler; bunun seyirci kuralını nasıl açıkladığını düşünmez.")]),
  "Neden metinde doğrudan yazmaz; iki bilgi birleştirilerek çıkarılır.", "Oyuncular göremez (dark masks) + topun içinde zil vardır (small bells) → topu ses yoluyla bulurlar.", "Gürültü zillerin sesini bastıracağı için seyirci sessiz olmalıdır.", zorluk="zor"),
4: onar("Cumartesi maçını ve öteki günleri de antrenman sayar.", "Üç antrenman gününden birini sayarken atlar.", "Cumartesi maç günüdür; onu tek antrenman günü sanır.", "A",
  veri="Metinde 'We train on Mondays, Wednesdays and Fridays' yazar; panoda da bu üç günde top işareti vardır."),
5: yen("KG8", "havuz kuralları", "4 ile aynı Ece metni; 'because' cümlesini kopyalatıyor",
  "Four people are at the city swimming pool today. The rules are on the wall next to the entrance.\n\n**Who can go into the pool now?**",
  sec("C", "Yiğit, 13: He is alone, he has got a cap and he is wet from the shower.", [
    ("Mina, 9: She is alone, she has got a cap and she is wet from the shower.", "Bone ve duşu denetler, 12 yaşından küçüklerin yalnız giremeyeceğini atlar."),
    ("Orhan, 40: He is with his son, and he is wet from the shower.", "Yetişkin olmasını yeterli sayar; bonesi olduğu yazmıyor."),
    ("Selda, 15: She is with her friends, and she has got a new cap.", "Boneyi görür, duş alma kuralını gözden kaçırır.")]),
  "Her kişi üç kuralla ayrı ayrı denetlenir.", "Yiğit 13 yaşında (yalnız girebilir), bonesi var, duş almış. Mina 9 yaşında ve yalnız; Orhan'ın bonesi, Selda'nın duşu eksik.", "Bütün kurallara uyan kişi Yiğit'tir.",
  lambda y: F.afis(y, "POOL RULES", ["Always have a shower before you go in.", "Always wear a swimming cap.", "Children under 12 can't swim without an adult."], renk="#1D7FA8", boy=42), "afiş", "Havuza giriş koşulları yalnız duvardaki kurallardadır."),
6: yen("KG1", "okullar arası turnuva", "7, 8 ve 19 ile aynı gün–saat çizelgesi",
  "Four schools are in a football tournament. The school with the most points wins the cup. A win is three points and a draw is one point.\n\n**According to the table, which sentence is correct?**",
  sec("D", "Kartal never lost a match, but it didn't win the cup.", [
    ("Kartal won more matches than the other schools.", "Hiç yenilmemeyi en çok galibiyet sanır; en çok kazanan Şahin'dir."),
    ("Deniz has got more points than Kartal because it won more.", "İki okulun da birer galibiyeti olduğunu görmez, puanları ters okur."),
    ("Umut lost all of its matches, so it is the last.", "Son sıradaki okulun her maçı kaybettiğini varsayar; bir beraberliği vardır.")]),
  "Galibiyet, yenilgi ve puan sütunları birlikte okunur; en az yenilen takım en çok puanı almış olmayabilir.", "Kartal: 0 yenilgi, 1·3 + 2·1 = 5 puan. Şahin: 1 yenilgi ama 2·3 = 6 puan.", "Kartal yenilmedi ama kupayı 6 puanla Şahin aldı.",
  lambda y: F.tablo(y, "Tournament results", ["School", "Won", "Drawn", "Lost", "Points"], [["Şahin", "2", "0", "1", "6"], ["Kartal", "1", "2", "0", "5"], ["Deniz", "1", "1", "1", "4"], ["Umut", "0", "1", "2", "1"]], renk="#6AA84F", boy=36), "tablo", "Maç sonuçları ve puanlar yalnız tablodadır.", "zor"),
7: onar("Can'ın boş olduğu cumayı değil kurs saatinin akşam olmasını arar; karate pazartesi ve perşembedir.", "Tek günlük kursları uygun sanır; okçuluk cumartesi günüdür.", "Cuma gününü bulur ama 17.00'de başlayan kursun 16.30'dan sonra olduğunu atlar.", "C",
  veri="Cuma günü iki kurs vardır: jimnastik 17.00'de, masa tenisi 15.00'te. Can 16.30'da evde olmalıdır."),
9: onar("En yüksek çubuğu seçer; o 'most popular' olan futboldur.", "'Fewer students like swimming than basketball' cümlesinde iki sporu karıştırır.", "En kısa çubuğu seçer; o 'least popular' olan voleyboldur.", "B"),
10: yen("KG15", "doğru raket boyu", "11 ve 12 ile aynı Ahmet metni",
  "Lina is starting a tennis course, and she is 138 cm tall. Her coach sends this message:\n\n<i>Hi Lina! The table on our website shows the right racket for your height. But if you play three times a week or more, take a racket which is one size bigger. We play on Mondays, Wednesdays and Saturdays, and you should come every time.</i>\n\n**Which racket should Lina buy?**",
  sec("C", "size 26", [
    ("size 23", "Tablonun ilk satırını okur; o satır 125 cm'ye kadar olanlar içindir."),
    ("size 25", "Boyuna uyan satırı bulur, mesajdaki 'one size bigger' kuralını uygulamaz."),
    ("size 27", "Kuralı iki kez uygular; bir boy yerine iki boy büyüğünü alır.")]),
  "Tablodan boya göre raket bulunur, sonra mesajdaki koşul uygulanır.", "138 cm → 25. Pazartesi, çarşamba, cumartesi = haftada üç kez → bir boy büyük: 26.", "Lina 26 numaralı raketi almalıdır.",
  lambda y: F.tablo(y, "Which racket is right for you?", ["Your height", "Racket size"], [["100 – 125 cm", "23"], ["126 – 140 cm", "25"], ["141 – 150 cm", "26"], ["over 150 cm", "27"]], renk="#8E9B2C", boy=38), "tablo", "Boya göre raket numarası yalnız tablodadır.", "zor"),
11: onar("Metindeki 'gets up at six o'clock' bilgisini 1. resimle eşlemez.", "'He runs for an hour' cümlesindeki koşuyu spor ayakkabısı resmine bağlamaz.", "'He trains with his team' cümlesini futbol topu resmiyle eşlemez.", "D",
  veri="Metin: 6.00 kalkış, bir saat koşu, öğleden sonra antrenman; 'He never eats junk food'. 4. resimde cips ve gazoz var."),
12: yen("KG3", "tekerlekli sandalye basketbolu", "10 ve 11 ile aynı Ahmet metni",
  "A student writes about wheelchair basketball on the school website:\n\n<i>Many people think that the basket is lower in wheelchair basketball, but it isn't. The court and the basket are the same as in standing basketball. When a player has got the ball, he or she can push the wheelchair only twice. Then the player must bounce, pass or throw the ball.</i>\n\nI. The basket is as high as in standing basketball.\nII. A player can always push the wheelchair three times with the ball.\nIII. After two pushes, a player can pass the ball to a friend.\n\n**Which statements are correct according to the text?**",
  sec("B", "I and III", [
    ("I only", "'Bounce, pass or throw' ifadesindeki seçeneklerden birinin arkadaşa pas vermek olduğunu görmez."),
    ("II and III", "İlk cümledeki yanlış düşünceyi gerçek sanır, 'only twice' sınırını da atlar."),
    ("I, II and III", "'Twice' sözcüğünün iki kez anlamına geldiğini bilmez.")]),
  "Yargılar metindeki kurallarla tek tek karşılaştırılır.", "'the same as in standing basketball' → I doğru. 'only twice' → II yanlış. 'must bounce, pass or throw' → III doğru.", "I ve III doğrudur."),
14: onar("'She never gives up' cümlesindeki olumsuzluğu çalışmamak diye anlar.", "Maç kaybeden birinin çekineceğini varsayar; metin bunu söylemez.", "Yenilginin ardından duyulan öfkeyi düşünür; metindeki açıklama vazgeçmemektir.", "A",
  veri="İki noktadan sonraki 'she never gives up, even when she loses a match' cümlesi 'determined' sözcüğünü açıklar."),
15: onar("Tablodaki 'Days: Tuesdays and Thursdays' satırını görmez.", "'Ages: 10–14' satırının öğrenci yaşını verdiğini anlamaz.", "'City Sports Centre' ifadesini kursun yeri olarak okumaz.", "D",
  veri="Duyuruda gün, yaş, yer ve öğretmen satırları vardır; ücretle ilgili bir satır yoktur."),
16: onar("'Only in the winter holiday' ifadesini her hafta sonu sanır.", "'It rarely snows there' cümlesini tersine çevirir.", "Az kaymasını sevmemesine bağlar; metin 'loves skiing' der.", "D",
  veri="İzmir'e nadiren kar yağar, Burak yalnız kış tatilinde Uludağ'a gider; yılın geri kalanında kayamaz."),
18: yen("KG18", "ucuz bir spor", "4 ile aynı Ece metni; 15 ile aynı 'metinde olmayan bilgi' işi",
  "A teen magazine has a page about skipping rope. The writer wants to show that it is a cheap sport.\n\n**Which sentence on the page supports this idea?**",
  sec("B", "You don't need anything except a rope and some space.", [
    ("You use your arms, your legs and your heart.", "Sağlık yararını anlatan cümleyi ucuzluk kanıtı sanır."),
    ("Ten minutes a day is enough for beginners.", "Az zaman istemesini az para istemesiyle karıştırır."),
    ("Boxers often skip rope before their matches.", "Ünlü sporcuların yapmasını ucuzluğun kanıtı sayar.")]),
  "Bir düşünceyi destekleyen cümle o düşüncenin konusuyla ilgili olmalıdır; burada konu paradır.", "'don't need anything except a rope' başka malzeme almak gerekmediğini söyler.", "Ucuz olduğunu destekleyen cümle B'dir.",
  lambda y: F.belge(y, "Jump, Jump, Jump!", "Skipping rope is great for everyone. You use your arms, your legs and your heart. You don't need anything except a rope and some space. Ten minutes a day is enough for beginners. Boxers often skip rope before their matches.", ust="Teen Sport · page 12", boy=42, ikonlar=("ip_atlama",), renk="#C2569B"), "belge", "Dergi yazısı yalnız sayfadadır."),
19: yen("KG5", "yağmurlu günde halk koşusu", "6, 7 ve 8 ile aynı gün–saat çizelgesi",
  "Hasan wants to join the children's run on Sunday. He reads the notice on the town website and checks the weather for Sunday.\n\n<i>TOWN RUN: The children's run starts at 10 a.m. in Lake Park. If it rains, the children run in the sports hall, and the run starts one hour later.</i>\n\n**Where and when should Hasan go on Sunday?**",
  sec("A", "to the sports hall at 11 a.m.", [
    ("to the sports hall at 10 a.m.", "Yer değişikliğini fark eder, 'one hour later' bilgisini atlar."),
    ("to Lake Park at 10 a.m.", "Hava durumuna bakmaz, duyurunun ilk cümlesini uygular."),
    ("to Lake Park at 11 a.m.", "Saat değişikliğini uygular ama yağmurda yerin de değiştiğini görmez.")]),
  "'If it rains' koşulu hava durumuna bakılarak sınanır; koşul gerçekleşirse iki bilgi de değişir.", "Pazar yağmurlu → yer: sports hall; saat: 10.00 + 1 saat = 11.00.", "Hasan 11.00'de spor salonuna gitmelidir.",
  lambda y: F.izgara(y, ["gunes_disk", "bulut", "yagmur_bulutu"], None, sutun=3, alt_yazilar=["Friday · 19 °C", "Saturday · 16 °C", "Sunday · 13 °C"]), "hava durumu", "Pazar günü yağmur yağacağı yalnız hava durumu kartındadır."),
20: yen("KG7", "koşu planı", "L1 ve W1'deki haftalık top çizelgesiyle aynı",
  "Berna wants to start running. Her trainer writes some rules for her, and then Berna finds four plans on the internet.\n\n<i>Never run on two days one after the other. Your longest run should always be on Sunday. Don't run more than 10 km on any day.</i>\n\n**Which plan follows the trainer's rules?**",
  sec("A", "Plan I", [
    ("Plan II", "Salı ve çarşamba art arda koşulduğunu görmez."),
    ("Plan III", "En uzun koşunun pazar değil perşembe olduğunu atlar."),
    ("Plan IV", "Pazar günkü 12 km'nin 10 km sınırını geçtiğini gözden kaçırır.")]),
  "Metindeki üç kural tablodaki her satıra ayrı ayrı uygulanır.", "Plan I: salı 4, perşembe 5, pazar 8 km; art arda gün yok, en uzun koşu pazar, 10 km aşılmıyor.", "Üç kurala da uyan plan I'dir.",
  lambda y: F.tablo(y, "Running plans (km)", ["Plan", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], [["I", "", "4", "", "5", "", "", "8"], ["II", "", "4", "5", "", "", "", "8"], ["III", "4", "", "", "8", "", "", "6"], ["IV", "", "4", "", "6", "", "", "12"]], renk="#E98A3A", ilk_gen=180, boy=36), "tablo", "Planların günleri ve uzunlukları yalnız tablodadır.", "zor"),
}
O = {
1: dict(karar="yenile", kurgu="KG17", baglam_alani="yağlı güreş", neden="T1–T3 ile aynı Naim Süleymanoğlu metni; üç alt soru da tek bilgi kopyalama", uyaran="metin",
  kok="Read the text from a travel magazine and answer the questions.\n\n<i>Oil wrestling is a very old sport in Türkiye. The wrestlers wear special leather trousers, and they put olive oil on their bodies before the match. It is difficult to hold a person with oil on his body, so the wrestlers need very strong hands. Every summer, people come to Edirne to watch the famous Kırkpınar matches.</i>",
  parts=[
  ("Write what the wrestlers wear.", "They wear special leather trousers.", 2, None),
  ("Explain why oil wrestling needs very strong hands. Use \"because\".", "Because the wrestlers put olive oil on their bodies and it is difficult to hold them.", 4, (2, "\"Because it is difficult\" yazıp zeytinyağından söz etmeyen cevap 2 puan alır.")),
  ("A tourist writes, \"I'm going to visit Edirne in January and watch the Kırkpınar matches.\" Write a short answer to the tourist. Use information from the text.", "You can't watch the matches in January because they are in summer. You should go to Edirne in summer.", 4, (2, "Planın yanlış olduğunu yazıp maçların yazın yapıldığını belirtmeyen cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG15", parts=[
  ("Write the days and the time of ice skating.", "On Tuesdays and Fridays at 6 p.m.", 2, (1, "Yalnız günleri ya da yalnız saati yazan cevap 1 puan alır.")),
  ("Compare badminton and climbing in one sentence. Use \"more often than\".", "The members play badminton more often than they go climbing. (Three times a week and once a week)", 4, (2, "Haftadaki sayıları doğru yazıp karşılaştırma cümlesi kurmayan cevap 2 puan alır.")),
  ("Ela has got guitar lessons on Mondays and Fridays. Choose one sport that she can do every time, and explain your choice.", "Climbing, because it is on Saturdays and she is free on that day.", 4, (2, "Doğru sporu yazıp gitar günleriyle karşılaştırmayan cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG18", parts=[
  ("Write what Ahmet does between 4 p.m. and 6 p.m.", "He trains with his team.", 2, None),
  ("Write two things in the timetable that keep Ahmet fit.", "He runs in the morning. He has a healthy breakfast. (He never eats junk food.)", 4, (2, "Yalnız bir sağlıklı alışkanlık yazan cevap 2 puan alır.")),
  ("Ahmet's friend invites him to a concert at 9 p.m. The concert is two hours long. Decide if Ahmet can go. Explain with the timetable.", "He can't go because the concert finishes at 11 p.m. and he goes to bed at 10 p.m.", 4, (2, "\"He can't go\" yazıp yatma saatiyle konserin bitişini karşılaştırmayan cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG8", parts=[
  ("Write the number of students who like swimming.", "Six.", 2, None),
  ("Compare basketball and volleyball in one sentence. Use the numbers in the graph.", "Nine students like basketball, but four students like volleyball. / Basketball is more popular than volleyball (9 > 4).", 4, (2, "Karşılaştırmayı doğru kurup sayıları yazmayan cevap 2 puan alır.")),
  ("The school can buy equipment for only two sports. Choose the two sports for Class 7-A and explain your choice with the graph.", "Football and basketball, because they are the most popular sports in the class (14 and 9 students).", 4, (2, "İki sporu yazıp grafikteki verilerle gerekçelendirmeyen cevap 2 puan alır."))]),
5: dict(karar="yenile", kurgu="KG10", baglam_alani="koşan büyükanne", neden="T4 ile aynı Ece metni", uyaran="metin",
  kok="A local newspaper writes about Nermin Teyze.\n\n<i>Nermin Teyze is seventy-one, and she runs in the park four times a week. She never runs alone, because she sometimes feels dizzy. Her grandson always goes with her. She hardly ever takes the lift at home. \"I live on the fourth floor, and the stairs are my gym,\" she says.</i>",
  parts=[
  ("Explain why Nermin Teyze never runs alone.", "Because she sometimes feels dizzy.", 3, (1, "\"Because she is old\" gibi metinde neden olarak verilmeyen bir bilgi yazan cevap 1 puan alır.")),
  ("Write what she means with the words \"the stairs are my gym\".", "She usually uses the stairs, not the lift, and this is exercise for her.", 3, (1, "Merdivenleri kullandığını yazıp bunun spor yerine geçtiğini söylemeyen cevap 1 puan alır.")),
  ("Her neighbour says, \"Old people never do sports.\" Write if you agree. Use two pieces of information from the text.", "I don't agree. Nermin Teyze is seventy-one, but she runs four times a week and uses the stairs.", 4, (2, "Görüşünü yazıp metinden yalnız bir bilgi kullanan cevap 2 puan alır."))]),
}
