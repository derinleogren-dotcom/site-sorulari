# 5. sınıf · Theme 4 Family Life · Okuma (R1–R4) · 20 test + 5 OYSS
exec(open("/home/user/ing5/birimler/_t4ortak.py", encoding="utf-8").read())

AILE_PANEL = panel([dict(bg="ap_mutfak", kisiler=[("anne", "yan_duz", 0.35, 0.72)], masa=[(0.5, 0.66, 0.4)], nesneler=[("corba_kase", 0.68, 0.665, 0.22)]),
                    dict(bg="ap_park", kisiler=[("baba", "yan_yuruyen", 0.4, 0.72)], nesneler=[("kopek", 0.68, 0.95, 0.2)]),
                    dict(bg="ap_salon", kisiler=[("dede", "yan_oturan", 0.35, 0.62)], nesneler=[("radyo", 0.62, 0.97, 0.3)]),
                    dict(bg="ap_salon", kisiler=[("nine", "yan_oturan", 0.35, 0.62)], nesneler=[("tuval_sovale", 0.68, 0.97, 0.55)])],
                   2, 2, ["I", "II", "III", "IV"])

MAIL = ("Hi Ayşe,\nThis is my family. My father is a pilot, so he travels a lot. My mother is a teacher. She goes to school by bike every morning. "
        "My big brother, Mert, is fifteen. He plays basketball after school. On Saturdays, we all have a big breakfast together. "
        "On Sundays, my grandparents visit us and my grandmother makes pancakes. I love weekends!\nWrite soon,\nLena")

# 1
T("K2 En uygun", "kolay", "R1",
  "Look at the title and the picture of a magazine article before you read it.\n<b>A Busy Day for the Kaya Family</b>\n\n**What is the article probably about?**",
  "the daily routines of a family",
  [("a school club for students", "Başlıkta 'Family' var; okul kulübü değil."),
   ("a holiday in another country", "Başlık 'busy day' diyor; tatil değil."),
   ("the rules of a library", "Resim ve başlıkla ilgisiz.")],
  "Okuma öncesi başlık ve resim konuyu tahmin ettirir.", "Başlık: 'A Busy Day for the Kaya Family'; resim: salonda bütün aile.",
  "Konu ailenin günlük rutini.", g=sahne(dict(bg="ap_salon", kisiler=[("dede", "on_duz", 0.15, 0.62), ("nine", "on_duz", 0.32, 0.6), ("baba", "on_duz", 0.52, 0.7), ("anne", "on_duz", 0.7, 0.66), ("ali", "on_el_sallama", 0.87, 0.5)])),
  cizim="Makale görseli: salonda büyükanne, büyükbaba, anne, baba ve çocuktan oluşan Kaya ailesi.", uyaran="resim", beceri="okuma öncesi tahmin")

# 2
T("K6 Eşleştirme", "orta", "R3",
  "Read the sentences from the article and look at the pictures (I–IV).\n1. Grandpa listens to the news on the radio every morning.\n2. Dad walks the dog in the park before work.\n3. Grandma paints pictures in her free time.\n4. Mum cooks soup for dinner.\n\n**Which of the following matches the sentences with the pictures correctly?**",
  "1 – III, 2 – II, 3 – IV, 4 – I",
  [("1 – IV, 2 – II, 3 – III, 4 – I", "Büyükanne ile büyükbabanın panellerini karıştırma."),
   ("1 – III, 2 – I, 3 – IV, 4 – II", "Anne ile babayı karıştırma."),
   ("1 – I, 2 – II, 3 – IV, 4 – III", "Radyo ile çorbayı karıştırma.")],
  "Her cümledeki kişi ve etkinliği panellerdeki kişi ve nesneyle eşle.",
  "I çorba (anne), II köpek (baba), III radyo (büyükbaba), IV tuval (büyükanne).", "1–III, 2–II, 3–IV, 4–I.",
  g=AILE_PANEL, cizim="Aynı 4 panel (aile rutini).", uyaran="resim", beceri="cümleyi resimle eşleme")

