# 5. sınıf · Theme 2 Classroom Life · Okuma (R1–R4) · 20 test + 5 OYSS
GUN5 = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

def pano(satirlar, baslik, kisi=None, W=1600, H=1000):
    """Duvar panosu: başlık + kural/metin satırları (okuma metni görselde)."""
    sp = dict(bg="ap_sinif", ham=[lambda W_, H_: K.rect(W_ * 0.2, H_ * 0.06, W_ * 0.6, H_ * 0.62, "#FFF8E1", rx=18, sw=4)])
    if kisi: sp["kisiler"] = [kisi]
    yz = [kutu(0.22, 0.08, 0.56, 0.1, baslik, kalin=True, maks=52)]
    n = len(satirlar)
    for i, t in enumerate(satirlar):
        yz.append(("kutu", 0.23, 0.19 + i * 0.47 / n, 0.54, 0.47 / n, t, False, None, 0.06, "p"))
    return sahne(sp, yz, W, H)

# 1
T("K1 Öncüllü", "orta", "R3",
  "On the first day of school, the teacher of 5/A puts the classroom rules on the board.\n\nI. Students can eat in the classroom.\nII. Students must raise their hands to speak.\nIII. Students must keep the classroom clean.\n\n**According to the rules on the board, which statements are correct?**",
  "II and III",
  [("I only", "'Don't eat' kuralını ters okuma."), ("I and II", "Yemek yasağını kaçırma."), ("III only", "El kaldırma kuralını atlama.")],
  "Her ifadeyi panodaki kural cümleleriyle karşılaştır.", "Pano: Raise your hand to speak. Don't eat in class. Keep the classroom clean. Listen to your teacher.",
  "II ve III doğru.",
  g=pano(["1. Raise your hand to speak.", "2. Don't eat in class.", "3. Keep the classroom clean.", "4. Listen to your teacher."], "OUR CLASSROOM RULES"),
  cizim="Sınıf duvarında 'OUR CLASSROOM RULES' panosu, 4 kural.", uyaran="afiş", beceri="kural metnini okuma")

# 2
T("K2 En uygun", "kolay", "R2",
  "Defne finds a page on the classroom wall. She only looks at it quickly, not at every detail.\n\n**What kind of text is Defne looking at?**",
  "a school timetable",
  [("a birthday invitation", "Gün ve ders adları davetiye değil."), ("a classroom rule", "Kural cümlesi yok."), ("a shopping list", "Eşya listesi değil.")],
  "Hızlı bakışta başlık ve tablo biçimi metnin türünü gösterir.", "Görsel: gün başlıkları ve ders ikonlu tablo.", "Metin bir ders programı.",
  g=program([["hesap_makinesi", "kitap_acik", "mikroskop", "gitar", "futbol_topu"], ["boya_paleti", "hesap_makinesi", "kitap_acik", "bilgisayar", "kure"]], GUN5, ["9:00", "10:00"]),
  cizim="2 saat × 5 gün ders programı (ikonlu).", uyaran="tablo", beceri="göz gezdirerek metin türü")

# 3
T("Tip3k Karar", "orta", "R3",
  "Mert writes a note to himself in the evening.\n<i>Mert:</i> Tomorrow I need my paints and my calculator. I don't need my football boots.\n\n**According to Mert's timetable, which day is tomorrow?**",
  "Monday",
  [("Tuesday", "Salı hesap makinesi var ama resim yok."), ("Friday", "Cuma beden eğitimi var; 'don't need football boots' ile çelişir."), ("Thursday", "Perşembe resim ve matematik yok.")],
  "Gereken eşyaları derslere çevir, programda iki dersin aynı günde olduğu günü bul.",
  "9:00/10:00 — Pzt mat/resim, Salı Türkçe/mat, Çar fen/Türkçe, Per müzik/bilgisayar, Cuma beden/sosyal.", "Resim + matematik yalnız Pazartesi.",
  g=V.tablo(["Time", "Mon", "Tue", "Wed", "Thu", "Fri"], [["9:00", "ikon:hesap_makinesi", "ikon:kitap_acik", "ikon:mikroskop", "ikon:gitar", "ikon:futbol_topu"], ["10:00", "ikon:boya_paleti", "ikon:hesap_makinesi", "ikon:kitap_acik", "ikon:bilgisayar", "ikon:kure"]], baslik="Mert's Timetable · 5/D", renk=V.YESIL, H=700),
  cizim="Mert'in ders programı: 2 saat × 5 gün, ders resimleri.", uyaran="tablo", beceri="programa göre karar")

