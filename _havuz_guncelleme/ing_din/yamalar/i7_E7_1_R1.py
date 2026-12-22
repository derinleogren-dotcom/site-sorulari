# İngilizce 7 · E7.1.R1
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, zorluk=None, tip=None, istem=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran,
             gorsel_kaynak=None, cizim_tarif=None, tip=tip or ("Görselli · " if g else "Bağlam · ") + alan, kok_tipi="olumlu", **k)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    if zorluk: d["zorluk"] = zorluk
    if istem: d["istem"] = istem
    return d
def onar(a, b, c, harf, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [1, 3, 6, 17, 18]
BO = []
T = {
2: yen("KG17", "polisiye kitap tanıtımı", "1. soruyla aynı metin; 'because' cümlesini kopyalatıyor",
  "The back cover of a detective book introduces the main character:\n\n<i>Detective Nil is the shortest person at the police station, and she looks like an ordinary student. Thieves don't notice her in the street, so she can walk right behind them. She is also more patient than the other detectives. She sometimes waits in front of a house all night.</i>\n\nA reader makes a diagram to explain Nil's success.\n\n**Which sentence completes the last box of the diagram?**",
  sec("D", "She can follow them easily.", [
    ("She waits in front of a house.", "Metindeki başka bir özelliğin (sabır) sonucunu bu zincire bağlar."),
    ("She becomes a police officer.", "Nil zaten dedektiftir; sonucu değil mesleğini yazar."),
    ("She studies more than others.", "'Looks like a student' benzetmesini gerçek sanıp çalışkanlık sonucu çıkarır.")]),
  "'so' sözcüğü bir sonucu gösterir; zincirin son halkası, fark edilmemenin Nil'e sağladığı kolaylıktır.", "She looks ordinary → thieves don't notice her → 'so she can walk right behind them'.", "Son kutuya hırsızları kolayca takip edebildiği yazılır.",
  lambda y: K8.akis(y, ["Nil is short and looks ordinary.", "Thieves don't notice her.", "?"], baslik="Why is Nil a successful detective?"), "şema", "Zincirin ilk iki halkası ve boş halkanın yeri yalnız şemadadır."),
4: yen("KG8", "hayvan barınağı gönüllüsü", "14 ile aynı profil kartı karşılaştırması",
  "The animal shelter puts a notice on its door. Four people write short messages to become volunteers.\n\n**Whose message matches all the points in the notice?**",
  sec("A", "Ada: \"I'm calm, I lift weights and I'm free on Sundays.\"", [
    ("Bora: \"I'm calm, I love dogs and I'm free on Sundays.\"", "Köpek sevgisini yeterli sayar; ağır çuval taşıyacak kadar güçlü olduğunu yazmamıştır."),
    ("Cansu: \"I'm strong, I love cats and I'm free on Sundays.\"", "Gücü ve günü denetler, sakin olma koşulunun eksik olduğunu görmez."),
    ("Deha: \"I'm calm, I'm strong and I'm free on Mondays.\"", "İki kişilik özelliğini bulur, gönüllülük gününün pazar olduğunu atlar.")]),
  "Duyurudaki her madde ayrı bir ölçüttür; mesajlardaki ifadeler bu ölçütlere çevrilir.", "Sakin (calm), güçlü (lift weights = strong) ve pazar günü boş olan tek kişi Ada'dır.", "Üç koşulun hepsi Ada'nın mesajında vardır.",
  lambda y: F.afis(y, "HAPPY PAWS · VOLUNTEERS WANTED", ["You must be calm, because some animals are afraid of people.", "You must be strong, because the food bags are heavy.", "You must be free on Sundays."], ana_ikon="kopek", alt="Send us a short message about yourself!"), "afiş", "Gönüllüden beklenen özellikler ve gerekçeleri yalnız duyurudadır."),
5: onar("1 ile 3'ün resimlerini değiştirir; II'deki çocuk kızgın, I'deki hediye veriyor.", "2 ile 4'ün resimlerini değiştirir; öğretmene kitap taşıyan kız III'tedir.", "Kişilerin 'he/she' zamirine bakmadan eşler; kitap taşıyan ve okuyan kişi kızdır.", "D",
  sonuc="Doğru eşleşme 1–I, 2–III, 3–II, 4–IV biçimindedir. Cevap D.",
  istem="Four equal panels in a 2 by 2 grid with thin borders. Top left: in a school yard a boy with curly hair and glasses gives a wrapped present to a smiling girl. Top right: in a classroom a boy with straight black hair stands with crossed arms and an angry face, two classmates look at him surprised. Bottom left: a girl with long red hair carries a tall pile of books and walks next to a female teacher in a corridor. Bottom right: a girl with a dark ponytail sits in a library with several open books about stars, animals and machines and looks curious. Leave a small empty circle in the upper left corner of each panel for a number."),
7: onar("Ortak bölgedeki futbolu bulur, 'reading' sözcüğünün Ali'nin bölgesinde olduğunu gözden kaçırır.", "'Playing chess' ifadesini Emre'nin bölgesinde sanır; o yalnız Ali'nindir.", "Ali'nin hobisi olan satrancı iki çocuğa da ait sayar.", "B"),
8: yen("KG15", "büyükannenin ördüğü kazaklar", "Yes/No tablosundan kişi bulma işi öteki birimlerde de var",
  "Grandma knitted four jumpers of different sizes for her four grandchildren. Her daughter sends her a message to help:\n\n<i>Mum, taller children need longer jumpers. Efe is taller than Ada, but Ada's arms are longer than Efe's. Can is taller than Mina, but he is shorter than Ada.</i>\n\n**According to the message and the table, which jumper is for Ada?**",
  sec("B", "the green jumper", [
    ("the blue jumper", "En uzun kazağı Ada'ya verir; Efe'nin Ada'dan uzun olduğunu atlar."),
    ("the red jumper", "Can ile Ada'nın sırasını karıştırır; Can Ada'dan kısadır."),
    ("the yellow jumper", "'He is shorter than Ada' cümlesini ters çevirip Ada'yı en kısa çocuk sanır.")]),
  "Karşılaştırma cümlelerinden boy sırası çıkarılır, sonra tablodaki uzunluklarla eşlenir.", "Efe > Ada > Can > Mina. Kazak boyları: 62 > 58 > 54 > 47. Yeşil kazağın kolu (55 cm) da mavininkinden (52 cm) uzundur.", "İkinci uzun çocuk Ada'dır; yeşil kazak onundur.",
  lambda y: F.tablo(y, "Grandma's jumpers", ["Jumper", "Length", "Arm length"], [["yellow", "47 cm", "43 cm"], ["blue", "62 cm", "52 cm"], ["red", "54 cm", "50 cm"], ["green", "58 cm", "55 cm"]]), "tablo", "Kazakların ölçüsü yalnız tablodadır; boy sırası metinden kurulur.", "zor"),
9: onar("Günlükte 'short black hair' geçer; bu bilgi doğrudur, olumsuz kökü unutur.", "'She tells great jokes' cümlesi günlükte vardır; doğru bilgiyi seçer.", "'She is a bit messy' cümlesini son satırda okur, doğru olduğu hâlde işaretler.", "C"),
10: yen("KG14", "gençlik dergisi kişilik testi", "tek bakışta bulunan 'ödev yapan / oynayan çocuk' sahnesi",
  "Selin does the personality quiz in a teen magazine. She writes about herself:\n\n<i>I dance and make jokes at parties. When a friend is sad, I sit next to her and listen. In group work, I write everybody's ideas in my notebook.</i>\n\n**According to the quiz, which sentence describes Selin best?**",
  sec("C", "She is quiet and patient.", [
    ("She is outgoing and organised.", "Seçenekleri saymadan ilk sütunun sonucunu okur; Selin'in hiç A cevabı yoktur."),
    ("She is cheerful and funny.", "Yalnız partideki davranışa bakar; tek C cevabını sonuç sayar."),
    ("She is honest and hard-working.", "Not tutmayı çalışkanlık sayar; bu sonuç testte bulunmaz.")]),
  "Her cümle testteki bir seçenekle eşlenir, en çok çıkan harfin sonucu okunur.", "Parti: C (dans, şaka). Üzgün arkadaş: B (yanında oturup dinleme). Grup çalışması: B (fikirleri yazma). Çoğunluk B.", "'Mostly B' sonucu quiet and patient'tır.",
  lambda y: F.tablo(y, "QUIZ · What kind of friend are you?", ["", "A", "B", "C"], [["At a party", "I talk to everyone.", "I watch the others.", "I dance and joke."], ["A sad friend", "I make a plan for her.", "I sit and listen.", "I tell a funny story."], ["Group work", "I give everyone a job.", "I write the ideas.", "I make them laugh."], ["Mostly ...", "outgoing, organised", "quiet, patient", "cheerful, funny"]], ilk_gen=260, boy=30), "tablo", "Seçenekler ve sonuçları yalnız dergideki testtedir.", "zor"),
11: onar("Eylül ile aralık sütunlarının yerini değiştirir, değişimi tersine okur.", "Aralık sütunundaki 'always' sözcüğünü bütün dönem için geçerli sayar.", "Yalnız eylül sütununu okur; aralıkta 'never shouts' yazar.", "B"),
12: onar("Her çubuğu en yüksek sanır; sporty 20 ile en yüksek değildir.", "Müziksever ile cömert çubuklarını ters okur; 20, 30'dan küçüktür.", "En yüksek iki çubuktan birini en düşük sanır; 'fewest' sözcüğünü bilmez.", "B",
  secenekler=["More students choose sporty than any other word.", "Generous and hard-working have the same number of students.", "Music lover is more popular than generous.", "Hard-working has the fewest students of all."]),
13: yen("KG18", "itfaiyeci haberi", "resimde adı bilinen karakteri bulma; metni okumak gerekmiyor",
  "The town newspaper writes about a firefighter. The title of the article is \"Strong but Gentle\".\n\n**Which sentence of the article supports the word \"gentle\" in the title?**",
  sec("A", "He speaks softly to frightened children and animals.", [
    ("He is taller and heavier than the other firefighters.", "Görünüş bilgisini seçer; 'gentle' davranışla ilgili bir kişilik sıfatıdır."),
    ("He carries two heavy hoses up the stairs without help.", "'Strong' sözcüğünün kanıtını bulur, sorulan sözcük 'gentle'dır."),
    ("He is always the first person in the fire engine.", "Hızlı ve çalışkan olmayı nazik olmakla karıştırır.")]),
  "'Gentle' başkalarına yumuşak ve nazik davranan kişi için kullanılır; kanıt bir davranış cümlesidir.", "'speaks softly to frightened children' yumuşak davranışı gösterir; hortum taşımak gücün kanıtıdır.", "Başlıktaki 'gentle' sözcüğünü A cümlesi destekler.",
  lambda y: F.belge(y, "Strong but Gentle", "Murat Kara is thirty-five and he works at our fire station. He is taller and heavier than the other firefighters. He carries two heavy hoses up the stairs without help. He speaks softly to frightened children and animals. He is always the first person in the fire engine.", ust="Town News · page 3", boy=40), "gazete", "Haber metni yalnız gazete sayfasındadır."),
14: onar("Boyları ters okur; Defne 156, Emre 149 cm'dir ve boy sporla açıklanamaz.", "Satrancın Emre'nin kartında yazdığını görmez.", "Kek yapmanın Defne'nin hobisi olduğunu gözden kaçırır.", "B",
  secenekler=["Emre is taller than Defne because he is sporty.", "Defne is more artistic than Emre because she paints.", "Defne likes chess more than Emre because she is calm.", "Emre is more creative than Defne because he bakes cakes."]),
15: onar("'Stronger than Arda' ifadesinde kimin güçlü olduğunu ters okur.", "Sakin olan Mert'tir; iki kardeşin özelliklerini karıştırır.", "'He never shouts' cümlesindeki 'he' zamirini Arda sanır.", "A",
  veri="Mert on beş, Arda on yaşındadır; metin yaşları verir ama 'younger' sözcüğünü kullanmaz."),
16: yen("KG13", "lunapark giriş kuralı", "15 ile aynı metin",
  "Four friends want to ride the \"Dragon\" at the amusement park. Naz writes about them in her blog:\n\n<i>Arda is 138 cm tall. I'm three centimetres taller than Arda, but I'm afraid of fast rides. Efe is two centimetres taller than Arda, and he isn't afraid of anything. Cem is braver than all of us, but he is one centimetre shorter than Arda.</i>\n\n**According to the blog and the sign, who can ride the Dragon?**",
  sec("D", "Efe", [
    ("Arda", "Metinde açıkça yazan tek boya bakar; 138 cm sınırın altındadır."),
    ("Naz", "Boyu 141 cm'dir ama hızlı araçlardan korkar; ikinci kuralı atlar."),
    ("Cem", "En cesur kişiyi seçer; boyu 137 cm olduğu için binemez.")]),
  "Boylar karşılaştırma cümlelerinden hesaplanır, sonra tabeladaki iki kural birlikte uygulanır.", "Arda 138; Naz 138 + 3 = 141 ama korkuyor; Efe 138 + 2 = 140 ve korkmuyor; Cem 138 − 1 = 137.", "En az 140 cm olan ve korkmayan tek kişi Efe'dir.",
  lambda y: F.afis(y, "THE DRAGON", ["You must be 140 cm or taller.", "Do not ride if you are afraid of fast rides."], renk="#1D5C8A", boy=44), "afiş", "Boy sınırı ve korku kuralı yalnız tabeladadır.", "zor"),
19: yen("KG2", "eski okul fotoğrafı", "sözcüğü metinde aynen bulma; kök 9 ile aynı",
  "Mr Cevat looks at an old school photo and writes about his friend Hakan:\n\n<i>In the photo, Hakan is the thinnest boy in the class. He has got long dark hair and he stands behind the others because he is shy. Today he has got short grey hair and a beard, and he is heavier than me. But at our meetings he still sits in the corner and he hardly speaks to new people.</i>\n\n**Which of these is the same about Hakan in the photo and today?**",
  sec("C", "his personality", [
    ("his hair", "Saçın iki dönemde de anlatıldığını görür, uzun koyu saçın kısa ve gri olduğunu atlar."),
    ("his weight", "'Heavier than me' ifadesini fotoğraftaki 'thinnest' ile karşılaştırmaz."),
    ("his beard", "Bugünkü sakalın fotoğrafta da bulunduğunu varsayar.")]),
  "İki dönemin özellikleri yan yana konur: değişenler elenir, değişmeyen kalır.", "Saç: uzun koyu → kısa gri. Kilo: en zayıf → daha ağır. Sakal: bugün var. Kişilik: 'shy' = köşede oturur, yeni insanlarla pek konuşmaz.", "Değişmeyen tek özellik Hakan'ın çekingen kişiliğidir."),
20: onar("İki ayrımı ters kurar; görünüş aynı, kişilik farklıdır.", "Birinin hobisini ikisine de yükler; 'both' yalnız saç ve göz için kullanılmıştır.", "Sessiz olan Sena ile konuşkan olan Selin'i karıştırır.", "C",
  sonuc="Özet, 'aynı görünüş, farklı kişilik' bilgisini birlikte veren cümledir. Cevap C."),
}
O = {
1: dict(karar="yenile", kurgu="KG8", baglam_alani="satranç takımına kaptan seçimi", neden="T1 ile aynı metin ve aynı dergi görseli",
  kok="The school chess team needs a captain. The coach writes about two players on the team's page.\n\n<i>Ozan is the best player in the team. He is braver than Lale, but he gets angry quickly when somebody makes a mistake. Lale is younger than Ozan. She is more patient than him, and the new players always ask her questions because she explains everything calmly.</i>",
  parts=[
  ("Write the name of the older player.", "Ozan.", 2, None),
  ("Explain why the new players ask Lale questions.", "Because she explains everything calmly. / Because she is patient.", 3, (1, "\"Because she is good\" gibi metinde bulunmayan genel bir neden yazan cevap 1 puan alır.")),
  ("Choose a captain for the team. Compare the two players in your answer and give a reason from the text.", "Lale, because she is more patient than Ozan and she helps the new players. / Ozan, because he is braver than Lale and he is the best player.", 5, (3, "Kaptanı seçip metinden gerekçe yazan ama iki oyuncuyu karşılaştırmayan cevap 3 puan alır."))],
  gorsel=None, uyaran="metin"),
2: dict(karar="onar", kurgu="KG15", parts=[
  ("Write the name of the student who doesn't read every day.", "Yusuf.", 2, None),
  ("Compare Kerem and Yusuf in one sentence. Use \"but\" and the information in the chart.", "Kerem helps at home, but Yusuf doesn't. / Kerem reads every day, but Yusuf doesn't.", 4, (2, "İki öğrenciyi doğru anlatıp cümleleri 'but' ile bağlamayan cevap 2 puan alır.")),
  ("Decide who is more generous, Ayşe or Yusuf. Explain your answer with the chart.", "Ayşe is more generous because she shares her things.", 4, (2, "Ayşe'yi yazıp 'shares things' sütununu gerekçe göstermeyen cevap 2 puan alır."))]),
3: dict(karar="yenile", kurgu="KG4", baglam_alani="kayıp aranıyor ilanı düzeltme", neden="T15 ve T16 ile aynı blog metni", uyaran="belge",
  kok="Mrs Işık's grandfather, Rıfat, doesn't remember the way home. She describes him to the police, and an officer writes a notice.\n\n<i>\"My grandfather is eighty. He is a short, thin man. He has got white hair, but he always wears a brown cap. He is a friendly man, so he talks to everyone in the street.\"</i>",
  parts=[
  ("Find the two mistakes in the notice and correct them.", "He is short, not tall. He wears a brown cap, not a black cap.", 4, (2, "İki yanlıştan yalnız birini bulup düzelten cevap 2 puan alır.")),
  ("Explain how Rıfat's personality can help the police. Use a sentence from Mrs Işık's words.", "He is friendly and he talks to everyone in the street, so many people can remember him.", 6, (3, "\"He is friendly\" yazıp bunun polise nasıl yardım ettiğini açıklamayan cevap 3 puan alır."))],
  gorsel_islev="Memurun yaptığı iki yanlış yalnız ilandadır.",
  g=lambda y: F.belge(y, "HAVE YOU SEEN RIFAT?", "Age: 80\nHeight: tall\nBody: thin\nHair: white\nClothes: a black cap\nPersonality: friendly", ust="Police notice", renk="#C0392B", boy=42)),
4: dict(karar="onar", kurgu="KG18", parts=[
  ("Write the number of the picture for the sentence \"She is helpful.\"", "III", 2, None),
  ("Write an adjective for the boy in picture II. Copy the words that show it.", "grumpy (angry) – \"shouts at everyone\"", 3, (2, "Uygun sıfatı yazıp nottaki kanıtı göstermeyen cevap 2 puan alır.")),
  ("Compare the boy in picture II and the girl in picture I. Use \"more ... than\" and \"because\".", "Zeynep is more generous than Emre because she brings a present for every friend.", 5, (3, "Karşılaştırmayı doğru kurup 'because' ile gerekçe yazmayan cevap 3 puan alır."))]),
5: dict(karar="yenile", kurgu="KG10", baglam_alani="komşu robot öyküsü", neden="T20 ile aynı ikizler metni", uyaran="metin",
  kok="Read the beginning of a story. Then answer the questions.\n\n<i>Two robots work in the same hospital. Robo-1 is bigger and faster than Robo-2, so it carries beds and heavy boxes. Robo-2 is small and it moves slowly, but the children love it more because it tells jokes and never gets bored with their questions.</i>",
  parts=[
  ("Explain why Robo-1 carries the beds.", "Because it is bigger and faster than Robo-2.", 3, (2, "\"Because it is big\" yazıp iki robotu karşılaştırmayan cevap 2 puan alır.")),
  ("Write two adjectives for Robo-2's personality.", "funny, patient (friendly, kind)", 3, (2, "Yalnız bir uygun kişilik sıfatı yazan cevap 2 puan alır.")),
  ("A visitor says, \"The fastest robot is always the best robot.\" Write if you agree. Use an example from the story.", "I don't agree. Robo-2 is slower, but the children love it more because it is funny and patient.", 4, (2, "Görüşünü yazıp öyküden örnek vermeyen cevap 2 puan alır."))]),
}