# 3
T("K1 Öncüllü", "orta", "R3",
  "Read Lena's e-mail.\n\n" + MAIL + "\n\nI. Lena's mother goes to work by bike.\nII. Mert plays basketball before school.\nIII. Lena's grandmother makes pancakes on Sundays.\n\n**Which of the statements above are correct?**",
  "I and III",
  [("I only", "Pazar bilgisini kaçırma."), ("II and III", "'after school' yerine 'before school' kabul etme."), ("I, II and III", "II'yi sınamama.")],
  "Her ifadeyi e-postadaki ilgili cümleyle karşılaştır.", "Anne okula bisikletle gider; Mert okuldan sonra basketbol; büyükanne Pazar krep yapar.",
  "I ve III doğru.",
  g=sahne(dict(bg="ap_salon", kisiler=[("ayse", "yan_oturan", 0.4, 0.55)], masa=[(0.5, 0.64, 0.35)], nesneler=[("bilgisayar", 0.66, 0.645, 0.22)])),
  cizim="Salonda bilgisayardan e-posta okuyan Ayşe.", uyaran="e-posta", beceri="e-postadan ayrıntı")

# 4
T("K3 Olumsuz kök", "orta", "R3", kt="olumsuz",
  kok="Read Lena's e-mail in question 3 again.\n\n**Which of the following is <u>NOT</u> true according to the e-mail?**",
  dogru="Lena's father is a teacher and he stays at home.",
  celd=[("Lena's father travels a lot because of his job.", "Pilot olduğu için çok seyahat eder; doğru."),
        ("Lena's brother is fifteen years old.", "E-postada var; doğru."),
        ("Lena's family has breakfast together on Saturdays.", "E-postada var; doğru.")],
  ilke="Her ifadeyi metinle sına; kişi-meslek eşleşmesine dikkat et.", veri="Baba pilot, anne öğretmen.", sonuc="Baba öğretmen değil.",
  uyaran="e-posta", beceri="metinle doğrulama")

# 5
T("K8 Boşluk doldurma", "kolay", "R3",
  "Read the note on the fridge.\n\n**Which word completes the note?**",
  "always",
  [("never", "'He is always hungry' ile çelişir; köpek beslenmeli."),
   ("tonight", "'before school' ile çelişir."),
   ("yesterday", "Rica cümlesi (please …) geçmiş zamanla kurulmaz.")],
  "Not, her sabah yapılması gereken bir işi hatırlatıyor; sıklık zarfı 'always' uyar.",
  "Not: 'Ali, please ______ feed Max before school. He is always hungry in the morning. Love, Mum'", "'always' uyar.",
  g=sahne(dict(bg="ap_mutfak", kisiler=[("ali", "yan_duz", 0.65, 0.56, True)], nesneler=[("kopek", 0.85, 0.97, 0.22)],
               ham=[lambda W, H: K.rect(0.06 * W, 0.08 * H, 0.42 * W, 0.42 * H, "#FFF6B0", rx=10, sw=3)]),
          [kutu(0.07, 0.09, 0.4, 0.4, "Ali, please ______ feed Max before school. He is always hungry in the morning.\nLove, Mum", maks=40)]),
  cizim="Mutfakta sarı not kâğıdı, Ali ve köpek Max.", uyaran="not", beceri="nottaki boşluğu tamamlama")

# 6
T("Tip3k Karar", "orta", "R3",
  "Read the Yıldız family's weekly plan. Each picture shows a match or a course <b>outside the house</b>. Grandma wants to visit them on a day when <b>everyone is at home in the evening</b>.\n\n**Which day is the best for Grandma's visit?**",
  "Thursday",
  [("Monday", "Babanın Pazartesi akşamı futbolu var."), ("Tuesday", "Annenin Salı akşamı kursu var."), ("Wednesday", "Elif'in Çarşamba akşamı piyano dersi var.")],
  "Her günü tek tek kontrol et; kimsenin etkinliği olmayan akşamı bul.",
  "Pzt baba futbol, Salı anne resim kursu, Çar Elif piyano, Per boş.", "Perşembe akşamı herkes evde.",
  g=program([["futbol_topu", "boya_paleti", "piyano_dik", None]], ["Monday", "Tuesday", "Wednesday", "Thursday"], ["evening"]),
  cizim="Haftalık akşam planı: Pzt futbol (baba), Salı resim (anne), Çar piyano (Elif), Per boş.",
  uyaran="tablo", beceri="plana göre karar")

