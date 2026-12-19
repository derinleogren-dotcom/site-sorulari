from kit6 import *

# 1
Q("G1", "K8 Boşluk doldurma", "kolay",
  'Kerem\'s evening routine is on a strip with times.\n\n"Kerem ______ his homework ______ dinner every day."\n\n**Which words complete the sentence about the strip?**',
  'does – after',
  [('do – after', 'Kerem 3. tekil; does olmalı.'),
      ('does – before', 'Şeritte ödev akşam yemeğinden sonra.'),
      ('is do – before', 'Yapı yanlış; sıra da yanlış.')],
  'Önce şeritten sıra (yemek 7.00, ödev 8.00), sonra 3. tekil özne için does seçilir.', 'Şerit: 7.00 dinner → 8.00 homework → 9.30 bed.', 'does – after.',
  g=SERIT([((7, 0), "corba_kase", "dinner"), ((8, 0), "kerem:yan_oturan", "homework"), ((9, 30), "yatak_yan", "bed")], baslik="Kerem's Evening", H=760),
  tarif="Kerem'in akşamı: 7.00 yemek, 8.00 ödev, 9.30 yatak.", beceri="3. tekil geniş zaman",
  surum=2,
  uyaran='grafik')
# 2
Q("G1", "K2 Soru kalıbı", "orta",
  "Ece is texting her friend Ayşe about studying English.\n\n**Which words complete Ece's question on the screen?**",
  "How often",
  [("What time", "Cevap saat değil."),
   ("Where", "Cevap yer değil."),
   ("How many", "Sayılabilir nesne sorusu.")],
  "Sıklık cevabı How often ile sorulur.", "Ekran: '____ do you study English?' / 'Three times a week.'", "How often.",
  g=SOHBET("ece", "ayse", [("sol", "______ do you study English?"), ("sag", "Three times a week.")]), tarif="Ece-Ayşe mesajı.", beceri="How often",
  surum=2)
# 3
Q("G1", "K8 Tarih", "orta",
  'Ms Kaya marks the important days of December on the class calendar.\n\n**Which sentence about the calendar is correct?**',
  "The exam is on the 3rd of December.",
  [('The Maths exam is in the 3rd of December.', "Gün ve tarih ile 'on' kullanılır."),
      ('The Maths exam is at the 3rd of December.', "Tarih için 'at' değil 'on'."),
      ('The Maths exam is on the 13th of December.', "Takvimde sınav 3 Aralık; 13'ünde başka etkinlik var.")],
  "Tarih: on the + sıra sayısı + of + ay.", 'Takvim: 3 Aralık Maths exam; 13 Aralık chess club.', "Doğru biçim.",
  g=TAKVIM_AY("DECEMBER · 6C", 1, 31, {3: ("hesap_makinesi", "Maths exam", "#FDE2E4"), 13: ("satranc", "Chess club", None), 24: ("mikroskop", "Science fair", None)}), uyaran='tablo', tarif='6C Aralık takvimi: 3 Matematik sınavı, 13 satranç, 24 bilim fuarı.', beceri="tarih yapısı",
  surum=2)
# 4
Q("G1", "K8 Tablo → cümle", "orta",
  'The class reading chart shows how many days three students read last week.\n\n**According to the chart, which sentence is correct?**',
  "Yusuf reads every day, but Ece reads twice a week.",
  [("Yusuf reads twice a week.", "Yusuf her gün."),
   ("Ece reads every day.", "Ece 2 gün."),
   ("Kerem never reads.", "Kerem 3 gün okuyor.")],
  "Tablodaki tikler sıklık ifadesine çevrilir.", "Yusuf 7, Ece 2, Kerem 3.", "Yusuf her gün, Ece haftada iki.",
  g=TABLO(["", "M", "T", "W", "T", "F", "S", "S"], [["Yusuf"] + ["@tik"] * 7, ["Ece", "@tik", "", "", "@tik", "", "", ""], ["Kerem", "", "@tik", "", "@tik", "", "@tik", ""]],
          ikon_sutun=["yusuf_on_duz", "ece_on_duz", "kerem_on_duz"], punto=34), uyaran="tablo", uzun=True, tarif="Okuma sıklığı tablosu.", beceri="sıklık ifadeleri",
  surum=2)