# 4
T("K8 Boşluk doldurma", "kolay", "R3",
  "Can wants to study for the Science exam, so he sends a message to his classmate Elif.\n\n**Which reply completes Elif's message?**",
  "It's on Wednesday at ten o'clock.",
  [("It's a red pencil case.", "Nesne betimler; 'When' sorusuna cevap değil."), ("I like Science very much.", "Görüş bildirir; zaman yok."), ("It's in the school library.", "Yer bildirir; 'When' sorusuna uymaz.")],
  "'When' sorusu gün ve saatle cevaplanır.", "Can: 'When is the Science exam?' Elif: '______' Can: 'Thanks! I'll study on Tuesday.'", "Gün ve saat bildiren cümle.",
  g=sohbet("can", "elif", [("sol", "When is the Science exam?"), ("sag", "______"), ("sol", "Thanks! I'll study on Tuesday evening.")]),
  cizim="Can ile Elif'in mesajlaşma ekranı.", uyaran="sohbet ekranı", beceri="mesaj okuma")

# 5
T("K3 Olumsuz kök", "orta", "R3", kt="olumsuz",
  kok="Before school, Ayşe checks her pencil case with a list.\n\n**Which object in the pictures is <u>NOT</u> in Ayşe's list?**",
  dogru="IV",
  celd=[("I", "Kalem listede var."), ("II", "Silgi listede var."), ("III", "Cetvel listede var.")],
  ilke="Listedeki her sözcüğü resimle eşle.", veri="Liste: two pencils, an eraser, a ruler, a sharpener. Resimler: I kalem, II silgi, III cetvel, IV hesap makinesi.",
  sonuc="Hesap makinesi listede yok.",
  belge=dict(baslik="My pencil case", satirlar=[["", "two pencils"], ["", "an eraser"], ["", "a ruler"], ["", "a sharpener"]]),
  g=ikon_satiri(["kalem", "silgi_kalem", "cetvel", "hesap_makinesi"], ["I", "II", "III", "IV"]),
  cizim="4 kart: kalem, silgi, cetvel, hesap makinesi (I–IV).", uyaran="resim", beceri="listeyi resimle eşleme")

# 6
T("K6 Eşleştirme", "orta", "R3",
  "Four students write notes about their lessons for the class newspaper.\n1. \"I need my lab coat for this lesson.\"\n2. \"We sing songs in this lesson.\"\n3. \"We use computers in this lesson.\"\n4. \"We learn about maps and countries in this lesson.\"\n\n**Which matching of the notes and the pictures (I–IV) is correct?**",
  "1 – II, 2 – IV, 3 – I, 4 – III",
  [("1 – II, 2 – I, 3 – IV, 4 – III", "Müzik ile bilgisayarı karıştırma."), ("1 – III, 2 – IV, 3 – I, 4 – II", "Mikroskop ile küreyi karıştırma."),
   ("1 – I, 2 – IV, 3 – II, 4 – III", "Önlük ile bilgisayarı ters eşleme.")],
  "Her nottaki ipucu sözcüğü ders eşyasıyla eşle.", "I bilgisayar, II mikroskop, III küre, IV gitar.", "1–II, 2–IV, 3–I, 4–III.",
  g=ikon_satiri(["bilgisayar", "mikroskop", "kure", "gitar"], ["I", "II", "III", "IV"]),
  cizim="4 kart: bilgisayar, mikroskop, küre, gitar.", uyaran="resim", beceri="notu dersle eşleme")

# 7
T("K9 D/Y dizisi", "orta", "R3",
  "Defne writes an e-mail to her pen friend Lucy about her new class.\n\n1. Defne is in 5/B.\n2. Defne has Maths every day.\n3. Defne's favourite lesson is English.\n4. Defne has PE on Fridays.\n\n**According to Defne's e-mail, which shows True (T) and False (F) for the sentences in order?**",
  "T – F – T – T",
  [("T – T – T – T", "'four days a week' bilgisini kaçırma."), ("F – F – T – T", "Sınıf bilgisini kaçırma."), ("T – F – F – T", "'favourite' cümlesini yanlış okuma.")],
  "Her cümleyi e-postadaki bilgiyle karşılaştır.", "5/B; Maths four days a week; favourite English; PE on Fridays.", "T – F – T – T.",
  belge=dict(baslik="From: Defne · To: Lucy", satirlar=[["", "Hi Lucy! I'm in 5/B this year. We have Maths four days a week, but not on Wednesdays."],
             ["", "My favourite lesson is English because our teacher is very funny. We have PE on Fridays. I love it!"], ["", "Love, Defne"]]),
  uyaran="e-posta", beceri="e-postadan ayrıntı")