# 7
T("K5 Çok sütunlu", "zor", "R3",
  "Read the texts.\n<i>Ece:</i> My mother gets up at six. She makes breakfast and then goes to the hospital. She is a nurse.\n"
  "<i>Kerem:</i> My father gets up at eight. He works at home on his computer. He is a writer.\n\n**Which of the following is correct?**",
  ["a nurse", "at home"],
  [(["a doctor", "at home"], "Hemşire yerine doktor deme."),
   (["a nurse", "at the hospital"], "Kerem'in babasının iş yerini anneninkiyle karıştırma."),
   (["a writer", "at a school"], "Meslekleri karıştırma.")],
  "Her sütun için ilgili metni oku.", "Ece'nin annesi hemşire; Kerem'in babası evde çalışır.", "a nurse – at home.",
  sutun=["Ece's mother is …", "Kerem's father works …"],
  g=panel([dict(bg="ap_hastane", kisiler=[("anne", "yan_duz", 0.4, 0.72)]), dict(bg="ap_salon", kisiler=[("baba", "yan_oturan", 0.35, 0.6)], masa=[(0.45, 0.64, 0.35)], nesneler=[("bilgisayar", 0.6, 0.645, 0.22)])],
          2, 1, ["Ece's mother", "Kerem's father"], H=560),
  cizim="2 panel: hastanede anne, evde bilgisayarla çalışan baba.", uyaran="resim", beceri="iki metinden bilgi")

# 8
T("K7 Sıralama", "kolay", "R2",
  "Read Yusuf's blog post quickly. The pictures show his Sunday.\n<i>Yusuf:</i> On Sundays, I get up late. First, we have breakfast with my grandparents. Then my father and I ride our bikes in the park. In the evening, we watch a film together.\n\n**Which order of the pictures matches the blog post?**",
  "II – III – I",
  [("I – II – III", "Akşam filmini başa koyma."), ("III – II – I", "Kahvaltıyı bisikletten sonra koyma."), ("II – I – III", "Film ile bisikleti yer değiştirme.")],
  "First, Then, In the evening sözcükleri sırayı verir.", "I film (TV), II kahvaltı, III bisiklet.", "Sıra II – III – I.",
  g=panel([dict(bg="ap_salon", kisiler=[("yusuf", "yan_oturan", 0.3, 0.55)], nesneler=[("televizyon", 0.7, 0.8, 0.3)]),
           dict(bg="ap_mutfak", nesneler=[("yemek_sofrasi", 0.5, 0.97, 0.5)]),
           dict(bg="ap_park", kisiler=[("yusuf", "yan_bisiklette", 0.45, 0.6)])], 3, 1, ["I", "II", "III"], H=560),
  cizim="3 panel: TV izleme, kahvaltı sofrası, parkta bisiklet.", uyaran="resim", beceri="hızlı okuma ve sıralama")

# 9
T("K2 En uygun (grafik)", "orta", "R2", grafik=True,
  kok="Look quickly at the chart in a school magazine: <b>How often do you help your family at home?</b> (number of students)\n\n**What does the chart show?**",
  dogru="Most students sometimes help their families.",
  celd=[("Most students never help their families.", "En kısa sütunu en uzun sanma."),
        ("All students always help their families.", "Tek bir sütunu genelleme."),
        ("Nobody usually helps the family.", "'usually' sütununu yok sayma.")],
  ilke="En yüksek sütunu bul ve başlıkla birlikte yorumla.", veri="always 4, usually 6, sometimes 12, never 2.",
  sonuc="En çok öğrenci 'sometimes' diyor.",
  g=cubuk([4, 6, 12, 2], ["supurge", "supurge", "supurge", "supurge"], ["always", "usually", "sometimes", "never"], 14, 7),
  cizim="Sütun grafiği: always 4, usually 6, sometimes 12, never 2.", uyaran="grafik", beceri="grafiği hızla okuma")

