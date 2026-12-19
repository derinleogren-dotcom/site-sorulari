# 5. sınıf · Theme 4 Family Life · Dil bilgisi ve sesletim (G1, P1) · 20 test + 5 OYSS
exec(open(KOK + "/birimler/_t4ortak.py", encoding="utf-8").read())

# 1
T("K8 Boşluk doldurma", "kolay", "G1",
  "Ece visits her friend Ayşe in the morning. Ayşe shows her the living room and says:\n\"My father ______ the newspaper every morning.\"\n\n**Which word completes the sentence?**",
  "reads",
  [("read", "He/she öznesiyle -s eki unutulmuş."), ("reading", "Yardımcı fiil olmadan -ing kullanılamaz."), ("is read", "Yanlış yapı.")],
  "Geniş zamanda he/she/it öznesiyle fiil -s alır.", "'My father' = he; 'every morning' rutin.", "reads.",
  g=sahne(dict(bg="ap_salon", kisiler=[("baba", "yan_oturan", 0.4, 0.6)], nesneler=[("gazete", 0.5, 0.55, 0.16, "merkez"), ("cay_takimi", 0.75, 0.97, 0.16)])),
  cizim="Salonda gazete okuyan baba.", uyaran="resim", beceri="geniş zaman 3. tekil")

# 2
T("K2 En uygun", "kolay", "G1",
  "Elif visits Can and sees his grandmother in the living room. She asks Can a question.\n\n**Which of the following completes Can's answer?**",
  "Yes, she does.",
  [("Yes, she is.", "'Does' sorusuna 'is' ile cevap."), ("Yes, I do.", "Özne büyükanne; 'I' uyumsuz."), ("No, she doesn't.", "Resimde örgü örüyor; olumsuz cevap çelişir.")],
  "'Does she …?' sorusuna 'Yes, she does / No, she doesn't' ile cevap verilir; resim olumluyu gösterir.",
  "Elif: 'Does your grandmother knit?' Resim: örgü ören büyükanne.", "Yes, she does.",
  g=iki_balon(dict(bg="ap_salon", kisiler=[("elif", "yan_duz", 0.2, 0.56), ("can", "yan_duz", 0.45, 0.56, True), ("nine", "yan_oturan", 0.75, 0.6, True)],
                   nesneler=[("atki", 0.66, 0.6, 0.12, "merkez")]),
              "Does your grandmother knit?", "______ She makes scarves for us.", kx1=0.2, kx2=0.45),
  cizim="Salonda Elif, Can ve örgü ören büyükanne; iki balon.", uyaran="resim", beceri="does ile kısa cevap")

# 3
T("K1 Öncüllü", "orta", "G1",
  "Kerem writes three sentences about his family in his notebook.\n\n**Which of Kerem's sentences are grammatically correct?**",
  "II and III",
  [("I only", "doesn't'tan sonra fiile -s eklemeyi doğru sanma."), ("I and II", "I'deki hatayı görmeme."), ("I, II and III", "Hiçbir hatayı fark etmeme.")],
  "Olumsuz ve soru cümlesinde 'does/doesn't'tan sonra fiil yalın gelir; olumluda -s/-es alır.", "I 'doesn't works' hatalı; II 'watches' doğru; III 'Does … play' doğru.", "II ve III doğru.",
  g=V.pano("Kerem · My Family", [("anne_on_duz", "I. My mother doesn't works on Sundays."), ("emre_on_duz", "II. My brother watches TV after dinner."), ("baba_on_duz", "III. Does your father play table tennis?")], mantar=False, renk=V.MAVI, punto=46),
  cizim="Kerem'in defteri: aile üyelerinin portreleri ve I–III cümleleri.", uyaran="belge", beceri="olumsuz ve soru yapısı")

