from kit6 import *
# Tema 2 Classroom Life: günlük/çalışma rutinleri, sınıf etkinlikleri, 100-500 sayılar, 1-50 sıra sayıları

# 1
Q("L1", "K2 Tahmin", "kolay",
  'Before a listening activity, Ms Kaya shows the class a picture of three students around a table.\n\n**What is the listening text probably about?**',
  "A group project in the classroom",
  [("A trip to the zoo", "Sınıf ve grup masası görülüyor."),
   ("A football match", "Spor sahası yok."),
   ("A birthday party", "Pasta, balon yok.")],
  "Dinleme öncesi resim konuyu tahmin ettirir.", "Sınıfta masa başında grup çalışması.", "Grup projesi.",
  g=SC(dict(bg="ap_sinif", masa=[(0.25, 0.64, 0.5)], kisiler=[("ali", "yan_oturan", 0.22, 0.56), ("elif", "yan_oturan", 0.78, 0.56, True), ("can", "on_duz", 0.5, 0.52, False, 0.66)],
            nesneler=[("boya_paleti", 0.4, 0.645, 0.06), ("kitap_acik", 0.55, 0.645, 0.07), ("cetvel", 0.66, 0.645, 0.03)])), tarif="Sınıfta grup çalışması masası.", beceri="dinlemeye hazırlık",
  surum=2)
# 2
Q("L2", "K8 Sayı dinleme", "kolay",
  'The English lesson is starting. Ms Kaya says to the class:\n\nMs Kaya: "Open your books to page three hundred and twenty, please."\n\n**Which page do the students open?**',
  "320",
  [("230", "Yüzler ve onlar karıştırılmış."),
   ("302", "twenty = 20."),
   ("312", "twenty, twelve değil.")],
  "Sayı sözcükleri basamak basamak çözülür.", "three hundred and twenty.", "320.",
  g=SC(dict(bg="ap_sinif", kisiler=[("ogrt_k", "yan_gosteren", 0.2, 0.72), ("ayse", "yan_oturan", 0.62, 0.55, True)], masa=[(0.52, 0.66, 0.3)], nesneler=[("kitap_acik", 0.66, 0.665, 0.08)], balon=[(0.3, 0.03, 0.45, 0.2, 0.25, 0.3)]),
       [balon(0.3, 0.03, 0.45, 0.2, "Open your books to page ______, please.")]), tarif="Öğretmen sayfa söylüyor; Ayşe kitapla.", beceri="sayı dinleme 100-500",
  surum=2)
# 3
Q("L2", "K8 Sıra sayısı", "orta",
  'On the first day of school, the head teacher makes an announcement about the school year:\n\n"Our school library opens on the twenty-third of September. The science fair is on the fifteenth of October."\n\n**When does the library open?**',
  "23rd September",
  [("13th September", "twenty-third ≠ thirteenth."),
   ("15th October", "Fen fuarı tarihi."),
   ("23rd October", "Ay yanlış.")],
  "Sıra sayısı + ay birlikte dinlenir.", "twenty-third of September.", "23 Eylül.",
  g=TABLO(["September", "October"], [["!kitaplik:?", "!mikroskop:?"]], punto=40), uyaran="tablo", tarif="Takvim kartları: kütüphane ve mikroskop, tarihleri soru işaretli.", beceri="sıra sayısı + tarih",
  surum=2)