# 8
T("K5 Çok sütunlu", "zor", "R3",
  "Ece and Kerem write notes about the start times of their lessons.\n<i>Ece:</i> My Art lesson starts at half past ten.\n<i>Kerem:</i> My Music lesson starts at two o'clock.\n\n**Which clocks show Ece's and Kerem's lesson times?**",
  ["III", "I"],
  [(["II", "I"], "10.00 ile 10.30'u karıştırma."), (["III", "IV"], "2.00 ile 12.00'yi karıştırma."), (["I", "III"], "İki saati ters eşleme.")],
  "Akrep ve yelkovanı okuyup saatleri notlarla eşle.", "I 2.00, II 10.00, III 10.30, IV 12.00.", "Ece III, Kerem I.", sutun=["Ece", "Kerem"],
  g=saatler([(2, 0), (10, 0), (10, 30), (12, 0)], ["I", "II", "III", "IV"]),
  cizim="4 analog saat: 2.00, 10.00, 10.30, 12.00.", uyaran="resim", beceri="saat okuma")

# 9
T("K2 En uygun (grafik)", "orta", "R2", grafik=True,
  kok="Ms. Aksoy's class, 5/A, votes for their favourite lessons. Before the bell rings, Elif has only a few seconds to look at the chart.\n\n**According to the chart, which lesson is the most popular?**",
  dogru="PE",
  celd=[("Maths", "İkinci en yüksek sütunu seçme."), ("Turkish", "Sütunları karşılaştırmama."), ("Music", "En kısa sütunu seçme.")],
  ilke="Göz gezdirerek en yüksek sütunu bul.", veri="PE 11, Maths 8, Turkish 6, Music 3.", sonuc="PE.",
  g=cubuk([8, 11, 6, 3], ["hesap_makinesi", "futbol_topu", "kitap_acik", "gitar"], ["Maths", "PE", "Turkish", "Music"], 12, 6),
  cizim="İkonlu sütun grafiği: Maths 8, PE 11, Turkish 6, Music 3.", uyaran="grafik", beceri="grafiğe göz gezdirme")

# 10
T("K13 Görüş değerlendirme", "zor", "R4", kt="görüş",
  kok="The class president of 5/B writes the results of a favourite lesson survey in a table. Four students comment on the results.\n<i>Ali:</i> PE is more popular than Maths.\n<i>Zeynep:</i> Twice as many students like Turkish as Music.\n<i>Emre:</i> Music is the least popular lesson.\n<i>Ece:</i> Twenty students are in the class.\n\n**Whose comments are correct according to the table?**",
  dogru="Ali, Zeynep and Emre",
  celd=[("Ali and Emre", "6 = 2 × 3 ilişkisini görmeme."), ("Zeynep and Ece", "Toplamı (28) yanlış hesaplama."), ("Ali, Emre and Ece", "Toplamı 20 sanma.")],
  ilke="Her yorumu tablodaki sayılarla sına.", veri="Tablo: PE 11, Maths 8, Turkish 6, Music 3; toplam 28.", sonuc="Ali, Zeynep, Emre doğru; Ece yanlış.",
  g=V.tablo(["Lesson", "Number of students"], [["Maths", "8"], ["PE", "11"], ["Turkish", "6"], ["Music", "3"]], satir_ikon=["ikon:hesap_makinesi", "ikon:futbol_topu", "ikon:kitap_acik", "ikon:gitar"], baslik="5/B · Our Favourite Lessons", renk=V.TURUNCU, punto=44),
  cizim="5/B favori ders tablosu: Maths 8, PE 11, Turkish 6, Music 3 (ders resimli).", uyaran="tablo", beceri="tabloyu yorumlama")