# 4
T("K3 Olumsuz kök", "orta", "G1", kt="olumsuz",
  kok="Ece makes a table about her family's everyday activities (✓ = does it every day). The rows are Mum, Dad and Grandma; the columns are cooking, cycling and reading.\n\n**According to the table, which sentence is <u>NOT</u> true?**",
  dogru="Dad doesn't ride his bike every day.",
  celd=[("Mum cooks every day.", "Tabloda anne yemek ✓."), ("Grandma doesn't ride a bike every day.", "Büyükanne bisiklet ✗; doğru."),
        ("Dad reads every day.", "Babada kitap ✓.")],
  ilke="Her cümlenin olumlu/olumsuz biçimini tablodaki işaretle karşılaştır.", veri="Mum: ✓ ✗ ✓ · Dad: ✗ ✓ ✓ · Grandma: ✓ ✗ ✓.", sonuc="Baba her gün bisiklet sürüyor; olumsuz cümle yanlış.",
  g=tablo_resim(["anne", "baba", "nine"], ["corba_kase", "bisiklet", "kitap_acik"], [["tik", "carpi", "tik"], ["carpi", "tik", "tik"], ["tik", "carpi", "tik"]]),
  cizim="Tablo: anne, baba, büyükanne × yemek, bisiklet, kitap (tik/çarpı).", uyaran="tablo", beceri="olumlu/olumsuz geniş zaman")

# 5
T("K8 Boşluk doldurma", "kolay", "G1",
  "Ali and Defne are texting about their families in the evening.\n\n**Which word completes Ali's question?**",
  "does",
  [("do", "Tekil 3. şahıs özne ile 'do' kullanılmaz."), ("is", "'get up' fiiliyle 'is' kullanılmaz."), ("are", "Tekil özne ve yanlış yardımcı.")],
  "Tekil 3. şahıs özneyle geniş zaman sorusu 'does' ile kurulur.", "'your sister' = she.", "does.",
  g=V.telefon_sohbet("Defne", [("Ali", "My sister gets up very late. What about your sister?", "20:14", "sag"), ("Ali", "What time ______ your sister get up?", "20:14", "sag"), ("Defne", "She gets up at seven. She goes to school early!", "20:16", "sol")], kisi="defne", renk=V.TURUNCU),
  cizim="Ali ile Defne'nin telefon sohbeti; Ali'nin sorusunda boşluk.", uyaran="sohbet ekranı", beceri="what time sorusu")

# 6
T("Tip3k Karar", "orta", "G1",
  "Mert's grandfather makes a weekly plan for their time together. Mert's friend asks: \"<b>When does</b> your grandfather <b>play</b> chess with you?\"\n\n**Which answer is correct and grammatically right?**",
  "He plays chess with me on Tuesdays.",
  [("He play chess with me on Tuesdays.", "Gün doğru ama -s eki eksik."), ("He plays chess with me on Thursdays.", "Dil doğru ama gün yanlış."), ("He is play chess on Tuesdays.", "Yanlış yapı.")],
  "Hem plandaki bilgiyi hem dil bilgisi doğruluğunu birlikte sına.", "Plan (with Grandpa): Pazartesi kitap, Salı satranç, Perşembe futbol.", "Doğru cevap 'He plays chess with me on Tuesdays.'",
  g=program([["kitap_acik", "satranc", None, "futbol_topu"]], ["Monday", "Tuesday", "Wednesday", "Thursday"], ["with Grandpa"]),
  cizim="Büyükbabayla haftalık plan: Pzt kitap, Salı satranç, Çar boş, Per futbol.", uyaran="tablo", beceri="when sorusuna doğru cevap")

# 7
T("K5 Çok sütunlu", "zor", "G1",
  "Zeynep is writing about her family members' daily lives. She uses two photos.\n(1) My parents ______ go to work by car. They walk.\n(2) My aunt ______ in a hospital. She is a doctor.\n\n**Which of the following completes Zeynep's sentences?**",
  ["don't", "works"],
  [(["doesn't", "works"], "Çoğul özneyle 'doesn't' kullanma."), (["don't", "work"], "She ile -s ekini unutma."), (["doesn't", "work"], "İki uyum hatası.")],
  "Çoğul özne (parents) → don't; tekil 3. şahıs (aunt) → fiil+s.", "parents = they; aunt = she.", "don't – works.",
  sutun=["(1)", "(2)"],
  g=panel([dict(bg="ap_sokak", kisiler=[("anne", "yan_yuruyen", 0.35, 0.7), ("baba", "yan_yuruyen", 0.6, 0.74)]),
           dict(bg="ap_hastane", kisiler=[("doktor", "yan_duz", 0.4, 0.74)])], 2, 1, ["(1)", "(2)"], H=560),
  cizim="2 panel: sokakta yürüyen anne-baba; hastanede doktor teyze.", uyaran="resim", beceri="özne-fiil uyumu")