# 4
Q("L3", "K1 Öncüllü", "orta",
  'Can is talking about his study routine in a class podcast. His weekly planner is on the wall of his room.\n\nCan: "I study for one hour every day after school. First, I do my Maths homework. Then I read twenty pages of my storybook. On Sundays, I don\'t study; I go swimming."\n\n**I.** Can studies on Sundays.\n**II.** Can does his Maths homework first.\n**III.** Can reads his storybook after his Maths homework.\n\n**According to the podcast and the planner, which of the sentences are correct?**',
  "II and III",
  [("Only II", "III de doğru."),
   ("I and II", "Pazar çalışmıyor."),
   ("I, II and III", "I yanlış.")],
  "Dinlenen rutin yargılarla karşılaştırılır.", "'On Sundays, I don't study'.", "II ve III.",
  g=TABLO(["Can's week", "Mon–Sat (after school)", "Sunday"], [["1st", "!hesap_makinesi:Maths homework", "!mayo:swimming"], ["2nd", "!kitap_acik:storybook (20 pages)", "!mayo:swimming"], ["Time", "one hour", "no study"]], renk="#D9F0D3", punto=38),
  tarif="Can'ın haftalık planı: hafta içi önce Matematik sonra hikâye kitabı, pazar yüzme.", beceri="rutin ayrıntısı",
  surum=2,
  uyaran='tablo')
# 5
Q("L3", "K7 Sıralama", "orta",
  'Ms Kaya gives instructions for a reading activity:\n\n"First, work in pairs. Then, read the text together. After that, answer the questions. Finally, share your answers with the class."\n\n**Which picture shows the LAST step?**',
  "IV",
  [("I", "İlk adım (eşleşme)."),
   ("II", "Okuma."),
   ("III", "Soruları cevaplama.")],
  "Sıra sözcükleri (first, then, after that, finally) adımları belirler.", "Finally = paylaşma.", "IV sınıfla paylaşma.",
  g=SC(dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_sinif", kisiler=[("ali", "yan_duz", 0.3, 0.6), ("elif", "yan_duz", 0.7, 0.6, True)]),
      dict(bg="ap_sinif", masa=[(0.15, 0.66, 0.7)], kisiler=[("ali", "yan_oturan", 0.2, 0.56), ("elif", "yan_oturan", 0.8, 0.56, True)], nesneler=[("kitap_acik", 0.5, 0.665, 0.1)]),
      dict(bg="ap_sinif", masa=[(0.15, 0.66, 0.7)], kisiler=[("ali", "yan_oturan", 0.2, 0.56), ("elif", "yan_oturan", 0.8, 0.56, True)], nesneler=[("kalem", 0.42, 0.665, 0.08), ("mektup", 0.58, 0.665, 0.07)]),
      dict(bg="ap_sinif", kisiler=[("elif", "on_konusan", 0.5, 0.62), ("can", "arka", 0.2, 0.45), ("defne", "arka", 0.8, 0.45)])]), [bant(4, 1, 0.14, ["I", "II", "III", "IV"])], boyut=(1800, 700)),
  tarif="4 panel: eşleşme, birlikte okuma, yazma, sınıfa sunma.", beceri="yönerge sırası",
  surum=2)
# 6
Q("L2", "Grafikli", "orta",
  'At the end of the month, the school librarian talks to the students:\n\n"Last month, students borrowed four hundred and fifty storybooks, three hundred science books and one hundred and fifty comics."\n\n**Which bar in the graph shows the science books?**',
  "II",
  [("I", "450 hikâye."),
   ("III", "150 çizgi roman."),
   ("None of them", "II = 300.")],
  "Dinlenen sayılar grafikteki çubuk boylarıyla eşlenir.", "I 450, II 300, III 150.", "II.",
  g=CUBUK([450, 300, 150], None, 500, 5, adlar=["I", "II", "III"], baslik="Books borrowed last month"),
  uyaran="grafik", tarif="Ödünç kitap grafiği.", beceri="sayı + grafik",
  surum=2)