# 11
T("K10 Hata bulma", "orta", "R3", kt="olumsuz",
  kok="Emre writes a short text about his classroom for the school website and adds a photo.\n(I) There is a board on the wall. (II) There is a globe next to the computer. (III) There is a schoolbag on the floor. (IV) There are two computers on the table.\n\n**Which sentence in Emre's text does <u>NOT</u> match the photo?**",
  dogru="IV",
  celd=[("I", "Tahta duvarda var."), ("II", "Küre bilgisayarın yanında."), ("III", "Yerde bir çanta var.")],
  ilke="Her cümleyi resimdeki nesne ve sayıyla karşılaştır.", veri="Resim: tahta, masada küre ve bilgisayar, yerde bir çanta.", sonuc="Masada iki değil bir bilgisayar var.",
  g=sahne(dict(bg="ap_sinif", masa=[(0.3, 0.68, 0.45)], nesneler=[("kure", 0.4, 0.685, 0.2), ("bilgisayar", 0.6, 0.685, 0.2), ("okul_cantasi", 0.86, 0.97, 0.26)])),
  cizim="Sınıf: duvarda tahta, masada küre ve bilgisayar, yerde bir okul çantası.", uyaran="resim", beceri="metin-resim karşılaştırma")

# 12
T("K7 Sıralama", "kolay", "R3",
  "Zeynep tells about her morning at school, but her sentences are mixed up.\na) Then, the bell rings and the first lesson starts.\nb) First, I arrive at school at eight o'clock.\nc) After the lesson, I go to the canteen at break time.\nThe pictures (I–III) show her morning.\n\n**Which order of the pictures shows Zeynep's morning?**",
  "II – III – I",
  [("I – II – III", "Resimleri verildiği sırayla alma."), ("II – I – III", "'Then' ile 'After the lesson'ı karıştırma."), ("III – II – I", "'First' sözcüğünü dikkate almama.")],
  "Sıra sözcükleri (First, Then, After) olay sırasını gösterir.", "b First (okula geliş = II), a Then (zil = III), c After the lesson (kantin = I).", "II – III – I.",
  g=panel([dict(zemin_renk=K.P["acik_gri"], arka_nesne=[("kantin_tezgah", 0.6, 0.9, 0.55)], kisiler=[("zeynep", "yan_duz", 0.2, 0.68)]), dict(bg="ap_okul_bahce", kisiler=[("zeynep", "yan_yuruyen", 0.5, 0.7)]),
           dict(bg="ap_sinif", nesneler=[("okul_zili", 0.5, 0.45, 0.35, "merkez")])], 3, 1, ["I", "II", "III"], W=1600, H=620, bant_oran=0.1),
  cizim="3 panel (karışık): I kantinde Zeynep, II okula yürüyen Zeynep, III sınıfta zil.", uyaran="resim", beceri="sıra sözcükleri")

# 13
T("K1 Öncüllü", "zor", "R3",
  "When the students of 5/C come to class, they see a notice on the classroom door.\n\nI. The Music lesson is in a different room today.\nII. The students must bring their guitars.\nIII. The lesson starts in the morning.\n\n**Which statements are correct according to the notice?**",
  "I and III",
  [("I only", "Saat bilgisini atlama."), ("II and III", "'Don't bring' olumsuzunu kaçırma."), ("I, II and III", "Gitar yasağını kaçırma.")],
  "Duyurudaki yer, eşya ve saat bilgisini ayrı ayrı sına.", "Notice: Music in Room 12 today, 11:00; don't bring your guitars.", "I ve III doğru.",
  g=sahne(dict(bg="ap_sinif", ham=[lambda W, H: K.rect(W * 0.28, H * 0.1, W * 0.44, H * 0.55, "#FFFFFF", rx=14, sw=4)]),
          [kutu(0.3, 0.12, 0.4, 0.1, "NOTICE", kalin=True, maks=52), kutu(0.3, 0.24, 0.4, 0.38, "Music lesson today:\nRoom 12, at 11:00.\nDon't bring your guitars.\nWe have new ones!", maks=64)]),
  cizim="Sınıf duvarında NOTICE: Music lesson today Room 12, 11:00; don't bring guitars.", uyaran="duyuru", beceri="duyuru okuma")