# 5
Q("G1", "K2 Emir kipi", "kolay",
  'There is a safety sign on the door of the science lab.\n\n**Which instruction matches the sign?**',
  "Wear your goggles.",
  [("Don't wear your goggles.", "İşaret izin/zorunluluk."),
   ("Eat your lunch here.", "İlgisiz."),
   ("Run in the lab.", "İlgisiz.")],
  "Sınıf/lab talimatı emir kipiyle.", "Yeşil işarette gözlük.", "Wear your goggles.",
  g=SC(dict(bg="ap_lab", ham=[lambda W, H: K.izin_isareti(0.5 * W, 0.35 * H, 0.18 * H, "koruyucu_gozluk")])), tarif="Lab'da gözlük işareti.", beceri="emir kipi",
  surum=2)
# 6
Q("P1", "K8 Vurgu", "orta",
  'In the pronunciation lesson, the class uses stress cards: BIG shows the stressed syllable. The cards for 13 and 30 are ready, but the cards for 15 and 50 are empty.\n\n**Where is the stress in "fifteen" and "fifty"?**',
  "fifTEEN – FIFty",
  [("FIFteen – fifTY", "Ters."),
   ("fifTEEN – fifTY", "-ty vurgusuz."),
   ("FIFteen – FIFty", "-teen vurgulu.")],
  "-teen sayılarında vurgu sonda, -ty sayılarında başta.", 'Kartlar: thir-teen (small – BIG), thir-ty (BIG – small); fifteen ve fifty boş.', "fifTEEN, FIFty.",
  g=TABLO(["Number", "Word", "Stress card"], [["13", "thir – teen", "small – BIG"], ["30", "thir – ty", "BIG – small"], ["15", "fif – teen", "? – ?"], ["50", "fif – ty", "? – ?"]], renk="#FFF3C4", punto=46),
  tarif='Vurgu kartları: 13 ve 30 dolu (küçük/büyük daire), 15 ve 50 boş.', beceri="sayı vurgusu",
  surum=2,
  uyaran='tablo')
# 7
Q("G1", "K2 Olumsuz", "orta",
  "Defne is writing about her brother's weekend for her English homework.\n\n**Which sentence in her homework is correct?**",
  "My brother doesn't study on Sundays.",
  [("My brother don't study on Sundays.", "3. tekil doesn't."),
   ("My brother doesn't studies on Sundays.", "doesn't + yalın."),
   ("My brother not study on Sundays.", "Yardımcı fiil eksik.")],
  "Olumsuz geniş zaman.", "he → doesn't + V.", "doesn't study.",
  uyaran="metin", beceri="olumsuz geniş zaman",
  surum=2)
# 8
Q("G1", "K8 Boşluk doldurma", "orta",
  'Class 6D has an information card on the classroom door.\n\n**Which sentence about Class 6D is correct?**',
  'There are thirty students and there is one teacher in 6D.',
  [('There is thirty students and there are one teacher in 6D.', 'Çoğul öznede are, tekil öznede is.'),
      ('There are thirteen students and there is one teacher in 6D.', 'Kartta 30 (thirty) öğrenci var.'),
      ('There are thirty students and there are three boards in 6D.', 'Kartta bir tahta var.')],
  'Kartın verisi ve there is/are uyumu birlikte kontrol edilir.', 'Kart: Students 30, Teacher 1, Board 1, Windows 3.', 'are thirty students – is one teacher.',
  g=KARTLAR([("defne", "Class 6D", [("Students:", "30"), ("Teacher:", "1 (Ms Kaya)"), ("Board:", "1"), ("Windows:", "3")], "okul")], su=1, W=900, H=760, punto=40), tarif='6D sınıf kartı: 30 öğrenci, 1 öğretmen, 1 tahta, 3 pencere.', beceri="there is/are",
  surum=2,
  uzun=True,
  uyaran='belge')