# 8
T("K7 Sıralama", "orta", "G1",
  "Emre's teacher gives him four word cards for a sentence game.\n\n**Which order of the cards makes a correct sentence?**",
  "II – I – IV – III",
  [("II – IV – I – III", "Sıklık zarfını fiilden sonra koyma."), ("I – II – IV – III", "Zarfı cümle başına koyma."), ("II – IV – III – I", "Zarfı sona koyma.")],
  "Sıklık zarfı ana fiilden önce gelir: Özne + always + fiil + nesne.", "My grandmother always drinks tea.", "II – I – IV – III.",
  g=V.pano("WORD CARDS", [(None, "I.  always"), ("nine_on_duz", "II.  My grandmother"), ("cay_takimi", "III.  tea"), (None, "IV.  drinks")], renk=V.YESIL, punto=50),
  cizim="Panoda dört sözcük kartı: I always, II My grandmother, III tea, IV drinks.", uyaran="resim", beceri="sıklık zarfının yeri")

# 9
T("K2 En uygun (grafik)", "orta", "G1", grafik=True,
  kok="Ali makes a chart about how many days a week his family members cook.\n\n**According to the chart, which sentence is grammatically correct and true?**",
  dogru="Ali's mother cooks five days a week.",
  celd=[("Ali's mother cook five days a week.", "Bilgi doğru, -s eksik."), ("Ali's father cooks five days a week.", "Dil doğru, sayı yanlış (2)."),
        ("Ali's grandmother don't cook.", "Hem dil hatası hem bilgi yanlış (3 gün).")],
  ilke="Grafik bilgisini ve özne-fiil uyumunu birlikte sına.", veri="Anne 5, baba 2, büyükanne 3, Ali 1.", sonuc="Ali's mother cooks five days a week.",
  g=cubuk([5, 2, 3, 1], ["anne_on_duz", "baba_on_duz", "nine_on_duz", "ali_on_duz"], ["Mum", "Dad", "Grandma", "Ali"], 7, 7),
  cizim="Portreli sütun grafiği: anne 5, baba 2, büyükanne 3, Ali 1 (gün).", uyaran="grafik", beceri="grafikle cümle doğruluğu")

# 10
T("K13 Görüş değerlendirme", "zor", "G1", kt="görüş", grafik=True,
  kok="Ali's class writes the cooking days of Ali's family in a table. Four students write sentences about it.\n<i>Can:</i> Ali's father cooks two days a week.\n<i>Ece:</i> Ali's grandmother cook three days a week.\n<i>Emre:</i> Ali cooks only one day a week.\n<i>Zeynep:</i> Ali's mother doesn't cook on weekdays.\n\n**Whose sentences are both grammatically correct and true according to the table?**",
  dogru="Can and Emre",
  celd=[("Can and Ece", "Ece'nin -s hatasını görmeme."), ("Emre and Zeynep", "Zeynep'in cümlesini grafikle sınamama (5 gün)."), ("Can, Ece and Emre", "Dil hatasını önemsememe.")],
  ilke="Her cümleyi hem dil bilgisi hem grafik açısından sına.", veri="Baba 2, büyükanne 3, Ali 1, anne 5.", sonuc="Can ve Emre doğru.",
  g=V.tablo(["Family member", "Cooking days a week"], [["Mum", "5"], ["Dad", "2"], ["Grandma", "3"], ["Ali", "1"]], satir_ikon=["anne", "baba", "nine", "ali"], baslik="Who cooks in Ali's family?", renk=V.TURUNCU, punto=44),
  cizim="Tablo: anne 5, baba 2, büyükanne 3, Ali 1 gün yemek yapıyor (portreli).", uyaran="tablo", beceri="dil bilgisi ve grafik")