# 7
Q("L3", "K9 Doğru/Yanlış", "orta",
  'Kerem and Elif are talking about their study habits during the break. Elif filled in a study habits card in the lesson.\n\nKerem: "Do you study with music?"\nElif: "No, I don\'t. I need a quiet room. I always study at my desk, and I turn off my phone."\n\n**Which of the following is <u>NOT</u> correct?**',
  "Elif listens to music when she studies.",
  [("Elif studies at her desk.", "Doğru."),
   ("Elif turns off her phone.", "Doğru."),
   ("Elif likes a quiet room for studying.", "Doğru.")],
  "Olumsuz kökte dinlenen bilgiyle çelişen seçenek.", "'No, I don't'.", "Müzikle çalışmıyor.",
  g=TABLO(["Elif's Study Habits", "Yes", "No"], [["!gitar:I listen to music.", "", "@carpi"], ["!masa_lambasi:I study at my desk.", "@tik", ""], ["!akilli_telefon:I turn off my phone.", "@tik", ""], ["!kitap_acik:I need a quiet room.", "@tik", ""]], renk="#E5DCF5", punto=36),
  kt="olumsuz", tarif="Elif'in çalışma alışkanlıkları kartı: müzik hayır; masa, telefon kapalı, sessiz oda evet.", beceri="ayrıntı doğrulama",
  surum=2,
  uyaran='tablo')
# 8
Q("L2", "K6 Eşleştirme", "orta",
  'Four students talk about their favourite classroom activities.\n\nAli: "I love drawing pictures." Elif: "I like doing experiments." Can: "I enjoy acting in role-plays." Defne: "I like reading stories aloud."\n\n**Which picture shows Can\'s favourite activity?**',
  "C",
  [("A", "Resim yapma (Ali)."),
   ("B", "Deney (Elif)."),
   ("D", "Hikâye okuma (Defne).")],
  "Kişi-etkinlik eşleşmesi.", "A resim, B deney, C canlandırma, D okuma.", "C.",
  g=SC(dict(tur="panel", sutun=2, satir=2, paneller=[
      dict(bg="ap_sinif", nesneler=[("tuval_sovale", 0.5, 0.97, 0.6), ("boya_paleti", 0.8, 0.9, 0.12)]),
      dict(bg="ap_lab", nesneler=[("deney_tupu_spor", 0.35, 0.9, 0.3), ("mikroskop", 0.65, 0.9, 0.35)]),
      dict(bg="ap_sahne", kisiler=[("can", "on_kollar_acik", 0.35, 0.6), ("zeynep", "on_konusan", 0.65, 0.6)]),
      dict(bg="ap_kutuphane", kisiler=[("defne", "on_duz", 0.4, 0.6)], nesneler=[("kitap_acik", 0.65, 0.7, 0.12)])]), [bant(2, 2, 0.12, ["A", "B", "C", "D"])]),
  tarif="4 panel: resim, deney, canlandırma, okuma.", beceri="kişi-etkinlik eşleme",
  surum=2)
# 9
Q("L3", "K10 Bağlam", "orta",
  'Yusuf comes into the classroom at ten to nine. His morning is on the strip.\n\nTeacher: "Yusuf, why are you late?"\nYusuf: "I\'m sorry. I missed the bus. I woke up late because my alarm didn\'t ring."\n\n**Why was Yusuf late?**',
  "His alarm didn't ring, so he missed the bus.",
  [("He was ill.", "Söylenmiyor."),
   ("He forgot his homework.", "Söylenmiyor."),
   ("The bus was broken.", "Otobüsü kaçırdı.")],
  "Neden-sonuç zinciri dinlenir.", "Şerit: alarm çalmadı → geç uyandı → servis gitti → 8.50'de okulda.", "Alarm çalmadı.",
  g=SERIT([((7, 0), "yatak_yan", "7.00: the alarm doesn't ring"), ((7, 40), "yusuf:yan_kosan", "Yusuf wakes up late"), ((7, 45), "okul_servisi", "the bus leaves without Yusuf"), ((8, 50), "okul", "Yusuf arrives at school")], baslik="Yusuf's Morning", renk="#FDE2E4", H=820),
  tarif="Yusuf'un sabahı: saatli dört adım (alarm, uyanma, servis, okul).", beceri="neden-sonuç",
  surum=2,
  uyaran='grafik')
