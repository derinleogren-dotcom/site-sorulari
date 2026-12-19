from kit6 import *

PROF = ("Hi! I'm Ece. I'm eleven years old. I'm not very tall and I've got long curly hair and brown eyes. "
        "My friends say I'm cheerful and talkative. I love wearing colourful clothes, especially my yellow raincoat! "
        "I'm a bit messy, but I'm always on time.")
# 1
Q("R3", "K10 Profil", "kolay",
  'Ece wrote a profile for the "Meet Your Classmates" board in 6A.\n\n**According to Ece\'s profile, what does she look like?**',
  "She is short and has got long curly hair.",
  [("She is tall and has got straight hair.", "Uzun boylu değil; kıvırcık."),
   ("She has got blue eyes.", "Kahverengi."),
   ("She is bald.", "Uzun saç.")],
  "Görünüş cümleleri bulunur.", "not very tall, long curly hair.", "Kısa, kıvırcık.",
  g=BELGE("Ece's Profile", PROF, ["yagmurluk"], kisi="ece", renk="#FFF2C2"), uyaran="belge", tarif="Ece'nin profili.", beceri="ayrıntı okuma",
  surum=2)
# 2
Q("R3", "K1 Öncüllü", "orta",
  "Ms Kaya asks the class three questions about Ece's profile on the board.\n\n**I.** Ece talks a lot.\n**II.** Ece is often late.\n**III.** Ece likes colourful clothes.\n\n**Which statements are correct according to the profile?**",
  "I and III",
  [("Only I", "III de doğru."),
   ("I and II", "always on time."),
   ("II and III", "II yanlış.")],
  "Kişilik bilgileri metinle karşılaştırılır.", "talkative, on time, colourful.", "I ve III.",
  g=BELGE("Ece's Profile", PROF, ["semsiye_acik"], kisi="ece", renk="#E8F5E1"), uyaran="belge", tarif="Profil (yeşil).", beceri="ayrıntı doğrulama",
  surum=2)
# 3
Q("R2", "K2 Ana fikir", "kolay",
  "The school nurse hangs a new poster on the wall of her room.\n\n**What is the nurse's poster mainly about?**",
  "Staying healthy",
  [("A clothes shop", "Kıyafet yok."),
   ("A birthday party", "Yok."),
   ("A football match", "Yok.")],
  "Başlık ve ikonlar ana fikir.", "Healthy tips.", "Sağlık.",
  g=BELGE("5 Tips for a Healthy Body", "1. Brush your teeth twice a day.\n2. Wash your hands before meals.\n3. Sleep 9–10 hours.\n4. Eat fruit and vegetables.\n5. Exercise every day.", ["dis_fircasi", "elma"], renk="#D9F0D3"),
  uyaran="belge", tarif="Sağlık afişi.", beceri="göz gezdirme",
  surum=2)
# 4
Q("R3", "K8 Ayrıntı", "orta",
  'Kerem\'s mum puts a "Healthy Habits" card on the fridge for the family.\n\n**According to the card, how many hours should children sleep?**',
  "nine or ten hours",
  [("two hours", "Diş fırçalama 2 kez."),
   ("five hours", "İpucu sayısı."),
   ("twelve hours", "Yok.")],
  "Sayı bilgisi metinden.", "Sleep 9–10 hours.", "9-10 saat.",
  g=BELGE("Healthy Habits", "Brush teeth: 2 times a day\nSleep: 9–10 hours\nWater: 6–8 glasses", ["yatak_yan", "su_matarasi"], renk="#E1F0FA"), uyaran="belge", tarif="Alışkanlık kartı.", beceri="ayrıntı okuma",
  surum=2)
# 5
Q("R3", "K6 Eşleştirme", "orta",
  'Defne is playing a guessing game with her little brother. She reads two descriptions:\n\nA: "He\'s got a moustache and he\'s wearing a green apron."\nB: "She\'s wearing a white coat and she helps sick people."\n\n**Which pictures match descriptions A and B?**',
  "A – 3, B – 1",
  [("A – 1, B – 3", "Ters."),
   ("A – 2, B – 1", "2 çiftçi."),
   ("A – 3, B – 2", "B doktor.")],
  "Betimleme resimle eşlenir.", "1 doktor, 2 çiftçi, 3 esnaf.", "A-3, B-1.",
  g=SC(dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(zemin_renk=K.P["acik_gri"], kisiler=[("doktor", "on_duz", 0.5, 0.8)]), dict(zemin_renk=K.P["acik_gri"], kisiler=[("ciftci", "on_duz", 0.5, 0.8)]), dict(zemin_renk=K.P["acik_gri"], kisiler=[("esnaf", "on_duz", 0.5, 0.8)])]),
      [bant(3, 1, 0.14, ["1", "2", "3"])]), tarif="Doktor, çiftçi, esnaf.", beceri="betimleme okuma",
  surum=2)