# 11
T("K6 Eşleştirme", "zor", "P1",
  "Ms. Kaya teaches the three sounds of the final -s in verbs.\n/s/ like in <i>works</i>   /z/ like in <i>plays</i>   /ɪz/ like in <i>watches</i>\n1. cooks  2. goes  3. washes  4. reads\n\n**Which matching of the verbs and the sounds is correct?**",
  "1 – /s/, 2 – /z/, 3 – /ɪz/, 4 – /z/",
  [("1 – /z/, 2 – /z/, 3 – /ɪz/, 4 – /s/", "cooks ile reads seslerini ters eşleme."),
   ("1 – /s/, 2 – /ɪz/, 3 – /ɪz/, 4 – /z/", "goes'u fazladan heceli sanma."),
   ("1 – /s/, 2 – /z/, 3 – /s/, 4 – /z/", "washes'taki /ɪz/ hecesini görmeme.")],
  "Sessiz (k, p, t) sonrası /s/; sesli ve ötümlü sonrası /z/; sh, ch, s, x sonrası /ɪz/.", "cook-k, go-o, wash-sh, read-d.", "1 /s/, 2 /z/, 3 /ɪz/, 4 /z/.",
  uyaran="metin", beceri="-s ekinin sesletimi")

# 12
T("K9 D/Y dizisi", "orta", "P1",
  "Defne marks the stress on four family words in her notebook (the <b>BIG</b> letters show the stressed part).\n1. GRANDmother\n2. faMIly\n3. COUsin\n4. BROther\n\n**Which shows True (T) and False (F) for Defne's stress marks in order?**",
  "T – F – T – T",
  [("T – T – T – T", "'family' vurgusunu ikinci hecede sanma."), ("F – F – T – T", "'grandmother'da vurgunun ilk hecede olduğunu görmeme."), ("T – F – F – T", "'cousin' vurgusunu bilmeme.")],
  "Bu sözcüklerin hepsinde vurgu ilk hecededir: GRANDmother, FAmily, COUsin, BROther.", "2'de vurgu yanlış gösterilmiş.", "T – F – T – T.",
  uyaran="metin", beceri="sözcük vurgusu")

# 13
T("K10 Hata bulma", "orta", "G1", kt="olumsuz",
  kok="Yusuf writes about his musical family in his notebook. One of the numbered verbs has a mistake.\n\n**Which numbered verb has a mistake?**",
  dogru="III",
  celd=[("I", "brother = he → plays doğru."), ("II", "he → practises doğru."), ("IV", "sister = she → sings doğru.")],
  ilke="Her fiili öznesiyle (tekil/çoğul) karşılaştır.", veri="My parents (they) loves → love olmalı.", sonuc="III hatalı.",
  g=V.pano("Yusuf · My Musical Family", [("gitar", "My brother (I) plays the guitar."), ("saat_duvar", "He (II) practises every evening."), ("anne_on_duz", "My parents (III) loves his music."), ("elif_on_duz", "My little sister (IV) sings with him.")], mantar=False, renk=V.MOR, punto=46),
  cizim="Yusuf'un defter sayfası: (I)–(IV) numaralı fiiller; (III) özne-fiil uyumu hatalı.", uyaran="belge", beceri="özne-fiil uyumu")

# 14
T("K2 En uygun", "zor", "G1", uzun=True,
  kok="Ece writes about her aunt for the school blog.\n\n**Which paragraph is grammatically correct?**",
  dogru="My aunt lives in İzmir. She works at a bank, and she usually goes swimming after work.",
  celd=[("My aunt live in İzmir. She works at a bank, and she usually go swimming after work.", "Üç fiilden ikisinde -s eksik."),
        ("My aunt lives in İzmir. She don't work at a bank, and she goes usually swimming after work.", "'don't' ve zarfın yeri hatalı."),
        ("My aunt is lives in İzmir. She is works at a bank, and she swimming usually after work.", "'is + fiil' ve eksik fiil hatası.")],
  ilke="Her cümlede özne-fiil uyumu, olumsuz yapı ve sıklık zarfının yerini kontrol et.", veri="Tekil özne + fiil-s; zarf fiilden önce.", sonuc="İlk paragraf hatasız.",
  uyaran="metin", beceri="paragrafta dil bilgisi")

