# 5. sınıf · Theme 2 Classroom Life · Sözcük (V1) · 20 test + 5 OYSS
GUN5 = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# 1
T("Görsel seçenek", "kolay", "V1",
  "Emre goes shopping for school with his mother. His mother says: \"Let's buy a new pencil case for you.\"\n\n**Which picture shows a \"pencil case\"?**",
  "III",
  [("I", "Okul çantası; 'case' ile 'bag'i karıştırma."), ("II", "Kalem; kalemliğin içindeki nesne."), ("IV", "Kitap.")],
  "Sözcüğü nesneyle eşle.", "I çanta, II kalem, III kalemlik, IV kitap.", "III.",
  g=ikon_satiri(["okul_cantasi", "kalem", "kalemlik", "kitap_acik"], ["I", "II", "III", "IV"]),
  cizim="4 kart: okul çantası, kalem, kalemlik, kitap.", uyaran="resim", beceri="sınıf eşyası sözcüğü")

# 2
T("K6 Eşleştirme", "kolay", "V1",
  "Ms. Kaya puts four new words in the Science and Maths corner of the classroom.\n1. globe  2. calculator  3. computer  4. microscope\n\n**Which matching of the words and the pictures is correct?**",
  "1 – IV, 2 – I, 3 – III, 4 – II",
  [("1 – IV, 2 – III, 3 – I, 4 – II", "Hesap makinesi ile bilgisayarı karıştırma."), ("1 – II, 2 – I, 3 – III, 4 – IV", "Küre ile mikroskobu karıştırma."),
   ("1 – I, 2 – IV, 3 – III, 4 – II", "Küre ile hesap makinesini ters eşleme.")],
  "Her sözcüğü resimle eşle.", "I hesap makinesi, II mikroskop, III bilgisayar, IV küre.", "1–IV, 2–I, 3–III, 4–II.",
  g=ikon_satiri(["hesap_makinesi", "mikroskop", "bilgisayar", "kure"], ["I", "II", "III", "IV"]),
  cizim="4 kart: hesap makinesi, mikroskop, bilgisayar, küre.", uyaran="resim", beceri="sözcük-resim eşleme")

# 3
T("K8 Boşluk doldurma", "kolay", "V1",
  "Ali takes a photo of the teacher's desk for his English homework. He writes a sentence under it.\n\"There is a ______ on the desk.\"\n\n**Which word completes Ali's sentence about the photo?**",
  "globe",
  [("ruler", "Resimde masada cetvel yok."), ("schoolbag", "Çanta yerde."), ("guitar", "Resimde gitar yok.")],
  "Masadaki nesnenin adını bul.", "Masada küre; yerde çanta.", "globe.",
  g=sahne(dict(bg="ap_sinif", masa=[(0.32, 0.68, 0.38)], nesneler=[("kure", 0.5, 0.685, 0.24), ("okul_cantasi", 0.85, 0.97, 0.26)])),
  cizim="Öğretmen masasında küre; yerde okul çantası.", uyaran="resim", beceri="nesne sözcüğü")

# 4
T("K3 Olumsuz kök", "orta", "V1", kt="olumsuz",
  kok="Yusuf writes a list of his school subjects for his new timetable, but one word in his list is wrong.\n\n**Which word in the options is <u>NOT</u> a school subject?**",
  dogru="Wednesday",
  celd=[("Science", "Ders adı."), ("Social Studies", "Ders adı."), ("Music", "Ders adı.")],
  ilke="Sözcükleri anlam grubuna göre ayır.", veri="Science, Social Studies, Music dersler; Wednesday gün.", sonuc="Wednesday.",
  uyaran="metin", beceri="sözcük grubu")