# 10
Q("L2", "K8 Sıra sayısı", "zor",
  'The P.E. teacher announces the results of the race:\n\n"Ece came first. Kerem was second. Ayşe finished third and Yusuf was fourth."\n\nThe names on the results board are missing.\n\n**What is Ayşe\'s time on the results board?**',
  '1 minute 5 seconds',
  [('58 seconds', 'Birincinin (Ece) süresi.'),
      ('1 minute 2 seconds', 'İkincinin (Kerem) süresi.'),
      ('1 minute 11 seconds', 'Dördüncünün (Yusuf) süresi.')],
  'Önce dinlenen sıra (third = Ayşe) bulunur, sonra tablodaki 3rd satırının süresi okunur.', 'third → Ayşe; tablo 3rd: 1 minute 5 seconds.', '1 dakika 5 saniye.',
  g=TABLO(["Place", "Name", "Time"], [["1st", "?", "58 seconds"], ["2nd", "?", "1 minute 2 seconds"], ["3rd", "?", "1 minute 5 seconds"], ["4th", "?", "1 minute 11 seconds"]], renk="#FFF3C4", punto=40),
  tarif='Koşu sonuç tablosu: sıra, adlar boş, süreler.', beceri="sıra sayıları",
  surum=2,
  uyaran='tablo')
# 11
Q("L4", "K2 Görüş", "zor",
  'After listening to a podcast about study tips, Zeynep says: "I think short breaks help me remember more."\n\n**Which study plan fits Zeynep\'s opinion best?**',
  "Study for 25 minutes, then rest for 5 minutes.",
  [("Study for three hours without a break.", "Kısa mola fikrine aykırı."),
   ("Don't study at all before the exam.", "İlgisiz."),
   ("Watch TV while you study.", "Mola değil, dikkat dağıtıcı.")],
  "Dinleme sonrası görüş plana dönüştürülür.", "short breaks.", "25+5 planı.",
  uyaran="metin", beceri="dinleme sonrası görüş",
  surum=2)
# 12
Q("L3", "K3 Tablo", "orta",
  'Kerem tells his new friend about his weekly plan:\n\nKerem: "On Mondays I have a piano lesson. On Wednesdays I go to the library. On Fridays I have a chess club."\n\n**Which cell of the table is <u>NOT</u> correct?**',
  "Wednesday – chess",
  [("Monday – piano", "Doğru."),
   ("Friday – chess", "Doğru."),
   ("Tuesday – no activity", "Salı etkinlik yok, doğru.")],
  "Dinlenen gün-etkinlik bilgisi tabloyla karşılaştırılır.", "Çarşamba kütüphane.", "Çarşamba satrancı yanlış.",
  g=TABLO(["Mon", "Tue", "Wed", "Thu", "Fri"], [["!piyano_dik", "", "!satranc", "", "!satranc"]], punto=40), kt="olumsuz", uyaran="tablo", tarif="Kerem'in haftalık planı (bir hücre hatalı).", beceri="tablo ile karşılaştırma",
  surum=2)
# 13
Q("L1", "K5 Farklı olan", "kolay",
  'Your teacher is going to play a video called "A Day in Our Classroom".\n\n**Which word will you probably <u>NOT</u> hear in the video?**',
  "beach",
  [("board", "Sınıf sözcüğü."),
   ("group work", "Sınıf etkinliği."),
   ("worksheet", "Sınıf etkinliği.")],
  "Başlık beklenen sözcükleri belirler.", "Classroom.", "beach.",
  kt="olumsuz", uyaran="metin", beceri="dinlemeye hazırlık",
  surum=2)