# 10
T("K13 Görüş değerlendirme", "zor", "R4", kt="görüş", grafik=True,
  kok="Look at the chart in question 9 again. Four students commented on it.\n<i>Ali:</i> Twelve students sometimes help their families.\n<i>Elif:</i> More students always help than usually help.\n<i>Can:</i> Only two students never help at home.\n<i>Zeynep:</i> Ten students always or usually help their families.\n\n**Whose comments are correct?**",
  dogru="Ali, Can and Zeynep",
  celd=[("Ali and Elif", "4 ile 6'yı karşılaştırmama."), ("Elif and Can", "Elif'in yorumunu doğru sanma."), ("Ali and Can", "4+6=10 toplamasını yapmama.")],
  ilke="Her yorumu grafikteki sayılarla sına.", veri="always 4, usually 6, sometimes 12, never 2.",
  sonuc="Ali, Can, Zeynep (4+6=10) doğru; Elif yanlış.",
  g=cubuk([4, 6, 12, 2], ["supurge", "supurge", "supurge", "supurge"], ["always", "usually", "sometimes", "never"], 14, 7),
  cizim="Aynı sütun grafiği.", uyaran="grafik", beceri="grafik yorumunu sınama")

# 11
T("Görsel seçenek", "kolay", "R3",
  "Read the text.\n<i>Defne:</i> My grandfather is very active. Every morning, he goes swimming. No, sorry, that's my uncle! My grandfather rides his bike every morning.\n\n**Which picture shows Defne's grandfather's morning activity?**",
  "III",
  [("I", "Amcanın etkinliğini (yüzme) seçme."), ("II", "Kitap okumayı seçme."), ("IV", "Satrancı seçme.")],
  "Metindeki düzeltmeye dikkat et: büyükbaba bisiklet sürer.", "I yüzme, II kitap, III bisiklet, IV satranç.", "Cevap III.",
  g=ikon_satiri(["mayo", "kitap_acik", "bisiklet", "satranc"], ["I", "II", "III", "IV"]),
  cizim="Dört ikon kartı: mayo, kitap, bisiklet, satranç.", uyaran="resim", beceri="dikkatli okuma")

# 12
T("K9 D/Y dizisi", "orta", "R3",
  "Read the text about Emre's family.\nEmre lives in Trabzon with his parents and his little sister, Nil. His father is a fisherman. He gets up at five o'clock and goes to the sea. His mother works at a bank. In the evenings, the family usually eats fish for dinner. Nil is four, and she loves drawing.\n\n"
  "1. Emre has a little sister.\n2. Emre's father gets up early.\n3. Emre's mother is a fisherman.\n4. Nil likes drawing.\n\n**Which of the following shows True (T) and False (F) for the sentences in order?**",
  "T – T – F – T",
  [("T – F – F – T", "Saat 5'i erken saymama."), ("T – T – T – T", "Meslekleri karıştırma."), ("F – T – F – T", "Nil'i abla sanma.")],
  "Her cümleyi metinle karşılaştır.", "Kız kardeş Nil; baba 5'te kalkar, balıkçı; anne bankada; Nil resim sever.", "T – T – F – T.",
  g=sahne(dict(bg="ap_sahil", kisiler=[("baba", "yan_duz", 0.4, 0.7)], nesneler=[("balik_yuzen", 0.75, 0.9, 0.12, "merkez"), ("sepet", 0.6, 0.97, 0.16)])),
  cizim="Sahilde balık sepetiyle balıkçı baba.", uyaran="resim", beceri="metinde D/Y")

# 13
T("K10 Hata bulma", "orta", "R3", kt="olumsuz",
  kok="Read Can's text about his grandmother. One sentence does not belong to the text.\n(I) My grandmother lives with us. (II) She gets up early and makes tea for everyone. (III) My school has a big library. (IV) In the afternoon, she knits scarves for us.\n\n**Which sentence does <u>NOT</u> fit the text?**",
  dogru="III",
  celd=[("I", "Büyükanneyle ilgili; uyumlu."), ("II", "Büyükannenin rutini; uyumlu."), ("IV", "Büyükannenin hobisi; uyumlu.")],
  ilke="Metnin konusu büyükanne; konudan sapan cümleyi bul.", veri="(III) okul kütüphanesi.", sonuc="III konu dışı.",
  g=sahne(dict(bg="ap_salon", kisiler=[("nine", "yan_oturan", 0.45, 0.6)], nesneler=[("atki", 0.53, 0.7, 0.13, "merkez")], ham=[orgu_sisi(0.525, 0.645, 0.05)])),
  cizim="Salonda atkı ören büyükanne.", uyaran="resim", beceri="metin bütünlüğü")