# 5
T("K5 Çok sütunlu", "orta", "V1",
  "Elif's school bus comes at the time on Clock I, and her English lesson starts at the time on Clock II.\n\n**Which of the following shows the two times correctly?**",
  ["half past seven", "eleven o'clock"],
  [(["seven o'clock", "eleven o'clock"], "Buçuğu görmeme."), (["half past seven", "half past eleven"], "Tam saati buçuk okuma."), (["half past six", "eleven o'clock"], "Akrebin 7-8 arasında olduğunu yanlış okuma.")],
  "Akrep ve yelkovanı oku; 30'da 'half past' denir.", "I 7.30, II 11.00.", "half past seven – eleven o'clock.", sutun=["Clock I", "Clock II"],
  g=saatler([(7, 30), (11, 0)], ["I", "II"], H=620), cizim="İki saat: 7.30 ve 11.00.", uyaran="resim", beceri="saat sözcükleri")

# 6
T("K1 Öncüllü", "orta", "V1",
  "Can draws his classroom for the class newspaper and writes three sentences about it.\nI. There is a board in the classroom.\nII. There is a pencil case on the desk.\nIII. There is a computer on the desk.\n\n**Which sentences are correct about Can's drawing?**",
  "I and II",
  [("I only", "Kalemliği görmeme."), ("II and III", "Bilgisayarı yanlış görme."), ("I, II and III", "Masadaki nesneleri kontrol etmeme.")],
  "Her cümledeki nesneyi resimde ara.", "Resim: tahta, masada kalemlik ve kitap; bilgisayar yok.", "I ve II.",
  g=sahne(dict(bg="ap_sinif", masa=[(0.32, 0.68, 0.4)], nesneler=[("kalemlik", 0.45, 0.685, 0.16), ("kitap_acik", 0.6, 0.685, 0.12)])),
  cizim="Sınıf: tahta, masada kalemlik ve açık kitap.", uyaran="resim", beceri="nesne sözcükleri")

# 7
T("K2 En uygun", "kolay", "V1",
  "In the English lesson, the classroom is very noisy, and Zeynep can't hear the new word.\n\n**Which word completes Zeynep's question to the teacher?**",
  "repeat",
  [("spell", "Harf harf söyletme; duymadığı için tekrar istemeli."), ("open", "Açma eylemi."), ("borrow", "Ödünç alma.")],
  "Sınıf dili sözcüğünü işleviyle eşle.", "Zeynep: 'Sorry, I can't hear you. Can you ______, please?' → tekrar isteme.", "repeat.",
  g=V.kartlar([dict(baslik="Ms. Kaya", avatar="ogrt_k", satirlar=["Our new word is …", "(Noise! Noise!)"], renk=V.MAVI), dict(baslik="Zeynep", avatar="zeynep", satirlar=["Sorry, I can't hear you.", "**Can you ______, please?**"], renk=V.TURUNCU)], sutun=2, punto=44),
  cizim="İki konuşma kartı: öğretmen yeni sözcüğü söylüyor (gürültü), Zeynep duyamıyor ve boşluklu soru soruyor.", uyaran="resim", beceri="sınıf dili sözcüğü")

# 8
T("K7 Sıralama", "orta", "V1",
  "Defne writes the school days on cards for the class calendar, but the cards get mixed up on the board.\n\n**Starting from Monday, which is the correct order of Defne's cards?**",
  "II – IV – I – III",
  [("II – I – IV – III", "Çarşamba ile Perşembeyi karıştırma."), ("IV – II – I – III", "Salı ile Çarşambayı karıştırma."), ("II – IV – III – I", "Cuma ile Perşembeyi karıştırma.")],
  "Hafta günlerinin sırasını bil.", "Kartlar: I Thursday, II Tuesday, III Friday, IV Wednesday; Monday → Tuesday → Wednesday → Thursday → Friday.", "II – IV – I – III.",
  g=V.kartlar([dict(baslik="Card " + e, satirlar=["**" + d + "**"], renk=r) for d, e, r in (("Thursday", "I", V.MAVI), ("Tuesday", "II", V.YESIL), ("Friday", "III", V.TURUNCU), ("Wednesday", "IV", V.MOR))], sutun=4, punto=52),
  cizim="Karışık dört gün kartı: I Thursday, II Tuesday, III Friday, IV Wednesday.", uyaran="resim", beceri="gün adları")