# 15
T("K8 Boşluk doldurma", "kolay", "G1",
  "Kerem and his cousin are texting.\n\n**Which of the following completes the message?**",
  "doesn't",
  [("don't", "Tekil özne (my mum) ile 'don't' olmaz."), ("isn't", "'drink' fiiliyle kullanılmaz."), ("not", "Yardımcı fiil eksik.")],
  "Tekil 3. şahısla olumsuz geniş zaman 'doesn't + fiil'.", "'My mum ______ drink coffee.'", "doesn't.",
  g=sohbet("ece", "kerem", [("sol", "Does your mum like coffee?"), ("sag", "No. My mum ______ drink coffee. She always drinks tea."), ("sol", "My mum loves tea too!")]),
  cizim="Kerem ile kuzeninin mesajlaşma ekranı.", uyaran="sohbet ekranı", beceri="doesn't kullanımı")

# 16
T("K3 Olumsuz kök", "kolay", "P1", kt="olumsuz",
  kok="In a sound game, Ms. Kaya says the word <b>mum</b> /mʌm/ and puts a poster with four words on the board.\n\n**Which word on the poster does <u>NOT</u> have the same vowel sound as 'mum'?**",
  dogru="home",
  celd=[("son", "/sʌn/: aynı /ʌ/ sesi; yazımı 'o' olduğu için yanılma."), ("brother", "/ˈbrʌðə/: aynı /ʌ/ sesi."), ("cousin", "/ˈkʌzn/: aynı /ʌ/ sesi; 'ou' yazımına aldanma.")],
  ilke="Yazıma değil sese bak: mum, son, brother, cousin aynı /ʌ/ sesini taşır.", veri="home /həʊm/ farklı ünlü.", sonuc="home farklıdır.",
  g=V.pano("SOUND HUNT · mum /mʌm/", [("can_on_duz", "son"), ("emre_on_duz", "brother"), ("ece_on_duz", "cousin"), ("mustakil_ev", "home")], renk=V.PEMBE, punto=52),
  cizim="Ses avı afişi: başlıkta mum /mʌm/; son, brother, cousin, home sözcükleri resimli.", uyaran="afiş", beceri="ünlü sesi ayırt etme")

# 17
T("K1 Öncüllü", "zor", "P1",
  "Ece and Yusuf practise questions for a family interview. They mark the intonation on a card (↗ rising, ↘ falling).\n\n**Which questions on the card have the correct intonation?**",
  "I and II",
  [("I only", "Wh- sorusunda düşen tonlamayı doğru saymama."), ("II and III", "Evet/hayır sorusunda düşen tonlamayı doğru sanma."), ("I, II and III", "III'ü sınamama.")],
  "Evet/hayır soruları yükselen (↗), wh- soruları düşen (↘) tonlamayla söylenir.", "I yes/no ↗ doğru; II wh- ↘ doğru; III yes/no ↘ yanlış.", "I ve II doğru.",
  g=V.pano("Interview Questions · Intonation", [("ece_on_duz", "I. Does your father cook?  ↗"), ("yusuf_on_duz", "II. What does your mother do?  ↘"), ("ece_on_duz", "III. Do you have a brother?  ↘")], mantar=False, renk=V.TURUNCU, punto=48),
  cizim="Görüşme soruları kartı: üç soru ve tonlama okları.", uyaran="belge", beceri="soru tonlaması")

# 18
T("K7 Sıralama", "orta", "G1",
  "Can wants to ask his friend about his grandparents. He has four word cards.\n\n**Which order of Can's cards makes a correct question?**",
  "II – IV – I – III",
  [("II – I – IV – III", "Yardımcı fiili özneden sonra koyma."), ("IV – II – I – III", "Soru sözcüğünü ikinci sıraya koyma."), ("II – IV – III – I", "Fiili özneden önce koyma.")],
  "Wh- + do/does + özne + fiil.", "Where do your grandparents live?", "II – IV – I – III.",
  g=V.kartlar([dict(baslik=e, satirlar=["**" + w + "**"], renk=V.YESIL) for e, w in (("I", "your grandparents"), ("II", "Where"), ("III", "live"), ("IV", "do"))], sutun=2, W=1400, punto=50),
  cizim="2×2 sözcük kartı: I your grandparents, II Where, III live, IV do.", uyaran="resim", beceri="wh- soru yapısı")