# 14
T("K2 En uygun", "zor", "R4", uzun=True,
  kok="You read Lena's e-mail in question 3. She asks: \"What do you do with your family at the weekend?\"\n\n**Which of the following is the best answer for Lena?**",
  dogru="On Saturdays, we visit my grandparents, and on Sundays we usually go to the park together.",
  celd=[("My father is a pilot and my mother is a teacher, so they work at school.", "Lena'nın ailesini tekrarlar; soruya cevap vermez."),
        ("I get up at seven o'clock on weekdays and I go to school by bus every day.", "Hafta sonu değil hafta içi rutini."),
        ("Yes, I do. I like weekends very much because they are fun for everyone.", "Wh- sorusuna evet ile cevap; etkinlik yok.")],
  ilke="Okuduğun soruya kendi ailenle ilgili, hafta sonu etkinliği içeren cevap ver.", veri="Soru: 'What do you do with your family at the weekend?'",
  sonuc="Hafta sonu aile etkinliği bildiren cümle.", uyaran="e-posta", beceri="okuduğuna kişisel yanıt")

# 15
T("K8 Boşluk doldurma", "kolay", "R3",
  "Zeynep and her father are texting.\n\n**Which of the following completes Dad's message?**",
  "Sorry, I can't. I work until seven on Wednesdays.",
  [("Yes, of course! See you at the school at five.", "Zeynep'in 'Oh, OK. Maybe Mum can come' cevabıyla çelişir."),
   ("I'm a teacher at a big school.", "Soruya cevap değil."),
   ("I usually play chess with Grandpa.", "Davete yanıt değil.")],
  "Boşluk, sonraki mesajla (başka birinin gelmesi) uyumlu olmalı.",
  "Zeynep: 'Can you come to my school concert on Wednesday at five?' Dad: '______' Zeynep: 'Oh, OK. Maybe Mum can come.'", "Ret ve gerekçe uyar.",
  g=sohbet("zeynep", "baba", [("sol", "Dad, can you come to my school concert on Wednesday at five?"), ("sag", "______"), ("sol", "Oh, OK. Maybe Mum can come.")]),
  cizim="Zeynep ile babasının mesajlaşma ekranı; babanın mesajı boş.", uyaran="sohbet ekranı", beceri="mesajı tamamlama")

# 16
T("K3 Olumsuz kök", "kolay", "R1", kt="olumsuz",
  kok="Before reading a text called <b>My Grandparents' Hobbies</b>, Ali looks at the pictures.\n\n**Which word will Ali <u>NOT</u> probably read in the text?**",
  dogru="football",
  celd=[("garden", "Resimde sulama kabı ve saksı var."), ("chess", "Resimde satranç var."), ("radio", "Resimde radyo var.")],
  ilke="Başlık ve resimlerden metindeki sözcükleri tahmin et.", veri="Resimler: sulama kabı, saksı, satranç, radyo.",
  sonuc="Futbol resimlerde yok.",
  g=ikon_satiri(["sulama_kabi", "saksi_bitki", "satranc", "radyo"], ["", "", "", ""]),
  cizim="Dört ikon kartı: sulama kabı, saksı, satranç, radyo.", uyaran="resim", beceri="okuma öncesi tahmin")

# 17
T("K1 Öncüllü", "zor", "R4",
  "Read the comments under a blog post.\n<i>Ece:</i> I help my mum in the kitchen every Sunday. I love cooking with her.\n<i>Kerem:</i> My dad and I never cook. We always order food at the weekend.\n<i>Yusuf:</i> My grandma teaches me how to make bread. It's fun!\n\n"
  "I. Two students cook with a family member.\nII. Kerem cooks with his father every weekend.\nIII. Yusuf learns something from his grandmother.\n\n**Which of the statements above are correct?**",
  "I and III",
  [("I only", "Yusuf'un öğrenmesini atlama."), ("II and III", "'never cook' bilgisini kaçırma."), ("I, II and III", "II'yi sınamama.")],
  "Her yorumu ayrı ayrı oku ve ifadelerle karşılaştır.", "Ece ve Yusuf aile üyesiyle yemek yapar; Kerem hiç yapmaz.", "I ve III doğru.",
  g=sahne(dict(bg="ap_mutfak", kisiler=[("nine", "yan_duz", 0.25, 0.7), ("yusuf", "yan_duz", 0.8, 0.56, True)], masa=[(0.38, 0.68, 0.3)], nesneler=[("ekmek", 0.53, 0.685, 0.12)])),
  cizim="Mutfakta büyükanne ve Yusuf ekmek yapıyor.", uyaran="resim", beceri="yorumları değerlendirme")