# 9
T("K9 D/Y dizisi", "orta", "V1",
  "Kerem labels the pictures in his vocabulary notebook.\n1. I – ruler\n2. II – pencil case\n3. III – notebook\n4. IV – schoolbag\n\n**Which shows True (T) and False (F) for Kerem's labels in order?**",
  "T – T – F – T",
  [("T – T – T – T", "Kitabı defter sanma."), ("T – F – F – T", "Kalemliği tanımama."), ("F – T – F – T", "Cetveli tanımama.")],
  "Her resmi sözcükle karşılaştır.", "I cetvel, II kalemlik, III kitap, IV çanta.", "T – T – F – T.",
  g=ikon_satiri(["cetvel", "kalemlik", "kitap_yigini", "okul_cantasi"], ["I", "II", "III", "IV"]),
  cizim="4 kart: cetvel, kalemlik, kitap yığını, okul çantası.", uyaran="resim", beceri="nesne sözcükleri")

# 10
T("Tip3k Karar", "zor", "V1",
  "Ece checks her timetable in the morning and says: \"Today I need my lab coat and my paints.\"\n\n**According to Ece's timetable, which day is it today?**",
  "Wednesday",
  [("Monday", "Pazartesi fen var ama resim yok."), ("Tuesday", "Salı resim var ama fen yok."), ("Friday", "Cuma beden ve müzik.")],
  "Eşya sözcüklerini derslere çevir: lab coat → Science, paints → Art.", "Pzt fen/mat, Salı resim/Türkçe, Çar fen/resim, Per mat/bilgisayar, Cuma beden/müzik.", "Çarşamba.",
  g=program([["mikroskop", "boya_paleti", "mikroskop", "hesap_makinesi", "futbol_topu"], ["hesap_makinesi", "kitap_acik", "boya_paleti", "bilgisayar", "gitar"]], GUN5, ["1st", "2nd"]),
  cizim="2 ders × 5 gün program.", uyaran="tablo", beceri="ders-eşya sözcükleri")

# 11
T("K2 En uygun (grafik)", "orta", "V1", grafik=True,
  kok="The school counts the objects in the lost-property box and shows the numbers in a chart.\n\n**According to the chart, which word completes the sentence? \"There are more ______ than rulers in the box.\"**",
  dogru="pencils",
  celd=[("erasers", "Silgi (3) cetvelden (5) az."), ("books", "Kitap (2) az."), ("rulers", "Kendisiyle karşılaştırılamaz.")],
  ilke="Grafikte cetvelden yüksek sütunu bul.", veri="Pencils 9, rulers 5, erasers 3, books 2.", sonuc="pencils.",
  g=cubuk([9, 5, 3, 2], ["kalem", "cetvel", "silgi_kalem", "kitap_acik"], ["Pencils", "Rulers", "Erasers", "Books"], 10, 5),
  cizim="Kayıp eşya grafiği: kalem 9, cetvel 5, silgi 3, kitap 2.", uyaran="grafik", beceri="çoğul nesne sözcükleri")

# 12
T("K10 Hata bulma", "orta", "V1", kt="olumsuz",
  kok="Mia's little brother is learning English. He writes labels under four pictures, but he makes a mistake.\n\n**Which of his labels is <u>NOT</u> correct?**",
  dogru="III",
  celd=[("I", "Kalem doğru."), ("II", "Kitap doğru."), ("IV", "Çanta doğru.")],
  ilke="Her etiketi nesneyle karşılaştır.", veri="III cetvel ama etiket 'eraser'.", sonuc="III yanlış.",
  g=ikon_satiri(["kalem", "kitap_acik", "cetvel", "okul_cantasi"], ["I. pencil", "II. book", "III. eraser", "IV. schoolbag"]),
  cizim="4 kart etiketli: pencil, book, eraser (cetvel resmi), schoolbag.", uyaran="resim", beceri="nesne adı denetimi")