# 9
Q("G1", "K1 Öncüllü", "zor",
  "Ayşe prepares a weekly study plan before the exams.\n\n**I.** Ayşe studies Maths on Mondays.\n**II.** Ayşe doesn't study on Fridays.\n**III.** Ayşe studies Science twice a week.\n\n**According to Ayşe's plan, which of the sentences are correct?**",
  "I and II",
  [("Only I", "II de doğru."),
   ("I and III", "Fen bir kez."),
   ("I, II and III", "III yanlış.")],
  "Plan bilgisi cümlelerle karşılaştırılır.", "Mon Maths, Tue English, Wed Science, Thu Maths, Fri –.", "I ve II.",
  g=TABLO(["Mon", "Tue", "Wed", "Thu", "Fri"], [["!hesap_makinesi", "!kitap_acik", "!mikroskop", "!hesap_makinesi", "–"]], punto=40), uyaran="tablo", tarif="Ayşe'nin planı.", beceri="geniş zaman",
  surum=2)
# 10
Q("P1", "K5 Ses", "zor",
  'Kerem is reading four words aloud in the pronunciation lesson.\n\n**In which word is "th" pronounced differently?**',
  "this",
  [("third", "/θ/."),
   ("thirty", "/θ/."),
   ("fourth", "/θ/.")],
  "th iki sesle okunur: /θ/ ve /ð/.", "this /ð/.", "this.",
  uyaran="metin", beceri="th sesi",
  surum=2)
# 11
Q("G1", "K2 Soru kalıbı", "orta",
  'The teacher wants to learn about Kerem\'s reading habit, so she asks him a question in the library.\n\nTeacher: "______ pages do you read every day?"\nKerem: "About twenty."\n\n**Which words complete the teacher\'s question?**',
  "How many",
  [("How much", "Sayılamayan."),
   ("How often", "Sıklık."),
   ("What time", "Saat.")],
  "Sayılabilir çoğul: How many.", "pages, About twenty.", "How many.",
  g=SC(dict(bg="ap_kutuphane", kisiler=[("ogrt_e", "yan_duz", 0.7, 0.7, True), ("kerem", "yan_duz", 0.3, 0.55)], nesneler=[("kitap_yigini", 0.5, 0.97, 0.15)], balon=[(0.5, 0.03, 0.45, 0.2, 0.68, 0.3)]),
       [balon(0.5, 0.03, 0.45, 0.2, "______ pages do you read every day?")]), tarif="Öğretmen Kerem'e soruyor.", beceri="How many",
  surum=2)
# 12
Q("G1", "Grafikli", "zor",
  'Four students wrote down how many hours they study in a week, and the results are in a graph.\n\n**Which sentence about the graph is correct?**',
  "Ali studies more hours than Can.",
  [("Can studies the most.", "Elif en çok."),
   ("Defne studies more than Elif.", "3 < 8."),
   ("Ali and Defne study the same hours.", "6 ≠ 3.")],
  "Grafik değerleri karşılaştırılır.", "Ali 6, Can 4, Elif 8, Defne 3.", "Ali > Can.",
  g=CUBUK([6, 4, 8, 3], ["ali_on_duz", "can_on_duz", "elif_on_duz", "defne_on_duz"], 10, 5, adlar=["Ali", "Can", "Elif", "Defne"], baslik="Study hours a week"), uyaran="grafik", tarif="Haftalık çalışma saatleri grafiği.", beceri="karşılaştırma",
  surum=2)
# 13
Q("G1", "K7 Sıralama", "orta",
  "Ece's sentence is on word cards, but the cards are mixed:\n\nusually / at / Ece / gets up / seven\n\n**Which is the correct order of the cards?**",
  "Ece usually gets up at seven.",
  [("Ece gets up usually at seven.", "Sıklık zarfı fiilden önce."),
   ("Usually Ece at seven gets up.", "Sıra hatalı."),
   ("Ece at seven usually gets up.", "Sıra hatalı.")],
  "Özne + sıklık zarfı + fiil + zaman.", "usually fiilden önce.", "Doğru dizim.",
  uyaran="metin", beceri="sözcük dizimi",
  surum=2)
# 14
Q("P1", "K8 Hece", "orta",
  'Yusuf claps for each syllable when he says a word in class.\n\n**For which word does Yusuf clap four times?**',
  "dictionary",
  [("homework", "2."),
   ("timetable", "3."),
   ("lesson", "2.")],
  "Hece sayma.", "dic-tion-a-ry.", "dictionary.",
  uyaran="metin", beceri="hece",
  surum=2)