# 18
T("K7 Sıralama", "orta", "R3",
  "The sentences of a paragraph about Mrs. Demir are mixed up.\nI. After that, she goes to the market by bus at ten.\nII. Mrs. Demir gets up at seven every day.\nIII. In the evening, she reads a book and goes to bed at eleven.\nIV. First, she has breakfast and drinks tea.\n\n**Which is the correct order?**",
  "II – IV – I – III",
  [("IV – II – I – III", "Kalkmadan kahvaltı etme."), ("II – I – IV – III", "'First' ve 'After that' sırasını bozma."), ("II – IV – III – I", "Akşamı sabahtan önce koyma.")],
  "Saatler ve 'First, After that, In the evening' sözcükleri sırayı verir.", "7.00 kalkma → kahvaltı → 10.00 market → akşam kitap.", "II – IV – I – III.",
  uyaran="metin", beceri="paragraf sırası")

# 19
T("K13 Görüş değerlendirme", "zor", "R4", kt="görüş",
  kok="Read the text.\nMy name is Elif. My mother works at a hospital at night, so she sleeps in the morning. My father and I make breakfast quietly. On weekends, my mother is free and we go to the cinema together.\n"
  "Four students commented.\n<i>Ali:</i> Elif's mother works at night.\n<i>Can:</i> Elif and her father help Elif's mother.\n<i>Ece:</i> Elif's mother makes breakfast every morning.\n<i>Emre:</i> The family goes to the cinema on weekdays.\n\n**Whose comments are correct?**",
  dogru="Ali and Can",
  celd=[("Ali and Ece", "Kahvaltıyı annenin yaptığını sanma."), ("Can and Emre", "Hafta sonunu hafta içi sanma."), ("Ali, Can and Ece", "Ece'nin yorumunu sınamama.")],
  ilke="Her yorumu metinle karşılaştır; çıkarım yapan yorumları da sına.", veri="Anne gece çalışır; Elif ve babası sessizce kahvaltı hazırlar; sinema hafta sonu.",
  sonuc="Ali ve Can doğru.",
  g=sahne(dict(bg="ap_mutfak", kisiler=[("baba", "yan_duz", 0.35, 0.72), ("elif", "yan_duz", 0.62, 0.56, True)], masa=[(0.4, 0.68, 0.32)], nesneler=[("cay_takimi", 0.55, 0.685, 0.12)])),
  cizim="Mutfakta kahvaltı hazırlayan baba ve Elif.", uyaran="resim", beceri="metni yorumlama")

# 20
T("K6 Eşleştirme", "orta", "R2",
  "Read the titles of four short texts in a family magazine.\n1. Grandpa's Garden\n2. Dad's Favourite Recipe\n3. Mum's Weekend Run\n4. My Sister's Piano Lessons\n"
  "a) sport  b) music  c) cooking  d) plants\n\n**Which of the following matches the titles with the topics correctly?**",
  "1 – d, 2 – c, 3 – a, 4 – b",
  [("1 – c, 2 – d, 3 – a, 4 – b", "Bahçe ile yemek tarifini karıştırma."), ("1 – d, 2 – c, 3 – b, 4 – a", "Koşu ile piyanoyu ters eşleme."),
   ("1 – a, 2 – c, 3 – d, 4 – b", "Garden'ı spor sanma.")],
  "Başlıktaki anahtar sözcüğü (Garden, Recipe, Run, Piano) konuyla eşle.", "Garden→plants, Recipe→cooking, Run→sport, Piano→music.",
  "1–d, 2–c, 3–a, 4–b.", uyaran="metin", beceri="başlıktan konu bulma (göz gezdirme)")

# ---------------- OYSS
O("kolay", "R3", "Read Lena's e-mail.\n\n" + MAIL,
  [("Write the jobs of Lena's parents.", "Her father is a pilot. Her mother is a teacher.", 4, "Babanın (pilot) ya da annenin (teacher) mesleğinden yalnız biri doğruysa 2 puan."),
   ("Write what Mert does after school.", "He plays basketball.", 2, None),
   ("Write who visits Lena's family on Sundays.", "her grandparents", 2, None)],
  "E-postadan meslek, etkinlik ve kişi bilgisi bulunur.",
  g=sahne(dict(bg="ap_salon", kisiler=[("ayse", "yan_oturan", 0.4, 0.55)], masa=[(0.5, 0.64, 0.35)], nesneler=[("bilgisayar", 0.66, 0.645, 0.22)])),
  cizim="E-posta okuyan Ayşe.", uyaran="e-posta", beceri="e-postadan bilgi bulma")