# 6
Q("R2", "Grafikli", "orta",
  'The school magazine asked 6B students about friendship and wrote:\n\n"What is the best quality in a friend? Most students said \'kind\'. \'Funny\' was second. Fewer students chose \'clever\' than \'honest\'."\n\n**Which bar in the magazine\'s graph shows \'clever\'?**',
  "IV",
  [("I", "kind en çok."),
   ("II", "funny ikinci."),
   ("III", "honest > clever.")],
  "Karşılaştırma → çubuk.", "I 14, II 9, III 6, IV 3.", "IV.",
  g=CUBUK([14, 9, 6, 3], None, 16, 8, adlar=["I", "II", "III", "IV"], baslik="Best quality in a friend"), uyaran="grafik", tarif="Arkadaşlık özelliği grafiği.", beceri="metin + grafik",
  surum=2)
# 7
Q("R1", "K2 Tahmin", "kolay",
  'Zeynep opens a children\'s magazine and sees an article with the title "What\'s in My Wardrobe?" and a picture.\n\n**What will Zeynep probably read about in the article?**',
  "Clothes",
  [("Food", "Gardırop."),
   ("Animals", "Gardırop."),
   ("Sports", "Gardırop.")],
  "Başlık içerik tahmini.", "Wardrobe.", "Kıyafetler.",
  g=SC(dict(_boyut=(1600, 700), ham=[lambda W, H: K.rect(0.2 * W, 0.05 * H, 0.6 * W, 0.9 * H, K.P["ahsap"], rx=10, sw=4) + "".join(K.ikon(a)((0.3 + i * 0.13) * W, 0.45 * H, 0.45 * H) for i, a in enumerate(["elbise", "kazak", "mont", "etek"]))])),
  tarif="Açık gardırop, kıyafetler.", beceri="okumaya hazırlık",
  surum=2)
# 8
Q("R3", "K9 Doğru/Yanlış", "orta",
  "Yusuf is ill at home, and he sends a message to his friend Kerem in the morning.\n\n**Which statement is <u>NOT</u> correct according to Yusuf's message?**",
  "Yusuf has got a stomachache.",
  [("Yusuf can't go to school today.", "Doğru."),
   ("Yusuf has got a cold.", "Doğru."),
   ("Yusuf's nose is running.", "Doğru.")],
  "Mesajla çelişen.", "cold, runny nose, headache.", "Mide ağrısı yok.",
  g=SOHBET("yusuf", "kerem", [("sol", "Hi Kerem. I can't come to school today. I've got a cold."), ("sol", "My nose is running and I've got a headache."), ("sag", "Get well soon!")]),
  kt="olumsuz", tarif="Yusuf-Kerem mesajı.", beceri="ayrıntı okuma",
  surum=2)
# 9
Q("R3", "K10 E-posta", "orta",
  "Ayşe's cousin is visiting her family, so Ayşe writes an e-mail to Ece about her.\n\n**Why does Ayşe like her cousin, according to the e-mail?**",
  "Because she is generous and helpful.",
  [("Because she is tall.", "Görünüş; neden değil."),
   ("Because she lives in Izmir.", "Yer bilgisi."),
   ("Because she has got blue eyes.", "Görünüş.")],
  "Neden because ile.", "'I like her because she is generous and helpful.'", "Cömert ve yardımsever.",
  g=BELGE("To: Ece  |  From: Ayşe", "Hi Ece,\nMy cousin Zeynep is visiting us. She lives in Izmir. She is tall and she has got blue eyes. I like her because she is generous and helpful. She always shares her books with me.\nAyşe", ["kitap_yigini"], kisi="ayse", renk="#FCE4EC"),
  uyaran="belge", tarif="Ayşe'nin e-postası.", beceri="neden-sonuç",
  surum=2)
# 10
Q("R4", "K2 En uygun", "orta",
  "Ece has just read Ayşe's e-mail about her generous cousin Zeynep, and she wants to write back.\n\n**Which reply suits Ayşe's e-mail best?**",
  "Your cousin sounds lovely! My brother is generous too; he shares his toys with me.",
  [("My shoes are new.", "İlgisiz."),
   ("Izmir is a city.", "Yetersiz."),
   ("I don't have a bike.", "İlgisiz.")],
  "Okunana kişisel tepki.", "generous cousin.", "İlişkili yanıt.",
  uyaran="metin", uzun=True, beceri="okunana tepki",
  surum=2)