# 14
T("K2 En uygun", "zor", "R4", uzun=True,
  kok="You read this note from your friend Kerem: \"I can't find my English book. Our exam is tomorrow, and I'm very worried.\" You have two English books at home.\n\n**What is the best reply to Kerem?**",
  dogru="Don't worry, Kerem. I have two English books. I can bring one for you tomorrow morning.",
  celd=[("Our English exam is on Friday, and the Maths exam is on Monday next week.", "Bilgi verir; Kerem'in sorununa çözüm sunmaz."),
        ("I can't find my ruler, and I need it for the Maths lesson tomorrow.", "Kendi sorununu anlatır; yanıt değil."),
        ("English is my favourite lesson because our teacher is very kind and funny.", "Görüş bildirir; yardım teklifi yok.")],
  ilke="Okuduğun sorunla kendi durumunu birleştirip yardım öner.", veri="Kerem kitabını bulamıyor; sende iki kitap var.", sonuc="Kitap getirmeyi öneren yanıt.",
  uyaran="durum", beceri="okuduğuna tepki")

# 15
T("Görsel seçenek", "kolay", "R3",
  "In the English club, Ms. Kaya writes a riddle on the board.\n\"I am long and thin. I have numbers on me. You draw straight lines with me. What am I?\"\n\n**Which picture shows the answer to the riddle?**",
  "II",
  [("I", "Kalemle çizilir ama numara yok."), ("III", "Silginin numarası yok."), ("IV", "Kitapta numara var ama çizgi çizmez.")],
  "Bilmecedeki üç ipucunu birlikte kullan.", "Uzun, ince, üzerinde sayılar, düz çizgi → cetvel.", "Cevap II.",
  g=ikon_satiri(["kalem", "cetvel", "silgi_kalem", "kitap_acik"], ["I", "II", "III", "IV"], H=500),
  cizim="4 kart: kalem, cetvel, silgi, kitap.", uyaran="resim", beceri="bilmece okuma")

# 16
T("K3 Olumsuz kök", "orta", "R4", kt="olumsuz",
  kok="Ali writes a note about his Tuesdays in his English notebook.\n\n**Which of the following is <u>NOT</u> true for Ali according to his note?**",
  dogru="Ali likes the Maths lesson because the problems are easy.",
  celd=[("Ali uses a microscope in the Science lesson.", "Notta açıkça var."), ("Ali reads stories in the Turkish lesson.", "Notta var."), ("Ali has three lessons on Tuesdays in the note.", "Fen, Türkçe, Matematik: üç ders.")],
  ilke="Her ifadeyi nottaki bilgi ve duyguyla karşılaştır.", veri="Not: 'The last lesson is Maths. I don't like it because the problems are very hard.'", sonuc="Matematiği sevmiyor; ifade yanlış.",
  g=V.pano("Ali · My Tuesdays", [("mikroskop", "On Tuesdays, we have Science in the lab. I love the microscope!"), ("kitap_acik", "Then we have Turkish and we read stories."), ("hesap_makinesi", "The last lesson is Maths. I don't like it because the problems are very hard.")], mantar=False, renk=V.MAVI, punto=44),
  cizim="Ali'nin defter notu: Salı günü üç ders (fen, Türkçe, matematik) ve duyguları.", uyaran="belge", beceri="nottan duygu ve bilgi")

# 17
T("K6 Eşleştirme", "zor", "R1",
  "Before reading, the students in 5/A look at the titles of four texts and guess their pictures.\n1. \"My New Pencil Case\"\n2. \"A Day in the Science Lab\"\n3. \"Our Music Festival\"\n4. \"Football in PE\"\na) a picture of a guitar  b) a picture of a ball  c) a picture of a microscope  d) a picture of pencils\n\n**Which matching of the titles and the pictures is correct?**",
  "1 – d, 2 – c, 3 – a, 4 – b",
  [("1 – d, 2 – a, 3 – c, 4 – b", "Mikroskop ile gitarı karıştırma."), ("1 – c, 2 – d, 3 – a, 4 – b", "Kalem ile mikroskobu ters eşleme."), ("1 – b, 2 – c, 3 – a, 4 – d", "Top ile kalemi ters eşleme.")],
  "Okuma öncesi başlıktan konu ve resim tahmin et.", "Pencil case → pencils, lab → microscope, music → guitar, football → ball.", "1–d, 2–c, 3–a, 4–b.",
  uyaran="metin", beceri="okuma öncesi tahmin")