# 14
Q("L2", "K8 Sayı dinleme", "zor",
  'On Parents\' Day, the head teacher gives a short talk: "There are four hundred and eighty students in our school." The table shows the number of girls in each grade.\n\n**How many boys are there in the school?**',
  "230",
  [("250", "Kız sayısı."),
   ("480", "Toplam."),
   ("130", "Hesap hatası.")],
  'Tablodaki kız sayıları toplanır (250), dinlenen toplamdan (480) çıkarılır.', 'Kızlar: 60 + 65 + 60 + 65 = 250; 480 − 250.', '230 erkek.',
  g=TABLO(["Grade", "Girls", "Boys"], [["5th grade", "60", "?"], ["6th grade", "65", "?"], ["7th grade", "60", "?"], ["8th grade", "65", "?"]], renk="#D7F0FF", punto=42),
  tarif='Okulda sınıf düzeyine göre kız sayıları; erkek sütunu boş.', beceri="sayı + çıkarım",
  surum=2,
  uyaran='tablo')
# 15
Q("L3", "Görsel seçenek", "orta",
  'Ayşe is telling her mum about her school day:\n\n"In our English lesson today, we didn\'t write. We listened to a song and then we sang it together."\n\n**Which picture shows Ayşe\'s lesson?**',
  "II",
  [("I", "Yazı yazma; 'we didn't write'."),
   ("III", "Deney; müzik değil."),
   ("I and III", "Şarkı söyleme II'de.")],
  "Olumsuz ve olumlu bilgi birlikte değerlendirilir.", "I yazma, II şarkı, III deney.", "II.",
  g=SC(dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(bg="ap_sinif", masa=[(0.25, 0.66, 0.5)], kisiler=[("ayse", "yan_oturan", 0.3, 0.56)], nesneler=[("kalem", 0.55, 0.665, 0.08), ("mektup", 0.65, 0.665, 0.07)]),
      dict(bg="ap_sinif", kisiler=[("ayse", "on_mutlu", 0.35, 0.6), ("ece", "on_mutlu", 0.65, 0.6)], nesneler=[("radyo", 0.85, 0.97, 0.15)]),
      dict(bg="ap_lab", kisiler=[("ayse", "yan_duz", 0.3, 0.6)], nesneler=[("erlenmayer", 0.65, 0.8, 0.15)])]), [bant(3, 1, 0.14, ["I", "II", "III"])]),
  tarif="3 panel: yazma, şarkı, deney.", beceri="ayrıntı dinleme",
  surum=2)
# 16
Q("L4", "K10 Bağlam", "zor",
  'Ece sends a voice message to Ayşe after school. Her study chart for last week is on her phone, too.\n\n"Hi Ayşe! We had a quiz today. I answered forty questions! I studied every evening last week, so I wasn\'t nervous. I\'m really proud of myself."\n\n**What can we learn from Ece\'s message and her chart?**',
  "Regular studying helped Ece feel confident in the quiz.",
  [("Ece didn't study, so she was nervous.", "Her akşam çalıştı."),
   ("Ece answered fourteen questions.", "forty = 40."),
   ("Ece didn't like the quiz at all.", "Gururlu.")],
  "Dinlenen mesajdan sonuç çıkarılır.", "studied every evening → not nervous → proud.", "Düzenli çalışma güven verdi.",
  g=TABLO(["Ece's study chart", "Mon", "Tue", "Wed", "Thu", "Fri"], [["Study (30 min)", "@tik", "@tik", "@tik", "@tik", "@tik"], ["English quiz", "", "", "", "", "!kupa:40 questions"]], renk="#E2F7D5", punto=34), uzun=True,
  tarif="Ece'nin çalışma çizelgesi: her akşam tik, cuma 40 soruluk sınav.", beceri="tutum çıkarma",
  surum=2,
  uyaran='tablo')