O("orta", "R3", "Look at the Yıldız family's weekly evening plan.",
  [("Write who plays football and on which day.", "Dad plays football on Monday.", 2, None),
   ("Write Elif's activity on Wednesday.", "She has a piano lesson.", 2, None),
   ("Write one sentence about Thursday evening.", "Everyone is at home on Thursday evening. / They are free.", 2, None)],
  "Plandan kişi, gün ve etkinlik bilgisi okunur.",
  g=program([["futbol_topu", "boya_paleti", "piyano_dik", None]], ["Monday", "Tuesday", "Wednesday", "Thursday"], ["evening"]),
  cizim="Haftalık akşam planı.", uyaran="tablo", beceri="plandan bilgi")
O("orta", "R2", "Look at the chart quickly: <b>How often do you help your family at home?</b>",
  [("Write the most common answer.", "sometimes (12 students)", 2, None),
   ("How many students never help? Write the number.", "two (2)", 2, None),
   ("How often do you help your family? Write one sentence and give an example.", "I usually help my family. I set the table every evening. (Sıklık 2 + örnek 2.)", 4, "Sıklık zarflı cümle var ama yardım örneği (set the table vb.) yoksa 2 puan.")],
  "Grafikten bilgi ve kişisel yorum.",
  g=cubuk([4, 6, 12, 2], ["supurge", "supurge", "supurge", "supurge"], ["always", "usually", "sometimes", "never"], 14, 7),
  cizim="Sıklık sütun grafiği.", uyaran="grafik", beceri="grafik okuma")
O("zor", "R4", "Read the text about Emre's family.\nEmre lives in Trabzon with his parents and his little sister, Nil. His father is a fisherman. He gets up at five o'clock and goes to the sea. His mother works at a bank. In the evenings, the family usually eats fish for dinner. Nil is four, and she loves drawing.",
  [("Write the job of Emre's father and the time he gets up.", "He is a fisherman. He gets up at five o'clock.", 4, "Meslek (fisherman) ya da kalkış saati (five o'clock) bilgisinden yalnız biri doğruysa 2 puan."),
   ("Write what the family usually eats for dinner.", "fish", 2, None),
   ("Compare your family with Emre's family. Write two sentences.", "My father is a doctor, but Emre's father is a fisherman. We usually eat soup for dinner. (Her cümle 3 puan.)", 6, "Emre'nin ailesiyle karşılaştıran (but, too vb.) yalnız bir doğru cümle varsa 3 puan.")],
  "Metinden bilgi ve kendi ailesiyle karşılaştırma.",
  g=sahne(dict(bg="ap_sahil", kisiler=[("baba", "yan_duz", 0.4, 0.7)], nesneler=[("balik_yuzen", 0.75, 0.9, 0.12, "merkez"), ("sepet", 0.6, 0.97, 0.16)])),
  cizim="Sahilde balık sepetiyle balıkçı baba.", uyaran="resim", beceri="metni kendine bağlama")
O("zor", "R4", "Read the comments under a blog post.\n<i>Ece:</i> I help my mum in the kitchen every Sunday. I love cooking with her.\n<i>Kerem:</i> My dad and I never cook. We always order food at the weekend.\n<i>Yusuf:</i> My grandma teaches me how to make bread. It's fun!",
  [("Write the names of two students who cook with a family member.", "Ece and Yusuf", 4, "Ece ya da Yusuf'tan yalnız biri yazılmışsa 2 puan; Kerem eklenmişse 0."),
   ("Write what Kerem's family does at the weekend.", "They always order food.", 2, None),
   ("Write your own comment for the blog (2 sentences).", "I make salad with my dad on Saturdays. It's great fun! (İçerik 2 + dil 2.)", 4, "Aile üyesiyle yapılan etkinlik yazılmış ama fiil uyumu hatalıysa (My dad make salad) 2 puan.")],
  "Yorumlardan bilgi ve kişisel yorum yazma.", uyaran="blog", beceri="okuduğuna tepki")
