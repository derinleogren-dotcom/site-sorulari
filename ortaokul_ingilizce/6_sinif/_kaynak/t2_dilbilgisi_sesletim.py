from kit6 import *

# 1
Q("G1", "K8 Boşluk doldurma", "kolay",
  "\"Kerem ______ his homework after dinner every day.\"\n\n**Which word completes the sentence?**",
  "does",
  [("do", "3. tekil özne."),
   ("doing", "Yardımcı fiil yok."),
   ("is do", "Yapı hatalı.")],
  "Geniş zaman 3. tekil: does.", "Kerem = he.", "does.",
  g=SC(dict(bg="ap_salon", masa=[(0.35, 0.64, 0.4)], kisiler=[("kerem", "yan_oturan", 0.3, 0.56)], nesneler=[("kitap_acik", 0.55, 0.645, 0.08), ("saat_duvar", 0.7, 0.2, 0.15, "merkez")])),
  tarif="Kerem akşam ödev yapıyor.", beceri="3. tekil geniş zaman")
# 2
Q("G1", "K2 Soru kalıbı", "orta",
  "Ece: \"______ do you study English?\"\nAyşe: \"Three times a week.\"\n\n**Which completes the question?**",
  "How often",
  [("What time", "Cevap saat değil."),
   ("Where", "Cevap yer değil."),
   ("How many", "Sayılabilir nesne sorusu.")],
  "Sıklık cevabı How often ile sorulur.", "Three times a week.", "How often.",
  g=SOHBET("ece", "ayse", [("sol", "______ do you study English?"), ("sag", "Three times a week.")]), tarif="Ece-Ayşe mesajı.", beceri="How often")
# 3
Q("G1", "K8 Tarih", "orta",
  "**Which sentence is correct?**",
  "The exam is on the 3rd of December.",
  [("The exam is in the 3rd of December.", "Tarihte on."),
   ("The exam is at the 3rd of December.", "Tarihte on."),
   ("The exam is on the three of December.", "Sıra sayısı: third."),],
  "Tarih: on the + sıra sayısı + of + ay.", "on the 3rd of December.", "Doğru biçim.",
  g=TABLO(["December"], [["!kitap_acik:3rd – EXAM"]], punto=46), uyaran="tablo", tarif="Takvim: 3 Aralık sınav.", beceri="tarih yapısı")
# 4
Q("G1", "K8 Tablo → cümle", "orta",
  "Look at the chart.\n\n**Which sentence is correct?**",
  "Yusuf reads every day, but Ece reads twice a week.",
  [("Yusuf reads twice a week.", "Yusuf her gün."),
   ("Ece reads every day.", "Ece 2 gün."),
   ("Kerem never reads.", "Kerem 3 gün okuyor.")],
  "Tablodaki tikler sıklık ifadesine çevrilir.", "Yusuf 7, Ece 2, Kerem 3.", "Yusuf her gün, Ece haftada iki.",
  g=TABLO(["", "M", "T", "W", "T", "F", "S", "S"], [["Yusuf"] + ["@tik"] * 7, ["Ece", "@tik", "", "", "@tik", "", "", ""], ["Kerem", "", "@tik", "", "@tik", "", "@tik", ""]],
          ikon_sutun=["yusuf_on_duz", "ece_on_duz", "kerem_on_duz"], punto=34), uyaran="tablo", uzun=True, tarif="Okuma sıklığı tablosu.", beceri="sıklık ifadeleri")
# 5
Q("G1", "K2 Emir kipi", "kolay",
  "Look at the sign in the lab.\n\n**Which instruction matches the sign?**",
  "Wear your goggles.",
  [("Don't wear your goggles.", "İşaret izin/zorunluluk."),
   ("Eat your lunch here.", "İlgisiz."),
   ("Run in the lab.", "İlgisiz.")],
  "Sınıf/lab talimatı emir kipiyle.", "Yeşil işarette gözlük.", "Wear your goggles.",
  g=SC(dict(bg="ap_lab", ham=[lambda W, H: K.izin_isareti(0.5 * W, 0.35 * H, 0.18 * H, "koruyucu_gozluk")])), tarif="Lab'da gözlük işareti.", beceri="emir kipi")