# 15
Q("G1", "K4 Doğru cümle", "orta",
  'Students in 6A write sentences about their timetables, but one sentence has a mistake.\n\n**Which sentence is <u>NOT</u> correct?**',
  "We has English on Tuesdays.",
  [("She has Art on Fridays.", "Doğru."),
   ("They have Maths every day.", "Doğru."),
   ("I have Music on Wednesdays.", "Doğru.")],
  "have/has özne uyumu.", "we → have.", "We has yanlış.",
  kt="olumsuz", uyaran="metin", beceri="have/has",
  surum=2)
# 16
Q("G1", "K8 Boşluk doldurma", "zor",
  'Kerem writes about his mornings. His family\'s morning times are on the strip.\n\n"I ______ (get up) at seven. My sister ______ (get up) ______. We ______ (walk) to school together."\n\n**Which completes Kerem\'s text?**',
  'get up – gets up – at half past six – walk',
  [('get up – gets up – at seven – walk', "Şeritte kız kardeş 6.30'da kalkıyor."),
      ('gets up – get up – at half past six – walks', 'I ve we ile -s almaz; sister ile alır.'),
      ('get up – get up – at half past six – walks', 'My sister → gets up; we → walk.')],
  "Özneye göre fiil biçimi.", 'Şerit: sister 6.30 get up, Kerem 7.00 get up, 8.00 walk to school together.', 'get up – gets up – at half past six – walk.',
  g=SERIT([((6, 30), "ece:on_duz", "My sister gets up"), ((7, 0), "kerem:on_duz", "I get up"), ((8, 0), "okul", "We walk to school")], baslik="Kerem's Family · Mornings", H=780),
  uzun=True, tarif='Sabah şeridi: 6.30 kız kardeş, 7.00 Kerem kalkar, 8.00 birlikte okula yürürler.', beceri="geniş zaman uyumu",
  surum=2,
  uyaran='grafik')
# 17
Q("G1", "K2 En uygun", "orta",
  'Ayşe is new at school. She asks Kerem: "What time does the first lesson start?" Kerem checks the lesson times on the board.\n\n**Which answer is correct?**',
  "It starts at half past eight.",
  [('It start at half past eight.', '3. tekil: starts.'),
      ('It starts at twenty past nine.', 'Bu 2. dersin başlangıcı.'),
      ('It starts in half past eight.', "Saat için 'at' kullanılır.")],
  "Soru-cevap uyumu.", 'Tablo: 1st lesson 8.30–9.10; 2nd 9.20–10.00; 3rd 10.10–10.50.', "starts at.",
  g=TABLO(["Lesson", "Starts", "Finishes"], [["1st", "8.30", "9.10"], ["2nd", "9.20", "10.00"], ["3rd", "10.10", "10.50"], ["Lunch", "12.10", "13.00"]], renk="#D7F0FF", punto=42),
  tarif='Ders saatleri tablosu: 1., 2., 3. ders ve öğle arası.', beceri="soru-cevap",
  surum=2,
  uyaran='tablo')
# 18
Q("P1", "K2 Tonlama", "zor",
  'Zeynep asks her new classmates four questions on the first day of school.\n\n**Which question usually has a falling tone at the end?**',
  "How many students are there in your class?",
  [("Do you like Science?", "Evet/hayır: yükselen."),
   ("Is your teacher kind?", "Evet/hayır: yükselen."),
   ("Are you ready?", "Evet/hayır: yükselen.")],
  "Wh- soruları alçalan tonla biter.", "How many…?", "Wh- sorusu.",
  uyaran="metin", beceri="tonlama",
  surum=2)