# 11
Q("R3", "K3 Tablo", "zor",
  'Ali is checking his classmate\'s table about hair. First, he reads the text in the book:\n\n"Kerem has got short black hair. Ece has got long brown hair. Yusuf has got short brown hair. Ayşe has got long black hair."\n\n**Which row of the table does <u>NOT</u> match the text?**',
  "Yusuf – long – brown",
  [("Kerem – short – black", "Doğru."),
   ("Ece – long – brown", "Doğru."),
   ("Ayşe – long – black", "Doğru.")],
  "Metin → tablo.", "Yusuf short.", "Yusuf satırı.",
  g=TABLO(["Name", "Hair length", "Hair colour"], [["Kerem", "short", "black"], ["Ece", "long", "brown"], ["Yusuf", "long", "brown"], ["Ayşe", "long", "black"]], ikon_sutun=["kerem_on_duz", "ece_on_duz", "yusuf_on_duz", "ayse_on_duz"]),
  kt="olumsuz", uyaran="tablo", tarif="Saç tablosu.", beceri="metinden tabloya",
  surum=2)
# 12
Q("R2", "K6 Eşleştirme", "orta",
  'Ece is walking down the street after school, and she sees three shop signs:\n\nA: "Winter Sale! Coats 300 TL"  B: "Summer Shoes – Sandals 150 TL"  C: "Sports Corner – Trainers"\n\n**Which shop sells something for a snowy day?**',
  "A",
  [("B", "Yaz."),
   ("C", "Spor."),
   ("B and C", "Kış için A.")],
  "Anahtar sözcük: winter, coats.", "Winter Sale.", "A.",
  g=SCY(dict(bg="ap_sehir", kisiler=[("ece", "yan_yuruyen", 0.5, 0.5)],
             ham=[lambda W, H: "".join(K.rect((0.04 + i * 0.32) * W, 0.05 * H, 0.28 * W, 0.24 * H, c, rx=14, sw=3) + K.rect((0.04 + i * 0.32 + 0.025) * W, 0.29 * H, 0.012 * W, 0.12 * H, "#8A8F98", sw=2) + K.rect((0.04 + i * 0.32 + 0.243) * W, 0.29 * H, 0.012 * W, 0.12 * H, "#8A8F98", sw=2)
                                       for i, c in enumerate(["#D6EAF8", "#FFF4B8", "#D5F5E3"]))]),
       [("metin", (0.05 + i * 0.32, 0.06, 0.26, 0.22), ["**" + a + "**", t], {"punto": 40, "hiza": "orta", "temiz": False, "aralik": 1.45}) for i, (a, t) in enumerate([("A", "Winter Sale! Coats 300 TL"), ("B", "Summer Shoes – Sandals 150 TL"), ("C", "Sports Corner – Trainers")])]), tarif="Şehirde kış.", beceri="göz gezdirme",
  surum=2)
# 13
Q("R1", "K5 Farklı olan", "kolay",
  'The students in 6C are going to read a text called "My Grandmother". Before reading, they guess some words.\n\n**Which word will they probably <u>NOT</u> read in the text?**',
  "spaceship",
  [("grey hair", "Uygun."),
   ("glasses", "Uygun."),
   ("kind", "Uygun.")],
  "Başlıkla ilgisiz.", "My Grandmother.", "spaceship.",
  kt="olumsuz", uyaran="metin", beceri="okumaya hazırlık",
  surum=2)
# 14
Q("R3", "Uzun şıklı", "zor",
  'The class newsletter has a short text about two best friends:\n\n"Defne and Elif are best friends, but they are different. Defne is tall with short hair and she is very sporty. Elif is shorter, has got long hair and prefers painting. They both are honest and kind."\n\n**Which statement is correct according to the newsletter?**',
  "Both girls are honest, but only Defne is sporty.",
  [("Elif is taller than Defne and has got short hair.", "Ters."),
   ("Defne prefers painting and Elif is sporty.", "Ters."),
   ("The girls are completely the same.", "different.")],
  "Benzerlik/farklılık okunur.", "both honest; Defne sporty.", "Doğru seçenek.",
  g=SC(dict(bg="ap_park", kisiler=[("ayse", "yan_kosan", 0.3, 0.64), ("elif", "yan_gosteren", 0.66, 0.5)], nesneler=[("tuval_sovale", 0.88, 0.97, 0.4)], ham=AD_ETIKET([("Defne", 0.3, 0.26), ("Elif", 0.66, 0.4)])[0]), AD_ETIKET([("Defne", 0.3, 0.26), ("Elif", 0.66, 0.4)])[1]), uzun=True, tarif="Defne koşuyor, Elif resim.", beceri="karşılaştırma",
  surum=2)
