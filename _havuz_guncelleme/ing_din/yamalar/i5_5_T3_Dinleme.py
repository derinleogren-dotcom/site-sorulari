# İngilizce 5 · Tema 3 · Dinleme (metinler sesli metnin dökümüdür)
KN = {"KG1": "Karşılaştırma", "KG2": "Değişen ve değişmeyen", "KG3": "Çıkarım", "KG4": "Hatayı bulma", "KG5": "Koşul değişince", "KG6": "Sonuçtan başa", "KG7": "Temsil değiştirme",
      "KG8": "Ölçütlere göre karar", "KG9": "Gerekli bilgi", "KG10": "Çürüten örnek", "KG13": "Sınır koşulu", "KG14": "Kuralı uygulama", "KG15": "İki kaynağı birleştirme", "KG17": "Neden-sonuç", "KG18": "Kanıt seçme"}
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, beceri=alan, tip=KN[kurgu], neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran, baglam=True, kok_tipi="olumlu",
             belge=None, tablo=None, secenek_sutun=None, uzun_sikli=max(len(x) for x in s["secenekler"]) > 60)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    d.update(k); return d
def onar(harf, a, b, c, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [1, 2, 5, 7, 9, 12, 16, 17, 18, 19]
BO = [4]
T = {
3: yen("KG3", "kayak merkezinde rehber", "2. OYSS ile aynı saatli rutin şeridi; metin ile şerit aynı bilgiyi veriyordu",
  "A class is on a ski trip. The guide talks to the students in the morning:\n\n<i>\"It's very cold now, so wear your coats and gloves. After lunch, it's sunny. You can take off your gloves then. But keep your boots on all day, please!\"</i>\n\nI. The students need gloves in the morning.\nII. The students take off their boots after lunch.\nIII. The weather changes during the day.\n\n**Which statements are correct according to the guide?**",
  sec("C", "I and III", [
    ("I only", "Sabah soğuk, öğleden sonra güneşli olmasını hava değişimi saymaz."),
    ("II and III", "Çıkarılacak giysinin eldiven değil bot olduğunu sanır."),
    ("I, II and III", "'Keep your boots on all day' cümlesini kaçırır.")]),
  "Her ifade, rehberin ilgili cümlesiyle ayrı ayrı karşılaştırılır.", "Sabah: çok soğuk, mont ve eldiven. Öğleden sonra: güneşli, eldiven çıkar. Bot bütün gün kalır.", "I ve III doğru, II yanlıştır."),
4: yen("KG8", "kayıp eşya bürosu", "cevap resimden bile gerekmeden bulunuyordu; şıklar konu dışı",
  "Arda calls the lost property office at the bus station:\n\n<i>\"Hello. I can't find my jacket. It's blue. It's got white buttons, but it hasn't got a hood.\"</i>\n\nThe officer looks at the list of jackets.\n\n**Which jacket is Arda's?**",
  sec("B", "Jacket 2", [
    ("Jacket 1", "Renk ve düğme doğru; 'hasn't got a hood' sözünü kaçırır."),
    ("Jacket 3", "Renk ve kapüşon doğru; düğme rengine bakmaz."),
    ("Jacket 4", "Düğme ve kapüşon doğru; ceketin rengini atlar.")]),
  "Üç özellik (renk, düğme, kapüşon) aynı satırda birlikte aranır.", "Arda'nın ceketi mavi, düğmeleri beyaz, kapüşonu yok. Bu üç bilgi yalnız 2. satırdadır.", "Arda'nın ceketi 2 numaralı cekettir.",
  lambda y: K8.tablo(y, "LOST PROPERTY · Jackets", ["Jacket", "Colour", "Buttons", "Hood"], [["1", "blue", "white", "yes"], ["2", "blue", "white", "no"], ["3", "blue", "black", "no"], ["4", "green", "white", "no"]], ilk_gen=0.18, H=800), "tablo", "Ceketlerin özellikleri yalnız listededir."),
6: yen("KG5", "kamp antrenöründen sesli mesaj", "1, 2 ve 11 ile aynı 'fotoğrafı betimle' işi",
  "At the football camp, the players get up at seven every day. Tonight they get a voice message from their coach:\n\n<i>\"Hi, team! Tomorrow is the big match. Please get up one hour early. We have breakfast half an hour after that.\"</i>\n\n**What time do the players have breakfast tomorrow?**",
  sec("A", "at half past six", [
    ("at six o'clock", "Kalkış saatini bulur, kahvaltının yarım saat sonra olduğunu atlar."),
    ("at seven o'clock", "Her günkü kalkış saatini yarınki kahvaltı saati sanır."),
    ("at half past seven", "Yarım saati ekler ama 'one hour early' bilgisini kullanmaz.")]),
  "Önce yeni kalkış saati, sonra kahvaltı saati bulunur.", "7.00'den bir saat erken = 6.00. Yarım saat sonra = 6.30.", "Oyuncular yarın saat altı buçukta kahvaltı eder.", zorluk="zor"),
8: dict(karar="onar", istem="Four equal panels in a row with thin borders, a story about the same 11-year-old boy (very short dark hair, blue T-shirt, dark blue trousers). Panel 1: he sits at a desk and writes in a notebook, two school books open, daylight in the window. Panel 2: he rides a red bike in a park with a helmet on. Panel 3: he eats soup at a dinner table with his mother and father, lamp on, dark sky in the window. Panel 4: he sleeps in bed, the room is dark, moon and stars in the window. Leave an empty white strip under each panel. Do not show any clocks."),
10: onar("B", "%20'lik televizyon dilimini daire grafiğinin yarısı sanır.", "Kitap (%25) ile futbolu (%30) ters karşılaştırır.", "Ece ve Kerem'i doğru bulur, Ayşe'nin karşılaştırmasını yüzdelerle denetlemez."),
11: yen("KG18", "fırıncının günü", "6 ve 20 ile aynı 'fotoğrafı betimle' işi",
  "A baker talks about his day on a children's radio programme:\n\n<i>\"I get up at three in the morning. I wear a white hat and a white apron. I finish work at noon. I sleep for an hour in the afternoon, and I go to bed at nine.\"</i>\n\nThe presenter says, \"You start your day when most people are asleep!\"\n\n**Which sentence gives the presenter this idea?**",
  sec("A", "I get up at three in the morning.", [
    ("I wear a white hat and a white apron.", "İş giysisini anlatır; günün ne zaman başladığını söylemez."),
    ("I finish work at noon.", "İşin bitiş saatini başlangıç saatiyle karıştırır."),
    ("I sleep for an hour in the afternoon.", "'Sleep' sözcüğünü görür; bu, fırıncının öğleden sonraki uykusudur.")]),
  "Bir düşüncenin kanıtı, o düşünceyi doğuran bilgidir.", "Sunucu günün çok erken başladığını söylüyor; insanlar gece üçte uyur.", "Kanıt cümlesi 'I get up at three in the morning.'dir."),
13: yen("KG17", "yorgun sporcu", "şıkların üçü konuyla ilgisizdi; tek bakışta bulunuyordu",
  "Coach Murat talks to Ege before the training:\n\n<i>Coach: \"You are always tired, Ege. Do you go to bed late?\"\nEge: \"No, I go to bed at nine. But my phone is in my bed, and I play games until midnight.\"</i>\n\n**What is the best advice for Ege?**",
  sec("D", "Leave your phone in another room at night.", [
    ("Go to bed at nine every evening.", "Ege zaten dokuzda yatıyor; bu öneri sorunu çözmez."),
    ("Play your games before the training.", "Oyunu yalnız sevilen etkinlik sayar, uykusuzluğun nedenini görmez."),
    ("Get up early and go to school on time.", "Geç kalma sorunu varmış gibi düşünür; Ege az uyuyor.")]),
  "İyi öneri sorunun nedenini ortadan kaldırır.", "Ege dokuzda yatıyor ama telefonla gece yarısına kadar oynuyor; neden yataktaki telefon.", "Telefonu başka odaya bırakmak uykusuzluğu çözer."),
14: yen("KG9", "sinemada buluşma", "Okuma T4 ile aynı 'What time do you get up on Sundays?' mesajı",
  "Mert waits for Selin's brother at the cinema door. He doesn't know him. Three boys are at the door now. Selin's brother calls him:\n\n<i>\"Hi, Mert! I'm at the door. I'm tall, and I've got short hair.\"</i>\n\n**Which question helps Mert find the right boy?**",
  sec("C", "What colour is your jacket?", [
    ("Are you tall or short?", "Üç çocuk da uzun boylu; bu bilgi zaten telefonda söylendi."),
    ("Have you got long hair?", "Üç çocuğun da saçı kısa; bu soru onları ayırmaz."),
    ("Are you in the cinema now?", "Yerini zaten söyledi; üç çocuk da kapıda bekliyor.")]),
  "Yararlı soru, üç kişide farklı olan özelliği sorar.", "Tablo: boy ve saç üçünde de aynı; yalnız ceket renkleri farklı.", "Mert ceket rengini sormalıdır.",
  lambda y: K8.tablo(y, "Boys at the cinema door", ["", "Height", "Hair", "Jacket"], [["Boy 1", "tall", "short", "red"], ["Boy 2", "tall", "short", "black"], ["Boy 3", "tall", "short", "yellow"]], ilk_gen=0.18, renk="mor", H=680), "tablo", "Üç çocuğun ortak ve farklı özellikleri yalnız tablodadır."),
15: yen("KG4", "dans dersi", "vücut bölümlerini numaralama işi üç birimde aynı",
  "A dance teacher tells the steps to the class:\n\n<i>\"First, clap your hands. Then, move your shoulders. After that, touch your knees. Last, close your eyes.\"</i>\n\nPelin writes the body parts on a card, but one of them is wrong.\n\n**Which step is wrong on Pelin's card?**",
  sec("D", "Step 4", [
    ("Step 1", "'Clap' sözcüğünü bilmez; alkış ellerle yapılır, kart doğrudur."),
    ("Step 2", "'Shoulders' sözcüğünü tanımaz; kartta doğru yazılmıştır."),
    ("Step 3", "'Knees' okunuşunu yakalayamaz; kartta doğru yazılmıştır.")]),
  "Duyulan her adımdaki vücut bölümü kartla sırayla karşılaştırılır.", "1 hands, 2 shoulders, 3 knees doğru. 4. adımda 'eyes' denir, kartta 'ears' yazar.", "Yanlış adım dördüncüdür.",
  lambda y: K8.akis(y, ["hands", "shoulders", "knees", "ears"], baslik="Pelin's dance card", renk="turuncu", boy=48), "belge", "Pelin'in yazdığı sözcükler yalnız karttadır.", zorluk="kolay"),
20: yen("KG7", "ikizler", "6 ve 11 ile aynı 'fotoğrafı betimle' işi; dört öğrenci yorumu kalıbı",
  "Ada and Arya are twins. Ada talks about them in class:\n\n<i>\"We have got the same brown eyes. My hair is long, but Arya's hair is short. Arya wears glasses, but I don't. I get up at seven, and Arya gets up at eight.\"</i>\n\nTheir friend draws a diagram for them.\n\n**Which phrase goes in the middle?**",
  sec("A", "brown eyes", [
    ("short hair", "Yalnız Arya'nın özelliğidir; Ada'nın saçı uzundur."),
    ("glasses", "'But I don't' sözünü kaçırır; gözlük yalnız Arya'dadır."),
    ("gets up at seven", "Ada'nın kalkış saatidir; Arya sekizde kalkar.")]),
  "Şemanın ortasına iki kişide de bulunan özellik yazılır.", "'The same brown eyes' ortak özelliktir; saç, gözlük ve kalkış saati farklıdır.", "Ortaya 'brown eyes' yazılır.",
  lambda y: F.venn(y, "THE TWINS", "Ada", "Arya", ["…"], ["?"], ["…"], boy=70, H=760), "şema", "Boş bölümün iki kişinin ortak alanı olduğu yalnız şemada görülür.", zorluk="orta"),
}
O = {
1: dict(karar="onar", kurgu="KG15", parts=[
  ("Write the number of the picture for Ece and the number of the picture for Can.", "Ece: II, Can: III", 4, (2, "İki numaradan yalnız biri doğruysa 2 puan.")),
  ("Write the words that help you find Can. Write two of them.", "curly hair, black hair, glasses", 2, (1, "İpuçlarından yalnız birini yazan cevap 1 puan alır.")),
  ("Describe the boy in picture I. Write two sentences.", "He has got short brown hair. He is wearing an orange T-shirt.", 4, (2, "Saç ya da giysi için yalnız bir doğru cümle varsa 2 puan."))]),
2: dict(karar="onar", kurgu="KG15", parts=[
  ("Write the time Zeynep gets up.", "At seven o'clock.", 2, None),
  ("Write what Zeynep does at half past twelve.", "She has lunch.", 3, (1, "Yalnız \"lunch\" yazan, cümle kurmayan cevap 1 puan alır.")),
  ("Zeynep's cousin gets up at nine o'clock. Can they have breakfast together before school? Explain in one sentence.", "No, because Zeynep goes to school at half past seven.", 4, (1, "\"No\" yazıp Zeynep'in okul saatini gerekçe göstermeyen cevap 1 puan alır."))]),
3: dict(karar="yenile", kurgu="KG17", baglam_alani="doktor muayenesi", neden="numaralı vücut resmi test 15 ve Sözcük O1 ile aynı", gorsel=None, uyaran="metin",
  kok="Listen to the conversation at the doctor's.\n\nDoctor: Hello, Mina. What's the problem?\nMina: My eyes are red, and my head hurts.\nDoctor: Do you use a computer?\nMina: Yes. I play computer games for five hours every day.\nDoctor: Do you go out and play with your friends?\nMina: No, I don't.",
  parts=[
  ("Write the two body parts that Mina talks about.", "eyes, head", 2, (1, "İki sözcükten yalnız biri doğruysa 1 puan.")),
  ("Explain why Mina's eyes are red. Use the information in the conversation.", "Because she plays computer games for five hours every day.", 4, (2, "\"Computer\" yazıp her gün beş saat oynadığını belirtmeyen cevap 2 puan alır.")),
  ("Write the doctor's advice. Write one sentence with 'Don't' and one sentence without it.", "Don't play computer games for five hours. Go out and play with your friends.", 4, (2, "Uygun önerilerden yalnız biri yazılmışsa 2 puan."))]),
5: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the time most students go to bed.", "At half past nine.", 2, None),
  ("Write the number of students who go to bed at ten o'clock or later. Use the chart.", "Eight students (6 + 2 = 8).", 3, (1, "Yalnız saat ondaki altı öğrenciyi yazan cevap 1 puan alır.")),
  ("The school starts at eight. Is half past ten a good bedtime for a student? Write your answer and one reason.", "No, it isn't. It's very late, and students are tired in the morning.", 4, (2, "Görüşünü yazıp nedenini yazmayan cevap 2 puan alır."))]),
}