# 19
Q("G1", "K9 Doğru/Yanlış", "orta",
  "It is 9.15 on Monday morning, and 6B's door is open.\n\n**Which sentence about the picture is correct?**",
  "The students are having a Science lesson now.",
  [("The students are having lunch now.", "Lab'da."),
   ("The students are playing football now.", "Lab'da."),
   ("The students are sleeping now.", "Lab'da.")],
  "Şimdiki zaman resimdeki eylemi anlatır.", "Lab, deney.", "Fen dersi.",
  g=SC(dict(bg="ap_lab", kisiler=[("ece", "yan_duz", 0.3, 0.6), ("kerem", "yan_duz", 0.6, 0.6, True)], nesneler=[("beherglas", 0.45, 0.62, 0.1, "merkez")])), tarif="Lab'da iki öğrenci.", beceri="present continuous",
  surum=2)
# 20
Q("G1", "K3 Sınıflandırma", "orta",
  'Ali sorts number words into groups in his notebook.\n\n**Which group shows ordinal numbers?**',
  "first – twelfth – thirtieth",
  [("one – twelve – thirty", "Asıl sayılar."),
   ("once – twice – three times", "Sıklık."),
   ("hundred – thousand – million", "Basamaklar.")],
  "Sıra sayısı ayırt edilir.", "-st, -th.", "first-twelfth-thirtieth.",
  uyaran="metin", beceri="sıra sayıları",
  surum=2)

# ---------------- OYSS
OY("G1", "OYSS (görselli)", "orta",
   "Yusuf's weekly planner shows his after-school activities. **Write** sentences.",
   [P("**Write** three sentences about Yusuf's week with on + day.", "Yusuf plays the guitar on Mondays. He goes to the library on Wednesdays. He plays football on Fridays.", 6, "Her doğru cümle 2 puan; -s ya da on eksikse 1.")],
   "on + gün + geniş zaman.", g=TABLO(["Mon", "Tue", "Wed", "Thu", "Fri"], [["!gitar", "", "!kitaplik", "", "!futbol_topu"]], renk="#D9F0D3"), uyaran="tablo", tarif="Yusuf'un haftası.", beceri="geniş zaman",
  surum=2)

OY("G1", "OYSS (bağlam)", "orta",
   'Ece interviews her classmates, but she forgets to write down her questions. Only the answers are on her paper. **Write** the questions.',
   [P("\"______?\" – \"I get up at seven.\"", "What time do you get up?", 2),
    P("\"______?\" – \"Twice a week.\"", "How often do you study English? (vb.)", 2),
    P("\"______?\" – \"There are twenty-eight.\"", "How many students are there in your class?", 2)],
   "Wh- soru yapısı.", uyaran="metin", beceri="soru kurma",
  surum=2)

OY("G1", "OYSS (görselli)", "kolay",
   'The school calendar for November shows three events. **Write** the dates in words.',
   [P("**Write** the date of each event.", "the 2nd of November / the 14th of November / the 30th of November", 3, "Her doğru tarih 1 puan.")],
   "Tarih yazımı.", g=TABLO(["November", "", ""], [["!kitap_acik:2nd", "!mikroskop:14th", "!kupa:30th"]], renk="#FCE4EC"), uyaran="tablo", tarif="Kasım takvimi.", beceri="tarih",
  surum=2)

OY("P1", "OYSS (bağlam)", "orta",
   'In the pronunciation lesson, Ms Kaya writes six numbers on the board: **13 – 30 – 14 – 40 – 19 – 90**',
   [P("**Write** the numbers in words and underline the stressed part.", "thir<u>teen</u>, <u>thir</u>ty, four<u>teen</u>, <u>for</u>ty, nine<u>teen</u>, <u>nine</u>ty", 6, "Her doğru sayı 1 puan.")],
   "Sayı vurgusu.", uyaran="metin", beceri="vurgu",
  surum=2)

OY("G1", "OYSS (görselli)", "zor",
   'Kerem takes a photo of his classroom for his pen friend. **Write** sentences with there is / there are.',
   [P("**Write** three sentences about the classroom.", "There is a board. There are five desks. There is a plant.", 6, "Her doğru cümle 2 puan.")],
   "There is/are.", g=SC(dict(bg="ap_sinif", nesneler=[("saksi_bitki", 0.3, 0.97, 0.2), ("okul_cantasi", 0.6, 0.97, 0.12), ("dunya_kure", 0.13, 0.605, 0.12)])), tarif="Sınıf nesneleri.", beceri="there is/are",
  surum=2)