# 18
T("K8 Boşluk doldurma", "orta", "R1",
  "Ece opens her English book. Before reading the text \"Our Classroom\", she looks at its title and picture.\n\n**Which word does Ece expect to read in this text?**",
  "board",
  [("kitchen", "Sınıfta mutfak yok."), ("garden", "Resim sınıf içi."), ("bed", "Sınıfla ilgisiz.")],
  "Başlık ve resimden metindeki sözcükleri tahmin et.", "Resim: sınıf, tahta, sıralar.", "board.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("ece", "yan_oturan", 0.75, 0.58, True)], ham=[levha(0.715, 0.07, 0.265, 0.2)]), [kutu(0.72, 0.08, 0.255, 0.18, "Our Classroom", kalin=True, maks=56)]),
  cizim="'Our Classroom' başlıklı sınıf resmi, sırada Ece.", uyaran="resim", beceri="okuma öncesi tahmin")

# 19
T("K9 D/Y dizisi", "zor", "R2",
  "Yusuf's mother wants to know about his week. She looks quickly at his weekly plan on the fridge.\n1. Yusuf has a guitar lesson on Tuesday.\n2. Yusuf plays football on Thursday.\n3. Yusuf has nothing on Wednesday.\n4. Yusuf reads books on Friday.\n\n**According to Yusuf's weekly plan, which shows True (T) and False (F) for the sentences in order?**",
  "T – F – T – T",
  [("T – T – T – T", "Perşembe resim; futbol değil."), ("F – F – T – T", "Salı gitarı görmeme."), ("T – F – F – T", "Boş Çarşamba'yı görmeme.")],
  "Göz gezdirerek her günün ikonunu bul.", "Pzt futbol, Salı gitar, Çar boş, Per resim, Cuma kitap.", "T – F – T – T.",
  g=program([["futbol_topu", "gitar", None, "boya_paleti", "kitap_yigini"]], GUN5, ["after school"]),
  cizim="Haftalık plan: Pzt futbol, Salı gitar, Çar boş, Per resim, Cuma kitap.", uyaran="tablo", beceri="plana göz gezdirme")

# 20
T("K13 Görüş değerlendirme", "orta", "R4", kt="görüş",
  kok="There is a new poster on the wall of 5/B. Four students talk about it.\n<i>Can:</i> I must be at school before 8:30.\n<i>Elif:</i> I can come at 9:00 and go into the classroom.\n<i>Kerem:</i> If I'm late, I wait at the door.\n<i>Defne:</i> The poster is about being on time.\n\n**Whose comments are correct according to the poster?**",
  dogru="Can, Kerem and Defne",
  celd=[("Can and Elif", "Geç kalan öğrencinin kapıda beklediğini kaçırma."), ("Elif, Kerem and Defne", "Elif'in yorumunu kurala aykırı görmeme."), ("Kerem and Defne", "Can'ın doğru çıkarımını atlama.")],
  ilke="Afişi okuyup her yorumu kuralla sına.", veri="Afiş: Lessons start at 8:30; late students wait at the door.", sonuc="Can, Kerem, Defne doğru.",
  g=V.pano("BE ON TIME!", [("saat_duvar", "Lessons start at 8:30."), ("kapi_on", "Late students wait at the door."), ("okul_zili", "Listen for the bell!")], renk=V.KIRMIZI, punto=50),
  cizim="'BE ON TIME!' afişi: dersler 8.30'da, geç kalan kapıda bekler, zili dinle.", uyaran="afiş", beceri="afiş yorumu")

# ---------------- OYSS
O("kolay", "R3", "The students of 5/A make a rules poster for their classroom.",
  [("Write one thing you must do in the classroom.", "Raise your hand to speak. / Keep the classroom clean. / Listen to your teacher.", 2, None),
   ("Write one thing you mustn't do in the classroom.", "Don't eat in class.", 2, None),
   ("Write a new rule for your classroom.", "Don't run in the classroom. / Be quiet. (Anlamlı kural 2 + dil 1.)", 3, "Afişteki kurallardan farklı, sınıfa uygun bir kural anlamı var ama emir yapısı bozuksa (ör. 'No run class') 1 puan; afişteki kuralı aynen yazarsa 1 puan.")],
  "Kural metninden bilgi bulma ve yeni kural yazma.",
  g=V.pano("CLASS 5/A RULES", [("el_acik_on", "Raise your hand to speak."), ("sandvic", "Don't eat in class."), ("cop_kutusu_sinif", "Keep the classroom clean."), ("ogrt_k_on_duz", "Listen to your teacher.")], renk=V.YESIL, punto=48),
  cizim="5/A kural afişi: dört kural, her birinin yanında resim.", uyaran="afiş", beceri="kural okuma")