# 17
Q("L1", "K2 Tahmin", "orta",
  'Before a listening activity, your teacher shows a timetable with the title "Exam Week".\n\n**Which question will the listening text most probably answer?**',
  "When is the Maths exam?",
  [("What is your favourite animal?", "Sınav haftası konusu değil."),
   ("How old is your grandmother?", "İlgisiz."),
   ("Where do you go on holiday?", "İlgisiz.")],
  "Belgenin başlığı dinleme içeriğini tahmin ettirir.", "Exam Week.", "Sınav tarihi sorusu.",
  g=TABLO(["Exam Week", "Mon", "Tue", "Wed", "Thu"], [["Exam", "!hesap_makinesi", "!kitap_acik", "!mikroskop", "!dunya"]], punto=40),
  uyaran="tablo", tarif="Sınav haftası tablosu (ikonlu).", beceri="dinlemeye hazırlık",
  surum=2)
# 18
Q("L3", "K2 En uygun", "orta",
  'Four students write numbers on the board in the Maths lesson. Then the teacher says:\n\nTeacher: "Kerem, you must write the number one hundred and seventy-five."\n\n**Which number on the board is Kerem\'s number?**',
  'IV',
  [('I', '115 = one hundred and fifteen.'),
      ('II', '157: rakamlar yer değiştirmiş.'),
      ('III', '170: five eksik.')],
  "Sayı dinleme ve yazma.", 'Tahta: I 115, II 157, III 170, IV 175.', 'IV (175).',
  g=BELGE("Maths · Numbers on the Board", "I.   115\nII.   157\nIII.   170\nIV.   175", ["hesap_makinesi", "tebesir" if False else "kalem"], kisi="kerem", renk="#CFE8D2", punto=70), tarif='Tahtada dört sayı (I 115, II 157, III 170, IV 175).', beceri="sayı yazma",
  surum=2,
  uyaran='belge')
# 19
Q("L4", "Uzun şıklı", "zor",
  'Can and his friends did a class survey about homework, and Can is presenting the results:\n\n"We asked thirty students about homework. Twenty students do their homework right after school. Seven students do it after dinner, and three students do it in the morning."\n\n**Which sentence about the survey is correct?**',
  "Most of the students do their homework right after school.",
  [("Most of the students do their homework in the morning.", "Sabah 3 kişi."),
   ("Seven students do their homework right after school.", "7 kişi akşam yemeği sonrası."),
   ("Twenty students do their homework after dinner.", "20 kişi okuldan hemen sonra.")],
  "Sayılar zamanlarla doğru eşlenir.", "20 okul sonrası, 7 akşam, 3 sabah.", "Çoğu okul sonrası.",
  uzun=True, uyaran="metin", beceri="anket sonucu dinleme",
  surum=2)
# 20
Q("L2", "K8 Boşluk doldurma", "orta",
  'At the end of the lesson, the teacher talks about the class trip, and Defne writes a note:\n\nTeacher: "The class trip is on the thirty-first of October. Bring two hundred liras for the ticket."\n\n**Which completes Defne\'s note?**',
  "31st",
  [("13th", "thirty-first ≠ thirteenth."),
   ("30th", "first eksik."),
   ("21st", "thirty ≠ twenty.")],
  "Sıra sayısı rakamla yazılır.", "thirty-first.", "31st.",
  g=BELGE("Class Trip Note", "Trip: ______ October\nTicket: 200 TL\nMeeting point: school gate", ["bilet_bos", "otobus"], renk="#E1F0FA"), uyaran="belge", tarif="Gezi notu.", beceri="sıra sayısı yazma",
  surum=2)

# ---------------- OYSS
OY("L2", "OYSS (görselli)", "orta",
   'The librarian talks about this month in the school library:\n"This month, students read three hundred storybooks, two hundred comics and one hundred science books."',
   [P("**Write** the numbers in words for each bar.", "three hundred / two hundred / one hundred", 3, "Her doğru sayı 1 puan."),
    P("**Write** which type of book is the most popular.", "Storybooks are the most popular.", 2)],
   "Dinlenen sayılar grafiğe aktarılır.", g=CUBUK([300, 200, 100], None, 400, 4, baslik="Books read this month", alt_adlar=["storybooks", "comics", "science books"]), uyaran="grafik", tarif="Kitap türü grafiği.", beceri="sayı dinleme",
  surum=2)