# 15
Q("R4", "K2 Görüş", "orta",
  "Kerem finished a story in the school library and filled in his reading log.\n\n**What is Kerem's opinion, according to his reading log?**",
  "Politeness is important.",
  [('Being rude is fine.', 'Logda tersini söylüyor.'),
      ('The story is too long.', 'Uzunluk hakkında görüş yok.'),
      ("Tom's friends are rude.", 'Kaba olan Tom; arkadaşları değil.')],
  "Okuma sonrası görüş.", "Okuma günlüğü: Tom kaba, arkadaşları onu bırakıyor; sihirli sözcükleri öğreniyor. Görüş: 'I think we should always be polite to others.'", "Kibarlık önemli.",
  g=KARTLAR([("kerem", "Kerem's Reading Log", [("Book:", "Tom and the Magic Words"), ("Main character:", "Tom, a rude boy"), ("Problem:", "He never says please or thank you, so his friends leave him."), ("Ending:", "He learns the magic words."), ("My opinion:", "I think we should always be polite to others.")], "kitap_acik")], su=1, W=1100, H=900, punto=36, renk="#F3EEFB"), tarif="Kerem'in okuma günlüğü kartı: kitap, karakter, sorun, son, görüş.", beceri="görüş",
  surum=2,
  uyaran='belge')
# 16
Q("R3", "K8 Tablo", "orta",
  "Defne is shopping for clothes with her mum, and they look at the shop's price list.\n\n**How much are the jeans and the T-shirt together, according to the price list?**",
  "three hundred and fifty liras",
  [("two hundred and fifty liras", "Sadece kot."),
   ("one hundred liras", "Sadece tişört."),
   ("four hundred liras", "Hesap hatası.")],
  "Tablodan iki değer toplanır.", "jeans 250, T-shirt 100.", "350.",
  g=TABLO(["Item", "Price"], [["!pantolon:jeans", "250 TL"], ["!tisort:T-shirt", "100 TL"], ["!kazak:jumper", "200 TL"]], renk="#FFF2C2"), uyaran="tablo", tarif="Fiyat listesi.", beceri="tablo okuma",
  surum=2)
# 17
Q("R3", "K13 Çıkarım", "zor",
  "Can finds a note from his mum on the kitchen table one morning.\n\n**What is the weather probably like today, according to Mum's note?**",
  "rainy and cold",
  [("hot and sunny", "Eldiven, şemsiye."),
   ("warm and windy", "Bot ve eldiven soğuk."),
   ("sunny and dry", "Şemsiye.")],
  "Kıyafetten hava çıkarımı.", "boots, umbrella, gloves.", "Yağmurlu ve soğuk.",
  g=BELGE("Note from Mum", "Can, wear your boots and take your umbrella today. Don't forget your gloves!\nLove, Mum", ["bot", "semsiye_acik"], kisi="anne", renk="#E1F0FA"), uyaran="belge", tarif="Anneden not.", beceri="çıkarım",
  surum=2)
# 18
Q("R2", "K2 Ana fikir", "orta",
  "Ayşe has started a blog, and her new post has a title and a first line.\n\n**What is the main idea of Ayşe's blog post?**",
  "Appearance can be different from personality.",
  [("Books have nice covers.", "Mecaz."),
   ("Serious people are always sad.", "Tersi."),
   ("The writer doesn't like her friend.", "Tersi.")],
  "Başlık ve ilk satır.", "looked serious, but funniest.", "Görünüş aldatabilir.",
  g=BELGE("Ayşe's Blog", "**Don't Judge a Book by Its Cover**\nMy new friend looked serious, but she is the funniest girl in class!", ["kitap_acik"], kisi="ayse", renk="#F3EEFB"), uyaran="belge", tarif="Blog başlığı.", beceri="ana fikir",
  surum=2)
# 19
Q("R4", "K10 Bağlam", "zor",
  'A reader writes a comment under Ayşe\'s blog post about shy people: "I\'m shy too, and people think I\'m unfriendly. Now I\'ll smile more and say hello first."\n\n**What will the reader do from now on?**',
  "Try to look friendlier by smiling and greeting people",
  [("Stop going to school", "Yok."),
   ("Write a blog about books", "Yok."),
   ("Change her clothes", "Yok.")],
  "Okunan metinden eylem planı.", "smile more, say hello first.", "Gülümseme ve selam.",
  uyaran="metin", beceri="okunanı kendine aktarma",
  surum=2)