# 13
T("K13 Görüş değerlendirme", "zor", "V1", kt="görüş",
  kok="Ms. Kaya writes four words on the board: <b>Maths – Science – Art – PE</b>. Four students add their comments to the class board.\n\n**Whose comments on the board are correct?**",
  dogru="Ali, Defne and Elif",
  celd=[("Ali and Can", "Mikroskobu beden eğitimine bağlama."), ("Defne, Can and Elif", "Can'ın yanlışını görmeme."), ("Ali and Elif", "Defne'nin doğru yorumunu atlama.")],
  ilke="Her yorumu ders sözcükleriyle sına.", veri="Pano: Ali hepsi ders; Defne Art'ta boya; Can PE'de mikroskop (yanlış); Elif Maths'te sayılar.", sonuc="Ali, Defne, Elif doğru.",
  g=V.pano("Maths · Science · Art · PE", [("ali_on_duz", "Ali: They are all school subjects."), ("defne_on_duz", "Defne: We use paints in Art."), ("can_on_duz", "Can: We use a microscope in PE."), ("elif_on_duz", "Elif: We use numbers in Maths.")], renk=V.YESIL, punto=44),
  cizim="Sınıf panosu: başlıkta dört ders, altında dört öğrencinin portresi ve yorumu.", uyaran="belge", beceri="ders sözcükleri")

# 14
T("K2 En uygun", "zor", "V1", uzun=True,
  kok="Kerem is writing an e-mail to his pen friend in England about his classroom.\n\n**Which sentence uses the classroom words correctly?**",
  dogru="There is a big board on the wall, and our books are in our schoolbags under the desks.",
  celd=[("There is a big board in my schoolbag, and our desks are on the wall of the classroom.", "Nesnelerin yerleri mantıksız."),
        ("We write with a globe, and we look at countries on the eraser in the Social Studies lesson.", "Küre ve silgi işlevleri karışmış."),
        ("Our teacher measures the lines with a pencil case, and we draw pictures with a calculator.", "Cetvel/kalem işlevleri karışmış.")],
  ilke="Sözcükleri doğru anlam ve işlevle kullanan cümleyi seç.", veri="board → wall, books → schoolbag, schoolbag → under the desk.", sonuc="İlk tam doğru cümle.",
  uyaran="durum", beceri="sözcükleri bağlamda kullanma")

# 15
T("K6 Eşleştirme", "zor", "V1",
  "The students of 5/C make a classroom language poster. They match the phrases with their meanings.\n1. Can I come in?  2. Can I go out?  3. How do you spell it?  4. Can you repeat, please?\n"
  "a) asking to say the letters  b) asking to enter  c) asking to hear it again  d) asking to leave the room\n\n**Which matching of the phrases and the meanings is correct?**",
  "1 – b, 2 – d, 3 – a, 4 – c",
  [("1 – d, 2 – b, 3 – a, 4 – c", "Girme-çıkmayı ters eşleme."), ("1 – b, 2 – d, 3 – c, 4 – a", "Heceleme ile tekrarı karıştırma."), ("1 – b, 2 – a, 3 – d, 4 – c", "Çıkma ile hecelemeyi karıştırma.")],
  "Her kalıbın işlevini bul.", "come in → enter, go out → leave, spell → letters, repeat → again.", "1–b, 2–d, 3–a, 4–c.",
  uyaran="metin", beceri="sınıf dili kalıpları")