OY("L3", "OYSS (görselli)", "orta",
   'Yusuf talks about his study routine in a class video:\n"I get home at four. I have a snack and then I do my homework from half past four to half past five. After dinner, I read for thirty minutes."',
   [P("**Answer:** What does Yusuf do at half past four?", "He does his homework.", 2),
    P("**Answer:** How long does he read after dinner?", "For thirty minutes.", 2),
    P("**Write** one difference between your routine and Yusuf's.", "I do my homework after dinner, but Yusuf does it at half past four.", 3, "Fark var, dil hatalıysa 1 puan.")],
   "Rutin ayrıntısı ve karşılaştırma.", g=SC(dict(_boyut=(1800, 700), ham=[lambda W, H: K.rutin_seridi(W, H, [(4, 0), (4, 30), (7, 0), (8, 0)], ["kurabiye", "kalem", "yemek_sofrasi", "kitap_acik"], renk="#F0F7FF")])),
   tarif="Yusuf'un çalışma rutini şeridi.", beceri="rutin dinleme",
  surum=2)

OY("L2", "OYSS (görselli)", "kolay",
   'After the race, the P.E. teacher announces the results:\n"Kerem is first, Ece is second, Yusuf is third and Ayşe is fourth."',
   [P("**Write** the names under the places on the podium.", "1st Kerem, 2nd Ece, 3rd Yusuf", 3, "Her doğru ad 1 puan."),
    P("**Write** Ayşe's place in words.", "fourth", 1)],
   "Sıra sayısı dinleme.", g=SC(dict(zemin_renk=K.P["acik_gri"], ham=[lambda W, H: K.rect(0.4 * W, 0.45 * H, 0.2 * W, 0.5 * H, K.P["sari"], sw=3) + K.rect(0.2 * W, 0.6 * H, 0.2 * W, 0.35 * H, K.P["acik_mavi"], sw=3) + K.rect(0.6 * W, 0.7 * H, 0.2 * W, 0.25 * H, K.P["acik_sari"], sw=3)],
                                     nesneler=[("kupa", 0.5, 0.42, 0.25)]), [kutu(0.4, 0.55, 0.2, 0.15, "1st", kalin=True, maks=70), kutu(0.2, 0.68, 0.2, 0.15, "2nd", kalin=True, maks=70), kutu(0.6, 0.76, 0.2, 0.15, "3rd", kalin=True, maks=70)]),
   tarif="Boş kürsü 1st-2nd-3rd.", beceri="sıra sayıları",
  surum=2)

OY("L4", "OYSS (bağlam)", "zor",
   'Ece talks to her friends after the English quiz:\n"We had a quiz today. I studied every evening last week, so I wasn\'t nervous. I\'m proud of myself!"',
   [P("**Write** why Ece wasn't nervous.", "Because she studied every evening last week.", 2),
    P("**Write** two study tips for your friends.", "Study a little every day. Take short breaks.", 4, "Bir doğru öneri 2 puan.")],
   "Dinlemeden sonuç ve öneri.", uyaran="metin", beceri="dinleme sonrası görüş",
  surum=2)

OY("L1", "OYSS (bağlam)", "kolay",
   'Your teacher is going to play a video called "Our Science Lesson".',
   [P("**Write** three words you expect to hear.", "experiment, microscope, laboratory, test tube (herhangi üçü)", 3, "Her uygun sözcük 1 puan."),
    P("**Write** one question you want the video to answer.", "What do they do in the lab?", 2)],
   "Dinlemeye hazırlık.", uyaran="metin", beceri="dinlemeye hazırlık",
  surum=2)