# 6
Q("P1", "K8 Vurgu", "orta",
  "Listen: \"thirTEEN\" and \"THIRty\".\n\n**Where is the stress in \"fifteen\" and \"fifty\"?**",
  "fifTEEN – FIFty",
  [("FIFteen – fifTY", "Ters."),
   ("fifTEEN – fifTY", "-ty vurgusuz."),
   ("FIFteen – FIFty", "-teen vurgulu.")],
  "-teen sayılarında vurgu sonda, -ty sayılarında başta.", "13/30 örneği.", "fifTEEN, FIFty.",
  g=SC(dict(_boyut=(1600, 700), ham=[lambda W, H: K.rect(0.05 * W, 0.15 * H, 0.4 * W, 0.7 * H, "#FFFFFF", sw=3, rx=20) + K.rect(0.55 * W, 0.15 * H, 0.4 * W, 0.7 * H, "#FFFFFF", sw=3, rx=20)]),
       [kutu(0.05, 0.2, 0.4, 0.4, "15", kalin=True, maks=150), kutu(0.55, 0.2, 0.4, 0.4, "50", kalin=True, maks=150), kutu(0.05, 0.6, 0.4, 0.2, "● ●", maks=80), kutu(0.55, 0.6, 0.4, 0.2, "● ●", maks=80)]),
  tarif="15 ve 50 kartları.", beceri="sayı vurgusu")
# 7
Q("G1", "K2 Olumsuz", "orta",
  "**Which sentence is correct?**",
  "My brother doesn't study on Sundays.",
  [("My brother don't study on Sundays.", "3. tekil doesn't."),
   ("My brother doesn't studies on Sundays.", "doesn't + yalın."),
   ("My brother not study on Sundays.", "Yardımcı fiil eksik.")],
  "Olumsuz geniş zaman.", "he → doesn't + V.", "doesn't study.",
  uyaran="metin", beceri="olumsuz geniş zaman")
# 8
Q("G1", "K8 Boşluk doldurma", "orta",
  "\"There ______ thirty students in our class and there ______ one teacher.\"\n\n**Which words complete the sentence?**",
  "are – is",
  [("is – are", "Çoğul-tekil ters."),
   ("are – are", "one teacher tekil."),
   ("is – is", "thirty students çoğul.")],
  "There is/are uyumu.", "thirty students, one teacher.", "are – is.",
  g=SC(dict(bg="ap_sinif", kisiler=[("ogrt_k", "on_duz", 0.15, 0.7)] + [(n, "arka", 0.35 + i * 0.12, 0.45) for i, n in enumerate(["ali", "elif", "can", "defne", "emre"])])), tarif="Sınıf, öğretmen ve öğrenciler.", beceri="there is/are")
# 9
Q("G1", "K1 Öncüllü", "zor",
  "Look at Ayşe's study plan.\n\n**I.** Ayşe studies Maths on Mondays.\n**II.** Ayşe doesn't study on Fridays.\n**III.** Ayşe studies Science twice a week.\n\n**Which are correct?**",
  "I and II",
  [("Only I", "II de doğru."),
   ("I and III", "Fen bir kez."),
   ("I, II and III", "III yanlış.")],
  "Plan bilgisi cümlelerle karşılaştırılır.", "Mon Maths, Tue English, Wed Science, Thu Maths, Fri –.", "I ve II.",
  g=TABLO(["Mon", "Tue", "Wed", "Thu", "Fri"], [["!hesap_makinesi", "!kitap_acik", "!mikroskop", "!hesap_makinesi", "–"]], punto=40), uyaran="tablo", tarif="Ayşe'nin planı.", beceri="geniş zaman")
# 10
Q("P1", "K5 Ses", "zor",
  "**In which word is \"th\" pronounced differently?**",
  "this",
  [("third", "/θ/."),
   ("thirty", "/θ/."),
   ("fourth", "/θ/.")],
  "th iki sesle okunur: /θ/ ve /ð/.", "this /ð/.", "this.",
  uyaran="metin", beceri="th sesi")
# 11
Q("G1", "K2 Soru kalıbı", "orta",
  "Look at the picture.\n\nTeacher: \"______ pages do you read every day?\"\nKerem: \"About twenty.\"\n\n**Which completes the question?**",
  "How many",
  [("How much", "Sayılamayan."),
   ("How often", "Sıklık."),
   ("What time", "Saat.")],
  "Sayılabilir çoğul: How many.", "pages, About twenty.", "How many.",
  g=SC(dict(bg="ap_kutuphane", kisiler=[("ogrt_e", "yan_duz", 0.7, 0.7, True), ("kerem", "yan_duz", 0.3, 0.55)], nesneler=[("kitap_yigini", 0.5, 0.97, 0.15)], balon=[(0.5, 0.03, 0.45, 0.2, 0.68, 0.3)]),
       [balon(0.5, 0.03, 0.45, 0.2, "______ pages do you read every day?")]), tarif="Öğretmen Kerem'e soruyor.", beceri="How many")
