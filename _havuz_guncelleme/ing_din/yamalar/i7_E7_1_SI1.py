# İngilizce 7 · E7.1.SI1
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, zorluk=None, tip=None, istem=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran,
             gorsel_kaynak=None, cizim_tarif=None, tip=tip or ("Görselli · " if g else "Bağlam · ") + alan, kok_tipi="olumlu", **k)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    if zorluk: d["zorluk"] = zorluk
    if istem: d["istem"] = istem
    return d
def onar(a, b, c, harf, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [4, 19, 20]
BO = []
T = {
1: dict(karar="onar", secenekler=["He's very well, thank you.", "He likes swimming and chess.", "He's tall and he has got a beard.", "He's my mother's brother."], istem="Two 13-year-olds, a boy with short brown hair in an orange T-shirt on the left and a girl with a dark ponytail in a blue jumper on the right, sit on a carpet in an attic with old boxes and suitcases. An open photo album lies between them. The boy points at one photo in the album and looks at the girl. The photos in the album are too small to recognise anybody. Leave empty space in the upper left and upper right corners for two speech bubbles. Do not draw speech bubbles."),
2: onar("'What does he like?' sorusunu 'nasıl biri?' sanır; bu soru sevdiği şeyleri sorar.", "Emre'nin yanıtında ülke ya da şehir adı arar, yanıt kişilik bildirir.", "'He's' ile başlayan yanıtı yaş yanıtı sanır; yanıtta sayı yoktur.", "D"),
3: onar("Kasketli ve bıyıklı dedeyi gösterir; aranan kişi ninedir.", "Sakalı olan Mr Kaya'yı gösterir; 'she' zamirine bakmaz.", "Kısa siyah saçlı Ms Arslan'ı nine sanır; nine gri saçlıdır.", "B",
  veri="Altı kişiden gri saçlı ve gözlüklü tek kadın 'Grandma' etiketli kişidir."),
5: onar("Can ile Ali'nin boyunu ters okur; resimde Can daha uzundur.", "'Is' ile başlayan soruya 'does' ile yanıt verir; yardımcı fiili karıştırır.", "Boy çizgilerine bakmaz, yan yana duran çocukları eşit boyda sanır.", "B"),
6: onar("Ders çalışan çocuğu anlatır; o I. resimdedir, sıra numarasını karıştırır.", "Arkadaşlarıyla konuşan kızı anlatır; o III. resimdedir.", "Kütüphanede tek başına oturan kızı anlatır; o IV. resimdedir.", "A"),
7: yen("KG17", "otogarda karşılama telefonu", "5 ve 17 ile aynı boy karşılaştırması",
  "Deniz calls his cousin for help, but the lines of their phone call are mixed up.\n\n1. She's about fifty, and she has got bright red hair.\n2. Can you meet my aunt at the bus station at six?\n3. Great! I'll find her easily with hair like that.\n4. Sure. What does she look like?\n\n**Which order makes a correct conversation?**",
  sec("A", "2 – 4 – 1 – 3", [
    ("2 – 1 – 4 – 3", "Teyzenin görünüşünü soru sorulmadan önce anlattırır."),
    ("4 – 1 – 2 – 3", "'She' ile başlatır; kimden söz edildiği henüz söylenmemiştir."),
    ("2 – 4 – 3 – 1", "'Hair like that' sözünü saç rengi söylenmeden önce kullanır.")]),
  "Her satır bir öncekine bağlanır: rica → görünüş sorusu → tarif → tarife verilen tepki.", "'my aunt' 2'de tanıtılır; 4'teki 'she' ona, 1 soruya, 3'teki 'hair like that' kızıl saça bağlıdır.", "Doğru sıra 2 – 4 – 1 – 3'tür."),
8: onar("'Zeynep!' yanıtını yeterli bulur; Can yalnız isim söyler, neden belirtmez.", "Emre'nin 'I don't know.' sözünü yanıt sayar; ne isim ne neden vardır.", "Soruyu soran öğretmeni yanıt verenlerden biri sanır.", "D"),
9: yen("KG8", "yeni gözlük", "3 ile aynı 'portreyi tarife eşle' işi",
  "Naz sends a message to Ece after school. Ece wants to write a kind answer, and her answer must be about Naz's appearance.\n\n**Which answer is the most suitable for Ece?**",
  sec("B", "Not at all! They look great with your curly hair.", [
    ("You're right. Your old glasses were much better.", "Görünüşten söz eder ama kibar değildir; ilk ölçütü atlar."),
    ("Don't worry! You're the cleverest girl in our class.", "Kibardır ama kişilikle ilgilidir; görünüş ölçütünü gözden kaçırır."),
    ("I'm sorry. I can help you with the homework.", "'Terrible' sözcüğünü dersle ilgili bir sorun sanır.")]),
  "Uygun yanıt iki ölçütü birlikte sağlar: Naz'ı mutlu eder ve dış görünüşünden söz eder.", "Naz yeni gözlüğüyle kötü göründüğünü düşünüyor; B gözlüğü ve kıvırcık saçını över.", "Hem kibar hem görünüşle ilgili tek yanıt B'dir.",
  lambda y: F.sohbet(y, "Naz", [("Naz", "sol", "Hi Ece! I've got new glasses. I think I look terrible!", "17:20"), ("Ece", "sag", "____", "17:22")], boy=44), "sohbet", "Naz'ın sorunu yalnız telefon ekranındadır."),
10: yen("KG7", "rol kartı oyunu", "O2 ile aynı 'Guess Who' tablosu",
  "In the drama lesson, Mert takes this role card. Then his friend comes to the \"shop\" and says, \"Hello. Have you got this jumper in blue?\"\n\n**Which answer matches Mert's role card?**",
  sec("D", "Good morning! What a lovely day! Of course. Is it for you?", [
    ("Yes, we have. It's over there on the second shelf.", "Doğru bir tezgâhtar yanıtıdır ama kısa ve sıradandır; karakteri yansıtmaz."),
    ("Can't you see? All the blue jumpers are in front of you!", "Kaba bir tezgâhtarı canlandırır; 'cheerful' sıfatına ters düşer."),
    ("Um... I'm not sure. Please ask the other shop assistant.", "Çekingen bir tezgâhtarı canlandırır; 'talkative' sıfatını bilmez.")]),
  "Karttaki kişilik sıfatları konuşma biçimine çevrilir.", "'cheerful' neşeli, 'talkative' konuşkan demektir; D hem neşeli selam verir hem sohbeti sürdürür.", "Karttaki karaktere uyan yanıt D'dir.",
  lambda y: F.belge(y, "ROLE CARD 5", "You are a shop assistant in a clothes shop.\nYour character: cheerful and very talkative.\nYour job: Answer the customer's question.", boy=44, renk="#7C3AED"), "kart", "Canlandırılacak karakter yalnız rol kartındadır."),
11: yen("KG1", "kime benziyorsun?", "2, 16 ve 20 ile aynı 'What is he like?' işi",
  "Can asks Lale, \"Who are you like in your family, Lale?\" Lale thinks about both her appearance and her personality, and she makes this table.\n\n**Which answer can Lale give to Can?**",
  sec("B", "I look like my dad, but I'm like my mum.", [
    ("I look like my mum, but I'm like my dad.", "'Look like' (görünüş) ile 'be like' (kişilik) kalıplarının anlamını değiştirir."),
    ("I look like my mum, and I'm like her, too.", "Kişilik satırına bakıp görünüşü de anneye benzetir."),
    ("I look like my dad, and I'm like him, too.", "Görünüş satırlarına bakıp kişiliği de babaya benzetir.")]),
  "'look like' dış görünüş benzerliğini, 'be like' kişilik benzerliğini anlatır.", "Lale'nin saçı ve gözleri babasınınki gibi; 'calm, patient' özellikleri annesininki gibidir.", "Görünüşte babasına, kişilikte annesine benzer.",
  lambda y: F.tablo(y, "Me, Mum and Dad", ["", "Lale", "Mum", "Dad"], [["Hair", "curly, dark", "straight, blond", "curly, dark"], ["Eyes", "brown", "green", "brown"], ["Personality", "calm, patient", "calm, patient", "funny, talkative"]], renk="#6AA84F"), "tablo", "Benzerlikler yalnız tablodan bulunur."),
12: onar("Yaşlı adama yardım eden birini kendini düşünen biri sanır.", "Resimlerdeki yürüyüşü boş gezmek sayar; Can bir işe yardım eder.", "Can'ın adama dokunmasını kabalık sanır; adam II. resimde gülümser.", "C",
  istem="Three equal panels in a row with thin borders, the same boy in every panel (13, curly black hair, glasses, purple hoodie). Panel 1: on a rainy street an elderly man with a walking stick and two heavy shopping bags stands at a zebra crossing; the boy runs to him. Panel 2: the boy carries both bags and walks across the street next to the man, who is smiling. Panel 3: in the school yard the boy, with wet hair, talks to two friends. Leave an empty white strip under each panel."),
13: yen("KG3", "lokanta mutfağı", "hobi Venn şeması dört birimde tekrar ediyor",
  "The owner of a restaurant is on holiday. She calls a waiter and asks about the new cook.\n\n<i>Owner: What's the new cook like?\nWaiter: He's very careful, but he's slower than Ahmet. They're cooking together now.\nOwner: Is he shy?\nWaiter: Not at all! He laughs and talks with everybody.\nOwner: Good. What does he look like?\nWaiter: You can't miss him. He's the only person in the kitchen with a moustache.</i>\n\nI. Ahmet is slower than the new cook.\nII. The new cook is outgoing.\nIII. Ahmet hasn't got a moustache.\n\n**According to the phone call, which statements are correct?**",
  sec("D", "II and III", [
    ("I only", "'He's slower than Ahmet' cümlesinde yavaş olanın Ahmet olduğunu sanır."),
    ("II only", "Mutfakta tek bıyıklı kişinin yeni aşçı olmasından Ahmet'le ilgili sonucu çıkaramaz."),
    ("I and II", "Dışa dönüklüğü bulur ama hız karşılaştırmasını ters okur.")]),
  "Yargılar konuşmadaki bilgiden çıkarım yapılarak sınanır.", "'slower than Ahmet' → yavaş olan yeni aşçı. 'laughs and talks with everybody' → outgoing. 'They're cooking together now' → Ahmet de mutfakta; 'the only person in the kitchen with a moustache' → Ahmet'in bıyığı yok.", "II ve III doğru, I yanlıştır.", zorluk="zor"),
14: onar("En kısa çubuğu en sevilen özellik sanır; creative 15 ile sondadır.", "25 ile 35'i ters karşılaştırır; hard-working daha çok seçilmiştir.", "Sporty 25, creative 15'tir; 'less popular' ifadesini 'more' gibi okur.", "C"),
15: onar("Sorudaki 'does' yapısını korur ama devamındaki 'curly' sözcüğüne bakmaz.", "Olumsuz yanıtı seçer, 'Does' sorusuna 'isn't' ile yanıt verilmeyeceğini unutur.", "Hem yardımcı fiili hem anlamı kaçırır; saç düz değildir.", "D"),
16: yen("KG9", "kütüphaneci tanıtım formu", "2, 11 ve 20 ile aynı soru kalıbı",
  "Kerem interviews a student about the new librarian for the school website. He writes the answers on a form, but one part is still empty.\n\n**Which question does Kerem still need to ask?**",
  sec("B", "What is she like?", [
    ("What does she look like?", "'Look like' görünüşü sorar; saç ve gözlük bilgisi formda yazılıdır."),
    ("What does she like doing?", "'Like' sözcüğü geçtiği için seçer; bu soru hobiyi sorar, hobi doludur."),
    ("How old is she?", "Yaş satırını görmez; formda 'in her thirties' yazar.")]),
  "Formdaki boş satırın istediği bilgi türü sorunun kalıbını belirler: kişilik → What is she like?", "Dolu satırlar: yaş, görünüş, hobi. Boş satır: Personality.", "Kerem kişiliği soran soruyu sormalıdır.",
  lambda y: F.tablo(y, "OUR NEW LIBRARIAN", ["Name", "Ms Nergis Ulu"], [["Age", "in her thirties"], ["Appearance", "long dark hair, glasses"], ["Personality", "?"], ["Hobbies", "cycling, painting"]], renk="#4A7FC1"), "belge", "Hangi bilginin eksik olduğu yalnız formdan görülür.", "kolay"),
17: yen("KG14", "kibar konuşma kuralları", "5 ve 7 ile aynı boy karşılaştırması",
  "In a school exchange group, students talk about their roommates. Their teacher shows them two rules for speaking politely about other people.\n\n**Which sentence about a roommate follows both rules?**",
  sec("A", "She is very funny, but she is a bit messy.", [
    ("She is a bit messy, but she is very funny.", "İkinci kurala uyar ama olumsuz özellikle başlar; sırayı atlar."),
    ("She is very funny, but she is really messy.", "İyi özellikle başlar ama olumsuzu 'really' ile güçlendirir."),
    ("She isn't very tidy, and she is a bit noisy.", "Yumuşatan sözcükleri kullanır ama hiç olumlu özellik söylemez.")]),
  "Her cümle iki kuralla ayrı ayrı denetlenir: sıra ve yumuşatma.", "A: 'very funny' ile başlar, olumsuzu 'a bit' ile söyler. B sırayı, C yumuşatmayı, D ilk kuralı bozar.", "İki kurala birden uyan cümle A'dır.",
  lambda y: F.afis(y, "SPEAK KINDLY!", [("Rule 1", "Start with something good about the person."), ("Rule 2", "Use \"a bit\" or \"not very\" for a negative word.")], renk="#6AA84F", boy=42), "afiş", "Kibarlık kuralları yalnız afiştedir.", "zor"),
18: onar("'Never talks' ifadesindeki 'never'ı kaçırıp Ece'yi konuşkan ve tembel sayar.", "Yüksek notlardan zekâyı bulur ama derste hiç konuşmadığını atlar.", "En iyi notları alan birini tembel sayar; 'funny' için de kanıt yoktur.", "C"),
}
O = {
1: dict(karar="yenile", kurgu="KG15", baglam_alani="şehir turu rehberi", neden="T1 ile aynı albüm sahnesi", uyaran="kart",
  kok="Your family is going to join a walking tour in Mardin tomorrow. You have this card about your guide. Your cousin hasn't seen the card and wants to know more.",
  parts=[
  ("Your cousin wants to find the guide in the crowd. Write your cousin's question about the guide's appearance.", "What does he look like? / What does the guide look like?", 3, (1, "Görünüşü soran ama 'does' ya da 'like' sözcüğü eksik olan soru 1 puan alır.")),
  ("Answer the question. Use two features on the card.", "He is tall and he has got a short grey beard. (He always wears an orange hat.)", 3, (2, "Karttaki yalnız bir görünüş özelliğini yazan cevap 2 puan alır.")),
  ("Your cousin asks, \"What is he like?\" Answer with two personality adjectives. Show the words on the card that support them.", "He is patient because he waits for slow walkers, and he is funny because he tells jokes.", 4, (2, "İki sıfatı yazıp karttaki yorumla desteklemeyen ya da yalnız bir sıfatı destekleyen cevap 2 puan alır."))],
  gorsel_islev="Rehberin görünüşü ve davranışları yalnız karttadır.",
  g=lambda y: F.belge(y, "YOUR GUIDE · Yakup Demir", "Tall, with a short grey beard\nAlways wears an orange hat\nLanguages: Turkish, Arabic, English\n\nVisitors say: \"He waits for slow walkers and never looks at his watch. His jokes are great!\"", ust="Mardin Old Town Walking Tour", boy=40)),
2: dict(karar="onar", kurgu="KG9", parts=[
  ("Write answer (1).", "No, she doesn't.", 2, None),
  ("Write question (2) about Uncle Mehmet.", "Has Uncle Mehmet got a moustache?", 4, (2, "Bıyığı soran ama \"Yes, he has\" yanıtına uymayan soru (ör. \"Does he have a moustache?\") 2 puan alır.")),
  ("Your friend thinks of a person and says, \"This person has got grey hair.\" Write one question that will help you find the person. Explain why it is a good question.", "Does this person wear glasses? Grandma Nur wears glasses, but Mr Aksoy doesn't. (Bıyık sorusu da kabul edilir.)", 4, (2, "İki kişiyi ayıran doğru soruyu yazıp nedenini açıklamayan cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG18", parts=[
  ("Write a question to ask about the boy's personality in picture II.", "What is he like? / What is Yusuf like?", 2, None),
  ("Answer the question for picture II. Give the reason in the note.", "He is lazy because he is still in bed at 1 p.m.", 4, (2, "\"He is lazy\" yazıp saatle ilgili bilgiyi kullanmayan cevap 2 puan alır.")),
  ("Two of these students are going to welcome a new student. Choose one student and explain your choice with a personality adjective.", "Ece, because she is sociable (friendly) and she says hello to everyone.", 4, (2, "Öğrenciyi seçip kişilik sıfatı kullanmadan yalnız resimdeki davranışı yazan cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG18", parts=[
  ("Write the name of the shortest student.", "Yusuf.", 2, None),
  ("Write a question to compare Kerem and Ayşe.", "Is Kerem taller than Ayşe? / Who is taller, Kerem or Ayşe?", 4, (2, "İki adı ve doğru sıfatı yazıp '-er than' yapısını kurmayan soru (\"Is Kerem tall or Ayşe?\") 2 puan alır.")),
  ("Kerem says, \"I'm the tallest student here.\" Write your answer to Kerem. Use a name and a number from the graph.", "No, you aren't. Ece is taller than you. She is 162 cm.", 4, (2, "Kerem'in yanıldığını yazıp grafikten ad ya da sayı kullanmayan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG18", parts=[
  ("Write your answer: \"What does your best friend look like?\" Use two features.", "He is tall and he has got short brown hair. (Görünüş bildiren iki özellik yeterlidir.)", 4, (2, "Yalnız bir görünüş özelliği yazan ya da özelliklerden biri kişilik olan cevap 2 puan alır.")),
  ("Write your answer: \"What is he/she like?\"", "She is kind and funny. (En az bir kişilik sıfatı)", 2, None),
  ("Write your answer: \"Why do you like him/her?\" Give an example from your life.", "Because he is helpful. He always helps me with my homework.", 4, (2, "\"Because he is helpful\" gibi neden yazıp örnek davranış vermeyen cevap 2 puan alır."))]),
}