# 19
T("K13 Görüş değerlendirme", "zor", "G1", kt="görüş",
  kok="Can's mother is cooking in the kitchen. Four students write sentences about her photo.\n<i>Ali:</i> She is cooking now.\n<i>Can:</i> She cooks soup.\n<i>Ece:</i> She doesn't cooks in the kitchen.\n<i>Emre:</i> She don't wear glasses.\n\n**Whose sentences are grammatically correct?**",
  dogru="Ali and Can",
  celd=[("Ali and Ece", "'doesn't cooks' hatasını görmeme."), ("Can and Emre", "'She don't' hatasını görmeme."), ("Ali, Can and Ece", "Ece'nin cümlesini sınamama.")],
  ilke="Her cümlenin yardımcı fiilini ve fiil biçimini kontrol et.", veri="doesn't + yalın fiil; she + doesn't.", sonuc="Ali ve Can doğru.",
  g=sahne(dict(bg="ap_mutfak", kisiler=[("anne", "yan_duz", 0.4, 0.72), ("can", "yan_duz", 0.72, 0.56, True)], masa=[(0.5, 0.66, 0.15)], nesneler=[("corba_kase", 0.575, 0.665, 0.1)])),
  cizim="Mutfakta çorba yapan anne ve Can.", uyaran="resim", beceri="dil bilgisi doğruluğu")

# 20
T("K6 Eşleştirme", "orta", "G1",
  "Zeynep interviews her friend about his family, but the questions and the answers are mixed up.\n1. Does your sister play the piano?\n2. What time does your dad come home?\n3. Do your grandparents live with you?\n4. Who cooks dinner in your family?\n"
  "a) At six o'clock.  b) My mum does.  c) No, they don't.  d) Yes, she does.\n\n**Which matching of the questions and the answers is correct?**",
  "1 – d, 2 – a, 3 – c, 4 – b",
  [("1 – c, 2 – a, 3 – d, 4 – b", "Tekil/çoğul kısa cevapları karıştırma."), ("1 – d, 2 – b, 3 – c, 4 – a", "Saat ile kişi cevabını karıştırma."),
   ("1 – b, 2 – a, 3 – c, 4 – d", "'Who' sorusunu evet/hayırla eşleme.")],
  "Soru sözcüğü ve özneye uygun kısa cevabı bul.", "Does she → Yes, she does; What time → saat; Do they → No, they don't; Who → My mum does.",
  "1–d, 2–a, 3–c, 4–b.", uyaran="metin", beceri="soru-cevap uyumu")

# ---------------- OYSS
O("kolay", "G1", "Ece's table shows her family's everyday activities (✓ = does it every day). Write sentences about Ece's family.",
  [("Write what Mum does every day. Use the verb in the correct form.", "Mum cooks every day.", 2, None),
   ("Write what Grandma doesn't do every day.", "Grandma doesn't ride a bike every day.", 3, "Bisiklet bilgisi doğru ama 'don't ride' ya da 'doesn't rides' gibi yapı hatası varsa 1 puan."),
   ("Write a question about Dad and its short answer.", "Does Dad read every day? Yes, he does.", 3, "'Does Dad … ?' sorusu doğru ama kısa cevap (Yes, he does) eksik/hatalıysa ya da kısa cevap doğru ama soru 'Do Dad …' gibi hatalıysa 1 puan.")],
  "Tablodan olumlu, olumsuz ve soru cümleleri.",
  g=V.tablo(["", "cook", "ride a bike", "read"], [["Mum", "✓", "✗", "✓"], ["Dad", "✗", "✓", "✓"], ["Grandma", "✓", "✗", "✓"]], satir_ikon=["anne", "baba", "nine"], baslik="Ece's Family · Every Day", renk=V.YESIL, punto=42),
  cizim="Ece'nin aile tablosu: anne/baba/büyükanne × yemek, bisiklet, okuma (✓/✗).", uyaran="tablo", beceri="geniş zaman cümleleri")