# 12
Q("G1", "Grafikli", "zor",
  "The graph shows how many hours four students study in a week.\n\n**Which sentence is correct?**",
  "Ali studies more hours than Can.",
  [("Can studies the most.", "Elif en çok."),
   ("Defne studies more than Elif.", "3 < 8."),
   ("Ali and Defne study the same hours.", "6 ≠ 3.")],
  "Grafik değerleri karşılaştırılır.", "Ali 6, Can 4, Elif 8, Defne 3.", "Ali > Can.",
  g=CUBUK([6, 4, 8, 3], ["ali_on_duz", "can_on_duz", "elif_on_duz", "defne_on_duz"], 10, 5, adlar=["Ali", "Can", "Elif", "Defne"], baslik="Study hours a week"), uyaran="grafik", tarif="Haftalık çalışma saatleri grafiği.", beceri="karşılaştırma")
# 13
Q("G1", "K7 Sıralama", "orta",
  "**Put the words in order.**\n\nusually / at / Ece / gets up / seven",
  "Ece usually gets up at seven.",
  [("Ece gets up usually at seven.", "Sıklık zarfı fiilden önce."),
   ("Usually Ece at seven gets up.", "Sıra hatalı."),
   ("Ece at seven usually gets up.", "Sıra hatalı.")],
  "Özne + sıklık zarfı + fiil + zaman.", "usually fiilden önce.", "Doğru dizim.",
  uyaran="metin", beceri="sözcük dizimi")
# 14
Q("P1", "K8 Hece", "orta",
  "**Which word has four syllables?**",
  "dictionary",
  [("homework", "2."),
   ("timetable", "3."),
   ("lesson", "2.")],
  "Hece sayma.", "dic-tion-a-ry.", "dictionary.",
  uyaran="metin", beceri="hece")
# 15
Q("G1", "K4 Doğru cümle", "orta",
  "**Which sentence is <u>NOT</u> correct?**",
  "We has English on Tuesdays.",
  [("She has Art on Fridays.", "Doğru."),
   ("They have Maths every day.", "Doğru."),
   ("I have Music on Wednesdays.", "Doğru.")],
  "have/has özne uyumu.", "we → have.", "We has yanlış.",
  kt="olumsuz", uyaran="metin", beceri="have/has")
# 16
Q("G1", "K8 Boşluk doldurma", "zor",
  "Read Kerem's routine.\n\n\"I ______ (get up) at seven. My sister ______ (get up) at half past six. We ______ (not / walk) to school; we take the bus.\"\n\n**Which completes the text?**",
  "get up – gets up – don't walk",
  [("gets up – get up – doesn't walk", "Özneler ters."),
   ("get up – gets up – doesn't walk", "we → don't."),
   ("get up – get up – don't walk", "sister → gets up.")],
  "Özneye göre fiil biçimi.", "I, my sister, we.", "get up – gets up – don't walk.",
  g=SC(dict(bg="ap_sokak", arka_nesne=[("otobus", 0.7, 0.95, 0.4)], kisiler=[("kerem", "yan_yuruyen", 0.2, 0.55), ("ece", "yan_yuruyen", 0.33, 0.52)])),
  uzun=True, tarif="Kerem ve kardeşi otobüse gidiyor.", beceri="geniş zaman uyumu")
# 17
Q("G1", "K2 En uygun", "orta",
  "Ayşe: \"What time does the first lesson start?\"\n\n**Which answer is correct?**",
  "It starts at half past eight.",
  [("It start at half past eight.", "3. tekil -s."),
   ("It's starting on half past eight.", "Saat: at."),
   ("It starts in half past eight.", "Saat: at.")],
  "Soru-cevap uyumu.", "does … start? → It starts at.", "starts at.",
  g=SC(dict(bg="ap_okul_bahce", kisiler=[("ayse", "yan_duz", 0.3, 0.55), ("yusuf", "yan_duz", 0.7, 0.55, True)], ham=[lambda W, H: K.circle(0.5 * W, 0.15 * H, 0.12 * H, "#FFFFFF", sw=3) + K.saat_kadran(0.5 * W, 0.15 * H, 0.2 * H, 8, 30)])),
  tarif="Ayşe ve Yusuf, saat 8.30.", beceri="soru-cevap")