# 16
T("K3 Olumsuz kök", "orta", "V1", kt="olumsuz",
  kok="Defne is in the Science lab. Her friend takes a photo of her for the school website.\n\n**Which word do you <u>NOT</u> need to describe the photo?**",
  dogru="guitar",
  celd=[("microscope", "Resimde mikroskop var."), ("student", "Resimde öğrenci var."), ("table", "Resimde masa var.")],
  ilke="Resimdeki nesne sözcüklerini seç; olmayanı bul.", veri="Lab: masa, mikroskop, öğrenci.", sonuc="guitar.",
  g=sahne(dict(bg="ap_lab", masa=[(0.4, 0.66, 0.4)], kisiler=[("defne", "yan_egilmis", 0.35, 0.62)], nesneler=[("mikroskop", 0.58, 0.665, 0.24)])),
  cizim="Laboratuvarda mikroskoba eğilen Defne.", uyaran="resim", beceri="mekân sözcükleri")

# 17
T("K8 Boşluk doldurma", "orta", "V1",
  "Yusuf makes a mistake in his homework, so he sends a message to his neighbour Ece.\n\n**Which word completes Yusuf's message?**",
  "eraser",
  [("globe", "Hata silmek için kullanılmaz."), ("calculator", "Hesap için kullanılır."), ("board", "Ödünç verilebilecek bir eşya değil.")],
  "Boşluk, 'make a mistake' ile ilgili eşya olmalı.", "Yusuf: 'Can I borrow your ______? I made a mistake.'", "eraser.",
  g=sohbet("yusuf", "ece", [("sol", "Can I borrow your ______? I made a mistake in my homework."), ("sag", "Sure! Here you are.")]),
  cizim="Yusuf ile Ece'nin mesajlaşması.", uyaran="sohbet ekranı", beceri="eşya sözcüğü bağlamda")

# 18
T("K7 Sıralama", "zor", "V1",
  "Zeynep draws clocks for the important times of her school day, but she draws them in a mixed order.\n\n**Which order shows Zeynep's clocks from the earliest to the latest time?**",
  "III – I – IV – II",
  [("I – III – IV – II", "9.00 ile 8.30'u karıştırma."), ("III – IV – I – II", "10.30 ile 9.00'u karıştırma."), ("III – I – II – IV", "Akşam saatlerini karıştırma.")],
  "Saatleri oku ve sırala.", "I 9.00, II 12.30, III 8.30, IV 10.30.", "III – I – IV – II.",
  g=saatler([(9, 0), (12, 30), (8, 30), (10, 30)], ["I", "II", "III", "IV"]), cizim="4 saat: 9.00, 12.30, 8.30, 10.30.", uyaran="resim", beceri="saat sözcükleri")

# 19
T("K9 D/Y dizisi", "zor", "V1",
  "Emre writes definitions for a classroom word game.\n1. A <b>calculator</b> helps you with numbers.\n2. You read stories on a <b>ruler</b>.\n3. A <b>globe</b> shows countries.\n4. You keep pencils in a <b>pencil case</b>.\n\n**Which shows True (T) and False (F) for Emre's definitions in order?**",
  "T – F – T – T",
  [("T – T – T – T", "Cetvelin işlevini bilmeme."), ("F – F – T – T", "Hesap makinesini bilmeme."), ("T – F – F – T", "Küreyi bilmeme.")],
  "Tanımı sözcükle karşılaştır.", "Cetvel ölçmek için; hikâye kitapta okunur.", "T – F – T – T.",
  uyaran="metin", beceri="sözcük tanımı")

# 20
T("K1 Öncüllü", "zor", "V1",
  "Ayşe prepares three word groups for a vocabulary quiz.\nI. Monday – Friday – Sunday\nII. ruler – eraser – pencil\nIII. Maths – globe – Art\n\n**In which groups are all the words from the same category?**",
  "I and II",
  [("I only", "Eşya grubunu görmeme."), ("II and III", "'globe'un ders olmadığını kaçırma."), ("I, II and III", "Karışık grubu görmeme.")],
  "Her gruptaki sözcüklerin aynı kategoride olup olmadığına bak.", "I günler, II eşyalar, III dersler + globe.", "I ve II.",
  uyaran="metin", beceri="sözcük kategorisi")