O("orta", "R3", "Defne's pen friend Lucy sends her an e-mail from England.",
  [("Write Lucy's favourite lesson.", "Art", 2, None),
   ("Write the days Lucy has PE.", "Monday and Thursday", 4, "Monday ya da Thursday'den yalnız biri yazılmışsa 2 puan."),
   ("Why does Lucy like Art? Write one sentence.", "Because she loves painting.", 2, None)],
  "E-postadan bilgi bulma.", uyaran="e-posta",
  belge=dict(baslik="From: Lucy · To: Defne", satirlar=[["", "Hi Defne! My favourite lesson is Art because I love painting."], ["", "We have PE on Mondays and Thursdays. I don't like Maths very much. Write soon! Lucy"]]))
O("orta", "R2", "Your new classmate Mia gets a copy of the class timetable. She looks quickly at it and asks you some questions.",
  [("Write the day with the Music lesson.", "Thursday", 2, None),
   ("Write the lessons on Monday.", "Maths and Art", 4, "Maths ya da Art'tan yalnız biri yazılmışsa 2 puan."),
   ("Write the time of the first lesson.", "nine o'clock (9:00)", 2, None)],
  "Programdan hızlı bilgi bulma.",
  g=V.tablo(["Day", "9:00", "10:00"], [["Monday", "Maths", "Art"], ["Tuesday", "Turkish", "Maths"], ["Wednesday", "Science", "Geography"], ["Thursday", "Music", "IT"], ["Friday", "PE", "Turkish"]], baslik="Class 5/A · Timetable", renk=V.TURUNCU, punto=40),
  cizim="5/A ders programı: 5 gün × 2 ders (9.00, 10.00), ders adları yazılı.", uyaran="tablo", beceri="programa göz gezdirme")
O("zor", "R4", "Today there is a notice on the door of the Music room.",
  [("Write the place and time of the Music lesson today.", "Room 12, at 11:00", 4, "Yalnız yer (Room 12) ya da yalnız saat (11:00) doğru ise 2 puan."),
   ("Why don't the students bring their guitars? Write one sentence.", "Because there are new guitars in the room.", 3, "'new guitars' bilgisi var ama tam cümle değilse (ör. 'new guitars') 1 puan."),
   ("Write a short notice for your class about a lesson (2 sentences).", "Art lesson is in the garden today. Bring your paints. (Bilgi 2 + yönerge 1.)", 3, "Dersin yerini/zamanını bildiren tek cümle varsa, öğrencilere bir şey getirmelerini ya da yapmalarını söyleyen ikinci cümle yoksa 1 puan.")],
  "Duyurudan bilgi ve benzer duyuru yazma.",
  g=V.pano("NOTICE · MUSIC", [("kapi_on", "Music lesson today: Room 12"), ("saat_duvar", "Time: 11:00"), ("gitar", "Don't bring your guitars. We have new ones!")], renk=V.MOR, punto=50),
  cizim="Müzik odası kapısında duyuru: Room 12, 11:00, gitar getirmeyin, yenileri var.", uyaran="duyuru", beceri="duyuru okuma ve yazma")
O("zor", "R4", "Elif writes in her diary every evening. This is her page for Wednesday.",
  [("Write two lessons Elif has on Wednesday.", "Art, English, PE (any two)", 2, None),
   ("Which lesson doesn't Elif like today? Why?", "PE, because it is very hot.", 3, "Ders (PE) doğru ama gerekçe (very hot) yoksa 1 puan; gerekçe var, ders yanlış ise puan verilmez."),
   ("Write about your school day today (2–3 sentences).", "Today we have English and Art. I like Art because I paint pictures. (İçerik 3 + dil 2.)", 5, "Bugünkü derslerden en az birini ve bir görüşünü yazmış ama 'We have / I like' yapılarında hata varsa 3 puan; yalnız ders adlarını sıralamışsa 2 puan.")],
  "Günlükten bilgi ve kendine uyarlama.",
  g=V.pano("Elif's Diary · Wednesday", [("boya_paleti", "Today we have Art in the morning. I paint a big tree!"), ("kitap_acik", "Then we have English. We learn new words."), ("futbol_topu", "The last lesson is PE. I don't like it today because it is very hot.")], mantar=False, renk=V.PEMBE, punto=44),
  cizim="Elif'in günlük sayfası: Çarşamba resim, İngilizce, beden; beden dersini sevmeme nedeni.", uyaran="belge", beceri="günlükten bilgi")
