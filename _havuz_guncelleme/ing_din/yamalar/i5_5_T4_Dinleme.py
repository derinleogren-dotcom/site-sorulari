# İngilizce 5 · Tema 4 · Dinleme (metinler sesli metnin dökümüdür)
KN = {"KG1": "Karşılaştırma", "KG2": "Değişen ve değişmeyen", "KG3": "Çıkarım", "KG4": "Hatayı bulma", "KG5": "Koşul değişince", "KG6": "Sonuçtan başa", "KG7": "Temsil değiştirme",
      "KG8": "Ölçütlere göre karar", "KG9": "Gerekli bilgi", "KG10": "Çürüten örnek", "KG13": "Sınır koşulu", "KG14": "Kuralı uygulama", "KG15": "İki kaynağı birleştirme", "KG17": "Neden-sonuç", "KG18": "Kanıt seçme"}
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, beceri=alan, tip=KN[kurgu], neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran, baglam=True, kok_tipi="olumlu",
             belge=None, tablo=None, secenek_sutun=None, uzun_sikli=max(len(x) for x in s["secenekler"]) > 60)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    d.update(k); return d
def onar(harf, a, b, c, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [1, 2, 6, 9, 13, 18, 20]
BO = []
T = {
3: yen("KG3", "dans kursundaki büyükanne", "saatli rutin şeridi; metin ile şerit aynı bilgiyi veriyordu",
  "Duru talks about her grandparents on the school radio:\n\n<i>\"My grandma is seventy years old. She goes to a dance class on Tuesdays and Thursdays. My grandpa takes her there by car, but he never dances. He drinks tea and waits for her.\"</i>\n\nI. Grandma goes to the class two days a week.\nII. Grandpa dances with Grandma.\nIII. Grandpa drives a car.\n\n**Which statements are correct according to Duru?**",
  sec("B", "I and III", [
    ("I only", "'Takes her there by car' sözünden dedenin araba kullandığını çıkarmaz."),
    ("II and III", "'But he never dances' sözünü kaçırır."),
    ("I, II and III", "Birlikte gittikleri için birlikte dans ettiklerini sanır.")]),
  "İfadeler konuşmadaki cümlelerin anlamıyla karşılaştırılır; sözcükler aynı olmayabilir.", "Tuesdays and Thursdays = iki gün. 'Never dances' → II yanlış. 'Takes her by car' → arabayı dede kullanır.", "I ve III doğrudur."),
4: yen("KG4", "buzdolabındaki iş listesi", "19 ile aynı salon sahnesi; gazete havada duruyordu",
  "Dad sends a voice message to the family:\n\n<i>\"Hi, everyone! Elif, please set the table. Can, take out the rubbish. Mum washes the dishes tonight, and I cook dinner.\"</i>\n\nElif listens and writes the jobs on a list, but she makes one mistake.\n\n**Whose job is wrong on the list?**",
  sec("B", "Can's job", [
    ("Elif's job", "'Set the table' öbeğini tanımaz; listede doğru yazılmıştır."),
    ("Mum's job", "Bulaşık iki kişide yazdığı için annenin satırını yanlış sanır."),
    ("Dad's job", "'I cook dinner' cümlesinde 'I'ın baba olduğunu düşünmez.")]),
  "Sesli mesajdaki kişi ile iş, listedeki satırlarla eşlenir.", "Can: 'take out the rubbish'. Listede Can'ın karşısında 'wash the dishes' yazıyor.", "Yanlış yazılan iş Can'ınkidir.",
  lambda y: K8.tablo(y, "JOBS FOR TONIGHT", ["Who?", "Job"], [["Elif", "set the table"], ["Can", "wash the dishes"], ["Mum", "wash the dishes"], ["Dad", "cook dinner"]], ilk_gen=0.3, renk="yesil", H=760), "tablo", "Elif'in listesi yalnız görseldedir."),
5: yen("KG5", "tren sürücüsü anne", "sahne süs, sulama kabı havada; doğru şık çok uzundu",
  "Mrs. Er is a train driver. Her usual day is on the card. This morning she calls her son:\n\n<i>\"Hi, Mert! This week my train leaves one hour later. So I come home one hour later too.\"</i>\n\n**What time does Mrs. Er come home this week?**",
  sec("D", "at four o'clock", [
    ("at two o'clock", "Bir saat ekleyeceğine çıkarır; 'later' sözcüğünü 'earlier' sanır."),
    ("at three o'clock", "Karttaki her günkü saati yazar, bu haftaki değişikliği atlar."),
    ("at eight o'clock", "Bir saati eve dönüşe değil işe başlama saatine ekler.")]),
  "Bu haftaki değişiklik, karttaki her günkü eve dönüş saatine uygulanır.", "Kart: eve dönüş 3.00. Bir saat sonra = 4.00.", "Mrs. Er bu hafta saat dörtte eve gelir.",
  lambda y: K8.tablo(y, "MRS. ER'S USUAL DAY", ["", ""], [["Gets up", "at 5.30"], ["Starts work", "at 7.00"], ["Comes home", "at 3.00"]], ilk_gen=0.4, renk="turuncu", H=600), "tablo", "Her günkü saatler yalnız karttadır.", zorluk="orta"),
7: onar("C", "Annenin satırında gitar vardır ama bisiklet yoktur; ikinci hobiyi denetlemez.", "Babayı doğru bulur; büyükannenin satranç oynamadığını görmez.", "Satırları aşağıdan yukarı okur, kişileri karıştırır."),
8: onar("A", "Babanın daha kalkmadan kahvaltı ettiğini düşünür.", "8.00'deki işe gidişi 7.30'daki kahvaltıdan önce koyar.", "Sırayı en geç saatten başlayarak tersine kurar."),
10: onar("C", "%35'lik uyku dilimini günün yarısı sanır.", "Elif'in yorumu için gereken toplamayı (30 + 15 = 45) yapmaz.", "Aile zamanı (%30) ile işi (%20) ters karşılaştırır."),
11: yen("KG8", "dedeye uygun kurs", "ikon tanıma; 16 ile aynı kartlar",
  "Ali calls the family club for his grandfather:\n\n<i>\"Hello! My grandpa wants a new hobby. He likes quiet activities. He can't stand for a long time. And he is free only in the mornings.\"</i>\n\nThe club has got four courses.\n\n**Which course is the best for Ali's grandfather?**",
  sec("B", "Chess", [
    ("Dancing", "Sabah saatine bakar; dans sessiz değildir ve ayakta yapılır."),
    ("Painting", "Sessiz ve oturarak yapılır ama akşam saatindedir."),
    ("Gardening", "Sessiz ve sabahtır ama kart uzun süre ayakta kalındığını yazar.")]),
  "Kurs üç koşula birden uymalıdır: sessiz, oturarak ve sabah.", "Chess: 10.00, quiet, you sit. Painting 18.00; Gardening you stand; Dancing loud music.", "En uygun kurs satrançtır.",
  lambda y: K8.tablo(y, "FAMILY CLUB · Courses", ["Course", "Time", "Information"], [["Dancing", "9.00", "loud music, you stand"], ["Chess", "10.00", "quiet room, you sit"], ["Painting", "18.00", "quiet room, you sit"], ["Gardening", "9.00", "quiet garden, you stand"]], ilk_gen=0.24, renk="mavi", H=800), "tablo", "Kursların saati ve özellikleri yalnız listededir.", zorluk="orta"),
12: onar("D", "Annenin mesleğini (doktor) babaya verir.", "'On Sundays' sözünü 'Saturdays' diye duyar.", "Defne'nin 'my little brother' sözünü kaçırır."),
14: yen("KG17", "güneş gözlüklü teyze", "şıkların üçü konuyla ilgisizdi; doğru şık bariz",
  "Listen to Selin and her friend Ege:\n\n<i>Ege: \"Selin, is this your aunt in the photo? She's wearing sunglasses in the kitchen!\"\nSelin: \"Yes. On Sundays, she cooks for twenty people. She cuts a lot of onions, and onions make her cry.\"</i>\n\n**Why does Selin's aunt wear sunglasses in the kitchen?**",
  sec("D", "because she doesn't want to cry", [
    ("because the kitchen is very sunny", "Güneş gözlüğünün her zamanki kullanımını düşünür, konuşmayı izlemez."),
    ("because she is sad on Sundays", "'Cry' sözcüğünü üzüntüyle açıklar; nedeni soğandır."),
    ("because she can't see very well", "Güneş gözlüğü ile numaralı gözlüğü karıştırır.")]),
  "Neden cümlesi, konuşmadaki olaylar birleştirilerek bulunur.", "Çok soğan kesiyor → soğan ağlatıyor → gözünü gözlükle koruyor.", "Teyze ağlamamak için güneş gözlüğü takıyor."),
15: yen("KG18", "müziği çok seven kardeş", "birimler arası aynı tek boşluklu mesaj ekranı",
  "Deniz tells his class about his sister:\n\n<i>\"My sister Ada loves music. She gets up at seven every day. She has got a small room next to my room. She plays the violin for two hours every evening. At weekends, she visits our cousins.\"</i>\n\n**Which sentence shows that Ada loves music?**",
  sec("D", "She plays the violin for two hours every evening.", [
    ("She gets up at seven every day.", "Her gün yapılan işi yeterli sayar; müzikle ilgisi yoktur."),
    ("She has got a small room next to my room.", "Odada müzik çaldığını varsayar; cümle bunu söylemez."),
    ("At weekends, she visits our cousins.", "Boş zaman etkinliğidir ama müzik geçmez.")]),
  "Kanıt, düşünceyi doğrudan destekleyen davranıştır.", "Müzik sevgisini gösteren davranış: her akşam iki saat keman.", "Kanıt cümlesi keman çaldığını söyleyen cümledir."),
16: yen("KG9", "arıcı aileyle röportaj", "resimde olmayan sözcüğü bulma; tek bakışta bulunuyordu",
  "Before a radio interview, the presenter fills in a form about the Arı family. One line is empty. She calls the family and asks one question.\n\n**What does the presenter ask?**",
  sec("C", "What time do you start work?", [
    ("What do you do?", "İşlerini sorar; formda 'beekeepers' yazılıdır."),
    ("Where do you work?", "Yeri sorar; formda köyün adı yazılıdır."),
    ("How many people work with you?", "Kişi sayısını sorar; formda dört kişi yazılıdır.")]),
  "Soru, formda boş kalan satırdaki bilgiyi istemelidir.", "Dolu: iş, yer, kişi sayısı. Boş: işe başlama saati.", "Sunucu işe başlama saatini sorar.",
  lambda y: K8.tablo(y, "RADIO INTERVIEW · The Arı Family", ["", ""], [["Job", "beekeepers (honey)"], ["Place", "Yeşilköy village"], ["People at work", "four"], ["Start work", "________"]], ilk_gen=0.4, renk="sari", H=740), "form", "Hangi bilginin eksik olduğu yalnız formdadır."),
17: onar("B", "'Village' sözcüğünü şehir sanır, öteki iki doğruyu atlar.", "Köyde yaşadıkları hâlde I. ifadeyi doğru sayar.", "Büyükannenin her sabah ekmek yaptığını söyleyen cümleyi kaçırır.", gorsel=None,
  istem="A village yard early in the morning with stone houses and hills behind. On the left, an old man with a flat cap and a brown vest scatters grain from a bowl to five chickens on the ground. On the right, an old woman with grey hair takes a round loaf of bread out of a stone oven with a long wooden shovel. Both are busy and do not look at the viewer. No television, no city buildings, no other people."),
19: onar("C", "Çiçek sulayan annenin kahvaltı hazırladığını sanır.", "Halı, kitaplık ve koltuğu görmez; yeri park sanır.", "Ali ve Ece'yi doğru bulur, Can'ın yorumunu konuşmayla denetlemez."),
}
O = {
1: dict(karar="onar", kurgu="KG7", parts=[
  ("Write the hobby of Can's father and the place where his grandmother reads.", "He rides his bike. She reads in the living room.", 4, (2, "Hobi ya da yer bilgisinden yalnız biri doğruysa 2 puan.")),
  ("Write one sentence for picture III and one sentence for picture IV.", "Grandpa plays chess. Mum bakes cakes.", 4, (2, "Yalnız bir resim için doğru cümle varsa 2 puan.")),
  ("It's raining today. Who can't do his or her hobby? Explain why.", "Dad, because he rides his bike in the park.", 3, (1, "\"Dad\" yazıp hobisinin dışarıda yapıldığını belirtmeyen cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG15", parts=[
  ("Write the job of Elif's mother.", "She is a nurse.", 2, None),
  ("Write how many hours she is away from home between the start of work and home time.", "Nine hours (from eight to five).", 3, (1, "Sekiz ve beş saatlerini yazıp süreyi bulmayan cevap 1 puan alır.")),
  ("Can Elif play the piano with her mother at four o'clock? Explain with a time.", "No, because her mother comes home at five o'clock.", 4, (2, "\"No\" yazıp eve dönüş saatini söylemeyen cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG9", parts=[
  ("Write what the family does on Saturday afternoon.", "They go shopping.", 2, None),
  ("Write two words that you can hear in the talk about Sunday morning.", "Grandpa, visit (house, breakfast da kabul edilir.)", 2, (1, "Pazar sabahına uygun yalnız bir sözcük varsa 1 puan.")),
  ("Your friend says, \"I think I will hear the word 'football' two times: on Saturday and on Sunday.\" Is this a good guess? Explain with the plan.", "No, because football is only on Saturday morning.", 4, (2, "\"No\" yazıp futbolun gününü belirtmeyen cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG18", parts=[
  ("Write two things Emre's grandfather does every day.", "He walks in the park. He plays chess with Emre.", 4, (2, "İki etkinlikten yalnız biri yazılmışsa 2 puan.")),
  ("Explain why Emre loves spending time with his grandfather. Write one sentence.", "Because he tells funny stories.", 2, (1, "Yalnız \"He is funny\" yazıp hikâyelerden söz etmeyen cevap 1 puan alır.")),
  ("Write about a family member you love (2–3 sentences). Write what he or she does and why you love this person.", "My grandmother makes cakes on Sundays. I love her because she is kind.", 6, (3, "Etkinliği yazıp sevme nedenini yazmayan ya da yalnız nedeni yazan cevap 3 puan alır."))]),
5: dict(karar="onar", kurgu="KG1", parts=[
  ("Write the most popular activity and the number of families.", "Watching TV, ten families.", 2, (1, "Etkinlik ya da sayıdan yalnız biri doğruysa 1 puan.")),
  ("Write one sentence to compare 'reading' and 'cycling'.", "More families like reading than cycling.", 3, (1, "Sayıları (8 ve 4) yazıp karşılaştırma cümlesi kurmayan cevap 1 puan alır.")),
  ("The class wants to plan one activity outside for all the families. Choose an activity from the chart and give a reason.", "Gardening, because six families like it. / Cycling, because it is outside and fun.", 4, (2, "Dışarıda yapılan etkinliği seçip nedenini yazmayan cevap 2; televizyonu seçip neden yazan cevap 1 puan alır."))]),
}