# ---------------- OYSS
O("kolay", "V1", "Your little cousin wants to learn the names of school objects in English. He shows you four pictures.",
  [("Write the names of the objects I and II.", "I: ruler, II: pencil case", 4, "Yalnız 'ruler' ya da yalnız 'pencil case' doğru ise 2 puan; 'pencilcase' bitişik yazımı tam kabul edilir."),
   ("Write the names of the objects III and IV.", "III: calculator, IV: globe", 4, "Yalnız 'calculator' ya da yalnız 'globe' doğru ise 2 puan; 'calculater' gibi tek harf hatası 1 puan.")],
  "Nesne adlarını yazma.", g=ikon_satiri(["cetvel", "kalemlik", "hesap_makinesi", "kure"], ["I", "II", "III", "IV"]),
  cizim="4 kart: cetvel, kalemlik, hesap makinesi, küre.", uyaran="resim", beceri="nesne sözcükleri")
O("orta", "V1", "Mia is learning to tell the time in English. She shows you three clocks and asks you for help.",
  [("Write the time on clock I.", "It's eight o'clock.", 2, None),
   ("Write the time on clock II.", "It's half past one.", 2, None),
   ("Write the time on clock III.", "It's half past ten.", 2, None)],
  "Saatleri yazıyla söyleme.", g=saatler([(8, 0), (1, 30), (10, 30)], ["I", "II", "III"], H=560), cizim="3 saat: 8.00, 1.30, 10.30.", uyaran="resim", beceri="saat sözcükleri")
O("orta", "V1", "Can sends you a photo of his timetable. The lessons in it are shown with pictures.",
  [("Write the lessons on Tuesday.", "Music and Turkish", 4, "Music ya da Turkish'ten yalnız biri doğru ise 2 puan."),
   ("Write the day with PE.", "Friday", 2, None),
   ("Write the day with two Maths lessons.", "Thursday", 2, None)],
  "Programdaki ikonları ders adlarına çevirme.",
  g=program([["mikroskop", "gitar", "boya_paleti", "hesap_makinesi", "futbol_topu"], ["kure", "kitap_acik", "bilgisayar", "hesap_makinesi", "kitap_acik"]], GUN5, ["1st", "2nd"]),
  cizim="Can'ın programı.", uyaran="tablo", beceri="ders adları")
O("zor", "V1", "Ms. Kaya puts a CLASSROOM PHRASES poster on the wall, but one word is missing in each phrase. Complete the phrases with one word.",
  [("Can I ______ in? (You are late.)", "come", 2, None),
   ("How do you ______ it? (You want the letters.)", "spell", 2, None),
   ("Can you ______, please? (You didn't hear.)", "repeat", 2, None)],
  "Sınıf dili kalıplarını tamamlama.",
  g=V.pano("CLASSROOM PHRASES", [("kapi_on", "1. Can I ______ in? (You are late.)"), ("kitap_acik", "2. How do you ______ it? (You want the letters.)"), ("ogrt_e_on_duz", "3. Can you ______, please? (You didn't hear.)")], renk=V.TURUNCU, punto=46),
  cizim="Sınıf dili afişi: üç boşluklu kalıp ve durum ipuçları.", uyaran="afiş", beceri="sınıf dili")
O("zor", "V1", "Your pen friend from England wants to know about your classroom.",
  [("Write the names of four objects in your classroom.", "board, desk, chair, computer … (her biri 1 puan)", 4, "Sınıf nesnesi olan her doğru sözcük 1 puan; sınıfta bulunmayan (ör. bed) sözcük puan almaz."),
   ("Write two sentences about your classroom. Use 'There is' or 'There are'.", "There is a board on the wall. There are twenty desks. (Her cümle 2 puan.)", 4, "Tekil nesneyle 'There is' ya da çoğul nesneyle 'There are' doğru kullanılmış tek cümle 2 puan; iki cümle var ama birinde is/are uyumu yanlışsa 3 puan.")],
  "Sınıf sözcüklerini kendi sınıfına uygulama.", uyaran="metin", beceri="sözcük kullanımı")