O("orta", "G1", "Mert's grandfather makes a weekly plan for their time together. Answer the questions about it.",
  [("Answer: When does Mert's grandfather play chess with him?", "He plays chess with him on Tuesdays.", 3, "'on Tuesdays' doğru ama fiil 'play' (-s eksik) yazılmışsa 1 puan."),
   ("Answer: Does Mert play football on Wednesdays?", "No, he doesn't. (He plays football on Thursdays.)", 3, "'No' bilgisi doğru ama kısa cevap 'No, he don't' / 'No, he isn't' gibi hatalıysa 1 puan."),
   ("Write one question about the plan with 'What' or 'When'.", "What does Mert do on Thursdays? / When does Mert play football?", 2, "Plana uygun soru kurulmuş ama 'does' eksik (When Mert plays …?) ise 1 puan.")],
  "Plandan soru-cevap.",
  g=V.tablo(["Day", "With Grandpa"], [["Monday", "ikon:kitap_acik"], ["Tuesday", "ikon:satranc"], ["Wednesday", "—"], ["Thursday", "ikon:futbol_topu"]], satir_ikon=None, baslik="Mert & Grandpa · Our Week", renk=V.MAVI, punto=42),
  cizim="Mert ve dedesinin haftası: Pzt kitap, Salı satranç, Çar boş, Per futbol.", uyaran="tablo", beceri="soru-cevap")
O("orta", "P1", "Ms. Kaya writes six verbs on the board: <b>cooks – plays – watches – reads – washes – helps</b>",
  [("Write the verbs that end with an /ɪz/ sound.", "watches, washes", 2, "'watches' ya da 'washes'tan yalnız biri yazılmışsa 1 puan."),
   ("Write the verbs that end with an /s/ sound.", "cooks, helps", 2, "'cooks' ya da 'helps'ten yalnız biri yazılmışsa 1 puan."),
   ("Write the verbs that end with a /z/ sound.", "plays, reads", 2, "'plays' ya da 'reads'ten yalnız biri yazılmışsa 1 puan.")],
  "-s ekinin üç sesletimine göre sınıflandırma.", uyaran="sözcük kutusu", beceri="-s sesletimi")
O("zor", "G1", "Ali's chart shows how many days a week his family members cook.",
  [("Write a sentence about Mum.", "Ali's mum cooks five days a week.", 2, None),
   ("Write a negative sentence about Dad. Use 'doesn't'.", "Ali's dad doesn't cook every day. / He doesn't cook five days a week.", 3, "Babanın 2 gün pişirdiği bilgisine uygun ama 'don't cook' / 'doesn't cooks' yazılmışsa 1 puan."),
   ("Write two sentences about who cooks in your family and how often.", "My mother usually cooks dinner. My father cooks on Sundays. (Her cümle 2 puan.)", 4, "Kim pişirdiği ve ne sıklıkla (usually, on Sundays) bilgisini içeren yalnız bir doğru cümle varsa 2 puan.")],
  "Grafikten cümle ve kişisel bilgi.",
  g=V.grafik(["Mum", "Dad", "Grandma", "Ali"], [5, 2, 3, 1], 7, 1, baslik="How many days a week do they cook?", ikonlar=["anne_on_duz", "baba_on_duz", "nine_on_duz", "ali_on_duz"], eksen="days"),
  cizim="Sütun grafiği: anne 5, baba 2, büyükanne 3, Ali 1 gün.", uyaran="grafik", beceri="geniş zaman ve olumsuz")
O("zor", "G1", "Yusuf sends an e-mail to his pen friend, but it has some mistakes. Find and correct them.",
  [("Write the first sentence correctly.", "My brother plays the guitar.", 2, None),
   ("Write the second and third sentences correctly.", "He practises every evening. My parents love his music.", 4, "'practises' ya da 'love' düzeltmesinden yalnız biri doğruysa 2 puan."),
   ("Write one sentence about your sibling or cousin with a frequency word.", "My cousin always helps her mother.", 2, None)],
  "Özne-fiil uyumu hatalarını düzeltme.",
  g=V.eposta("Yusuf", "Mia", "My brother", ["Hi Mia!", "My brother play the guitar.", "He practise every evening.", "My parents loves his music.", "Write soon! Yusuf"], ikonlar=("gitar",)),
  cizim="Yusuf'un e-postası: üç özne-fiil uyumu hatası.", uyaran="e-posta", beceri="hata düzeltme")