# 18
Q("P1", "K2 Tonlama", "zor",
  "**Which question usually has a falling tone at the end?**",
  "How many students are there in your class?",
  [("Do you like Science?", "Evet/hayır: yükselen."),
   ("Is your teacher kind?", "Evet/hayır: yükselen."),
   ("Are you ready?", "Evet/hayır: yükselen.")],
  "Wh- soruları alçalan tonla biter.", "How many…?", "Wh- sorusu.",
  uyaran="metin", beceri="tonlama")
# 19
Q("G1", "K9 Doğru/Yanlış", "orta",
  "Look at the picture. It's 9.15 on Monday.\n\n**Which sentence is correct?**",
  "The students are having a Science lesson now.",
  [("The students are having lunch now.", "Lab'da."),
   ("The students are playing football now.", "Lab'da."),
   ("The students are sleeping now.", "Lab'da.")],
  "Şimdiki zaman resimdeki eylemi anlatır.", "Lab, deney.", "Fen dersi.",
  g=SC(dict(bg="ap_lab", kisiler=[("ece", "yan_duz", 0.3, 0.6), ("kerem", "yan_duz", 0.6, 0.6, True)], nesneler=[("beherglas", 0.45, 0.62, 0.1, "merkez")])), tarif="Lab'da iki öğrenci.", beceri="present continuous")
# 20
Q("G1", "K3 Sınıflandırma", "orta",
  "**Which group shows ordinal numbers?**",
  "first – twelfth – thirtieth",
  [("one – twelve – thirty", "Asıl sayılar."),
   ("once – twice – three times", "Sıklık."),
   ("hundred – thousand – million", "Basamaklar.")],
  "Sıra sayısı ayırt edilir.", "-st, -th.", "first-twelfth-thirtieth.",
  uyaran="metin", beceri="sıra sayıları")

# ---------------- OYSS
OY("G1", "OYSS (görselli)", "orta",
   "Look at Yusuf's week. **Write** sentences.",
   [P("**Write** three sentences about Yusuf's week with on + day.", "Yusuf plays the guitar on Mondays. He goes to the library on Wednesdays. He plays football on Fridays.", 6, "Her doğru cümle 2 puan; -s ya da on eksikse 1.")],
   "on + gün + geniş zaman.", g=TABLO(["Mon", "Tue", "Wed", "Thu", "Fri"], [["!gitar", "", "!kitaplik", "", "!futbol_topu"]], renk="#D9F0D3"), uyaran="tablo", tarif="Yusuf'un haftası.", beceri="geniş zaman")

OY("G1", "OYSS (bağlam)", "orta",
   "**Write** questions for the answers.",
   [P("\"______?\" – \"I get up at seven.\"", "What time do you get up?", 2),
    P("\"______?\" – \"Twice a week.\"", "How often do you study English? (vb.)", 2),
    P("\"______?\" – \"There are twenty-eight.\"", "How many students are there in your class?", 2)],
   "Wh- soru yapısı.", uyaran="metin", beceri="soru kurma")

OY("G1", "OYSS (görselli)", "kolay",
   "Look at the calendar. **Write** the dates in words.",
   [P("**Write** the date of each event.", "the 2nd of November / the 14th of November / the 30th of November", 3, "Her doğru tarih 1 puan.")],
   "Tarih yazımı.", g=TABLO(["November", "", ""], [["!kitap_acik:2nd", "!mikroskop:14th", "!kupa:30th"]], renk="#FCE4EC"), uyaran="tablo", tarif="Kasım takvimi.", beceri="tarih")

OY("P1", "OYSS (bağlam)", "orta",
   "Read the numbers: **13 – 30 – 14 – 40 – 19 – 90**",
   [P("**Write** the numbers in words and underline the stressed part.", "thir<u>teen</u>, <u>thir</u>ty, four<u>teen</u>, <u>for</u>ty, nine<u>teen</u>, <u>nine</u>ty", 6, "Her doğru sayı 1 puan.")],
   "Sayı vurgusu.", uyaran="metin", beceri="vurgu")

OY("G1", "OYSS (görselli)", "zor",
   "Look at the classroom. **Write** sentences with there is / there are.",
   [P("**Write** three sentences about the classroom.", "There is a board. There are five desks. There is a plant.", 6, "Her doğru cümle 2 puan.")],
   "There is/are.", g=SC(dict(bg="ap_sinif", nesneler=[("saksi_bitki", 0.3, 0.97, 0.2), ("okul_cantasi", 0.6, 0.97, 0.12), ("dunya_kure", 0.45, 0.6, 0.12)])), tarif="Sınıf nesneleri.", beceri="there is/are")