# 20
Q("R3", "Görsel seçenek", "orta",
  'In the story corner, Mr Demir reads a sentence to the class: "It\'s raining. The girl is walking across the street. She is holding an umbrella."\n\n**Which picture matches the sentence from the story?**',
  "B",
  [("A", "Şemsiye yok."),
   ("C", "Şemsiyeli ama erkek."),
   ("A and C", "Yalnız B.")],
  "Her ayrıntı kontrol edilir.", "A kız şemsiyesiz, B kız şemsiyeli, C erkek şemsiyeli.", "B.",
  g=SC(dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(bg="ap_sokak", kisiler=[("zeynep", "yan_duz", 0.5, 0.62)]),
      dict(bg="ap_sokak", kisiler=[("ayse", "yan_semsiyeli", 0.5, 0.62)]),
      dict(bg="ap_sokak", kisiler=[("kerem", "yan_semsiyeli", 0.5, 0.62)])]), [bant(3, 1, 0.14, ["A", "B", "C"])]),
  tarif="3 panel kişi.", beceri="betimleme okuma",
  surum=2)

# ---------------- OYSS
OY("R3", "OYSS (görselli)", "orta",
   'Kerem wrote about his grandfather for the "My Family" board in the classroom. **Answer** the questions.',
   [P("**Write** two things about his appearance.", "He has got white hair. He wears glasses / has a beard.", 4, "Her doğru 2 puan."),
    P("**Write** two personality words.", "patient, wise", 2, "Her doğru 1 puan.")],
   "Betimleme okuma.", g=BELGE("My Grandfather", "My grandfather is seventy years old. He has got white hair and a short beard. He wears glasses. He is patient and wise. He tells me great stories.", ["kitap_acik"], kisi="dede", renk="#FFF2C2"),
   uyaran="belge", tarif="Dede betimlemesi.", beceri="ayrıntı okuma",
  surum=2)

OY("R2", "OYSS (görselli)", "kolay",
   'A clothes shop has a big sale this week, and Defne has 300 TL. **Answer** the questions according to the sale poster.',
   [P("**Write** the cheapest item and its price.", "Socks – 50 TL", 2), P("**Write** what you can buy with 300 TL.", "A coat. / jeans and socks", 2)],
   "Göz gezdirme.", g=TABLO(["SALE!", "Price"], [["!mont:coat", "300 TL"], ["!pantolon:jeans", "250 TL"], ["!corap:socks", "50 TL"]], renk="#FBE3E3"), uyaran="tablo", tarif="İndirim afişi.", beceri="göz gezdirme",
  surum=2)

OY("R3", "OYSS (bağlam)", "orta",
   'Ms Kaya writes two short descriptions on the board:\n"Ece is short and she has got curly hair. She is talkative and cheerful. Yusuf is tall and slim. He is quiet but very clever."',
   [P("**Complete** the table: name – appearance – personality.", "Ece – short, curly hair – talkative, cheerful; Yusuf – tall, slim – quiet, clever", 6, "Her doğru hücre 1 puan.")],
   "Metinden tabloya.", uyaran="metin", beceri="metinden tabloya",
  surum=2)

OY("R4", "OYSS (görselli)", "zor",
   'Ayşe wrote a second blog post about her new friend, "Don\'t Judge a Book by Its Cover". **Answer** the questions.',
   [P("**Write** what the writer learned.", "Appearance is not the same as personality.", 2),
    P("**Write** about a person who surprised you (2 sentences).", "My neighbour looked strict, but he is very kind. He helps everyone.", 4, "Her uygun cümle 2 puan.")],
   "Okumadan kendine aktarım.", g=BELGE("Ayşe's Blog", "My new friend looked serious on the first day. Then we worked together, and she told funny stories. Now she is my best friend!", ["kitap_acik"], kisi="zeynep", renk="#E8F5E1"),
   uyaran="belge", tarif="Blog yazısı.", beceri="okuma sonrası görüş",
  surum=2)

OY("R1", "OYSS (bağlam)", "kolay",
   'Your English book has a new reading text called "My Favourite Clothes". Before you read it, think about the title.',
   [P("**Write** three words you think you will read.", "jeans, T-shirt, trainers, colourful (herhangi üçü)", 3, "Her uygun sözcük 1 puan.")],
   "Okumaya hazırlık.", uyaran="metin", beceri="okumaya hazırlık",
  surum=2)
