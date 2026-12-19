from kit6 import *

DAY = ("My name is Kerem and I'm in 6A. Our lessons start at 8.30. On Mondays, we have two English lessons. In English, we often work in groups "
       "and we act out dialogues. In Science, we do experiments in the lab. I study for an hour every evening. I always check my school bag before I go to bed.")
# 1
Q("R3", "K10 Bağlam", "kolay",
  'Kerem writes a text called "A Day in 6A" for the school website.\n\n**According to Kerem\'s text, what do students often do in English lessons?**',
  "They work in groups and act out dialogues.",
  [("They do experiments in the lab.", "Fen dersinde."),
   ("They check their school bags.", "Kerem yatmadan önce yapıyor."),
   ("They study for an hour.", "Kerem'in akşam rutini.")],
  "Soru, metindeki ilgili cümleyle eşlenir.", "'In English, we often work in groups…'", "Grup çalışması ve canlandırma.",
  g=BELGE("A Day in 6A", DAY, ["kitap_acik", "mikroskop"], kisi="kerem", renk="#D7E8F7"), uyaran="belge", tarif="Kerem'in metni.", beceri="ayrıntı okuma",
  surum=2)
# 2
Q("R3", "K1 Öncüllü", "orta",
  "Kerem's Monday timetable and his evening checklist are on the wall of his room.\n\n**I.** Lessons start at half past eight.\n**II.** Kerem has two English lessons on Mondays.\n**III.** Kerem never checks his bag.\n\n**According to the timetable and the checklist, which of the sentences are correct?**",
  "I and II",
  [("Only I", "II de doğru."),
   ("II and III", "III yanlış: always checks."),
   ("I, II and III", "III yanlış.")],
  "Her yargı metinle karşılaştırılır.", 'Tablo: 1st 8.30 English, 2nd 9.20 English; kontrol listesi: check my school bag – every evening ✓.', "I ve II.",
  g=TABLO(["Kerem · Monday", "Time", "Lesson / Task"], [["1st lesson", "8.30", "English"], ["2nd lesson", "9.20", "English"], ["3rd lesson", "10.10", "Maths"], ["Evening", "9.00 pm", "!okul_cantasi:check my school bag (every evening)"]], renk="#D9F0D3", punto=38), uyaran='tablo', tarif="Kerem'in pazartesi programı (8.30 ve 9.20 İngilizce) ve akşam çanta kontrolü.", beceri="ayrıntı doğrulama",
  surum=2)
# 3
Q("R2", "K2 Ana fikir", "kolay",
  'A colourful poster is on the door of the school lab, and Ece reads it quickly.\n\n**What is the poster for?**',
  "A school science fair",
  [("A music concert", "Mikroskop, deney tüpü ikonları."),
   ("A football tournament", "İlgisiz."),
   ("A book sale", "İlgisiz.")],
  "Başlık ve ikonlar ana fikri verir.", "Science Fair, 15th October, lab.", "Fen fuarı.",
  g=BELGE("6th Grade Science Fair", "**Date:** 15th October\n**Place:** School Lab\n**Time:** 10.00 – 13.00\nShow your experiments!\n250 visitors last year!", ["mikroskop", "erlenmayer"], renk="#D9F0D3"),
  uyaran="belge", tarif="Fen fuarı afişi.", beceri="göz gezdirme",
  surum=2)
# 4
Q("R3", "K8 Sayı okuma", "orta",
  'The science fair team prepares a card with some facts about the fair.\n\n**How many visitors came to the fair last year?**',
  "two hundred and fifty",
  [("two hundred and fifteen", "250 ≠ 215."),
   ("one hundred and fifty", "Basamak hatası."),
   ("twenty-five", "Sıfır unutulmuş.")],
  "Rakam sözcükle eşlenir.", "250 visitors.", "two hundred and fifty.",
  g=BELGE("Science Fair – Facts", "Last year: 250 visitors\nThis year: 30 experiments\nPrize: a new microscope", ["kupa"], renk="#FFF2C2"),
  uyaran="belge", tarif="Fuar bilgi kartı.", beceri="sayı okuma",
  surum=2)
# 5
Q("R3", "K8 Tablo okuma", "orta",
  'Ayşe is new in the class, and she checks the timetable on Wednesday evening.\n\n**Which lesson do students have in the 2nd period on Thursday?**',
  "Science",
  [("English", "Perşembe 1. ders."),
   ("Maths", "Pazartesi 2. ders."),
   ("Art", "Cuma 1. ders.")],
  "Satır (ders saati) ve sütun (gün) kesişimi okunur.", "Thu 2nd: Science.", "Science.",
  g=TABLO(["", "Mon", "Tue", "Wed", "Thu", "Fri"], [["1st", "Turkish", "English", "Maths", "English", "Art"], ["2nd", "Maths", "Science", "Turkish", "Science", "Music"], ["3rd", "P.E.", "Maths", "English", "Turkish", "Maths"]], punto=34, renk="#FFF2C2"),
  uyaran="tablo", tarif="Ders programı.", beceri="tablo okuma",
  surum=2)
# 6
Q("R2", "Grafikli", "orta",
  'The school newsletter writes about 6A\'s reading habits:\n\n"We asked 6A students: How many minutes do you read every day? Ali reads the most. Elif reads less than Ali but more than Can. Defne reads the least."\n\n**Which bar in the graph shows Elif?**',
  "II",
  [("I", "En uzun: Ali."),
   ("III", "Can, Elif'ten az."),
   ("IV", "En kısa: Defne.")],
  "Karşılaştırma ifadeleri çubuk boylarına aktarılır.", "I 50, II 40, III 25, IV 10.", "II Elif.",
  g=CUBUK([50, 40, 25, 10], ["kitap_acik", "kitap_acik", "kitap_acik", "kitap_acik"], 60, 6, adlar=["I", "II", "III", "IV"], baslik="Minutes of reading a day"),
  uyaran="grafik", tarif="Günlük okuma dakikası grafiği.", beceri="metin + grafik",
  surum=2)
# 7
Q("R3", "K7 Sıralama", "orta",
  "Ece writes her study steps for a class poster, but the steps are mixed.\n\n(1) Next, I read my notes again.\n(2) First, I turn off the TV.\n(3) Finally, I answer the test questions.\n(4) Then, I put my books on the desk.\n\n**What is the correct order of Ece's steps?**",
  "2 – 4 – 1 – 3",
  [("1 – 2 – 3 – 4", "First ilk gelir."),
   ("2 – 1 – 4 – 3", "Then, Next'ten önce."),
   ("4 – 2 – 1 – 3", "First en başta.")],
  "Sıra sözcükleri: First, Then, Next, Finally.", "First → Then → Next → Finally.", "2-4-1-3.",
  g=SC(dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_salon", nesneler=[("televizyon", 0.5, 0.75, 0.35)], kisiler=[("ece", "yan_duz", 0.2, 0.6)]),
      dict(bg="ap_yatak_oda", masa=[(0.25, 0.66, 0.5)], nesneler=[("kitap_yigini", 0.5, 0.665, 0.14)]),
      dict(bg="ap_yatak_oda", masa=[(0.35, 0.66, 0.45)], kisiler=[("ece", "yan_oturan", 0.3, 0.56)], nesneler=[("mektup", 0.6, 0.665, 0.08)]),
      dict(bg="ap_yatak_oda", masa=[(0.35, 0.66, 0.45)], kisiler=[("ece", "yan_oturan", 0.3, 0.56)], nesneler=[("kalem", 0.6, 0.665, 0.08)])]), [bant(4, 1, 0.14, ["I", "II", "III", "IV"])], boyut=(1800, 700)),
  tarif="4 panel çalışma adımları.", beceri="sıralama",
  surum=2)
# 8
Q("R1", "K2 Tahmin", "kolay",
  'The class is going to read a text with the title "Our Classroom Rules for Group Work". There is a picture of two students at a group table.\n\n**What will you probably read in the text?**',
  "Listen to your friends and share your ideas.",
  [("Eat your lunch in the canteen.", "Grup çalışması kuralı değil."),
   ("Brush your teeth twice a day.", "İlgisiz."),
   ("Go to bed early.", "İlgisiz.")],
  "Başlık içerik tahminini yönlendirir.", "Group work rules.", "Arkadaşını dinle.",
  g=SC(dict(bg="ap_sinif", masa=[(0.25, 0.64, 0.5)], kisiler=[("ayse", "yan_oturan", 0.18, 0.56), ("yusuf", "yan_oturan", 0.82, 0.56, True)], nesneler=[("pano_bos", 0.5, 0.2, 0.25, "merkez"), ("kitap_acik", 0.42, 0.645, 0.07), ("kalem", 0.58, 0.645, 0.05, "alt", 70)])),
  tarif="Grup masası, arkada pano.", beceri="okumaya hazırlık",
  surum=2)
# 9
Q("R3", "K9 Doğru/Yanlış", "orta",
  'The Science teacher gives 6B a project note.\n\n**Which of the following about the project note is <u>NOT</u> correct?**',
  "Students must finish the project on the 12th of November.",
  [("The project is about plants.", "Notta var."),
   ("Students work in groups of three.", "Notta var."),
   ("Students must bring photos.", "Notta var.")],
  "Olumsuz kökte notla çelişen seçenek.", "Deadline: 21st November.", "12 değil 21.",
  g=BELGE("Project Note – 6B", "Topic: Plants around us\nWork in groups of three.\nBring photos of three plants.\nDeadline: 21st November", ["saksi_bitki", "kamera"], kisi="ogrt_k", renk="#D9F0D3"),
  kt="olumsuz", uyaran="belge", tarif="Proje notu.", beceri="ayrıntı okuma",
  surum=2)
# 10
Q("R3", "K10 E-posta", "orta",
  'Yusuf sends an e-mail to his pen friend Tom about his school week.\n\n**Why does Yusuf like Fridays?**',
  "Because they have Art and he loves painting.",
  [("Because there is no school.", "Cuma okul var."),
   ("Because they have three Maths lessons.", "Pazartesi."),
   ("Because he plays football after school.", "Metinde Salı.")],
  "Neden sorusu because cümlesinden.", "'I like Fridays because we have Art. I love painting.'", "Resim dersi.",
  g=BELGE("To: Tom  |  From: Yusuf", "Hi Tom,\nMy school week is busy. On Mondays we have three Maths lessons! On Tuesdays I play football after school. I like Fridays because we have Art. I love painting. What's your favourite day?\nYusuf", ["boya_paleti"], kisi="yusuf", renk="#E1F0FA"),
  uyaran="belge", tarif="Yusuf'un e-postası.", beceri="neden-sonuç",
  surum=2)
# 11
Q("R4", "K2 En uygun", "orta",
  'At the end of his e-mail, Yusuf asks Tom: "What\'s your favourite day?"\n\n**Which reply is the most suitable?**',
  "My favourite day is Wednesday because we have Science and I love experiments.",
  [("I'm eleven years old.", "Soruyla ilgisiz."),
   ("My favourite colour is green.", "Gün sorulmuş."),
   ("Yes, I do.", "Wh- sorusuna evet/hayır cevabı.")],
  "Okunan metne kişisel yanıt.", "Soru: favourite day.", "Gün + gerekçe.",
  uyaran="metin", uzun=True, beceri="okunana tepki",
  surum=2)
# 12
Q("R3", "K3 Tablo", "zor",
  'A text about 6C says: "In our class, there are 30 students. 12 students come to school by bus, 10 students walk, 5 students come by car and 3 students ride a bike." Ali makes a table from it.\n\n**Which row of Ali\'s table is <u>NOT</u> correct?**',
  "walk – 12",
  [("bus – 12", "Doğru."),
   ("car – 5", "Doğru."),
   ("bike – 3", "Doğru.")],
  "Metinden tabloya aktarma kontrol edilir.", "walk = 10.", "Yürüme satırı yanlış.",
  g=TABLO(["How?", "Students"], [["!otobus:bus", "12"], ["!can_yan_yuruyen:walk", "12"], ["!araba_mavi:car", "5"], ["!bisiklet:bike", "3"]], punto=40), kt="olumsuz", uyaran="tablo", tarif="Ulaşım tablosu.", beceri="metinden tabloya",
  surum=2)
# 13
Q("R2", "K6 Eşleştirme", "orta",
  'Three notices are on the school notice board.\n\nA: "Lab closed on Friday."  B: "Library: 100 new books!"  C: "Art room: bring your brushes."\n\n**Which notice is about painting?**',
  "C",
  [("A", "Laboratuvar."),
   ("B", "Kütüphane."),
   ("A and B", "Resim yalnız C.")],
  "Anahtar sözcük (brushes) eşleşir.", "brushes → painting.", "C.",
  g=SCY(dict(bg="ap_sinif", nesneler=[("pano_bos", 0.5, 0.45, 0.55, "merkez")],
             ham=[lambda W, H: "".join(K.rect(x * W, 0.33 * H, 0.125 * W, 0.3 * H, c, rx=4, sw=2.5) + K.circle((x + 0.0625) * W, 0.345 * H, 9, "#D9534F", sw=2) for x, c in ((0.295, "#FFFFFF"), (0.4375, "#FFF4B8"), (0.58, "#D6EAF8")))]),
       [("metin", (0.3, 0.36, 0.115, 0.26), ["**A**", "Lab closed on Friday."], {"punto": 30, "hiza": "orta", "temiz": False, "aralik": 1.5}),
        ("metin", (0.4425, 0.36, 0.115, 0.26), ["**B**", "Library: 100 new books!"], {"punto": 30, "hiza": "orta", "temiz": False, "aralik": 1.5}),
        ("metin", (0.585, 0.36, 0.115, 0.26), ["**C**", "Art room: bring your brushes."], {"punto": 30, "hiza": "orta", "temiz": False, "aralik": 1.5})],
       [kutu(0.32, 0.25, 0.36, 0.08, "NOTICE BOARD", kalin=True, maks=44)]), tarif="Duyuru panosu.", beceri="göz gezdirme",
  surum=2)
# 14
Q("R1", "K5 Farklı olan", "kolay",
  'Your English book has a text with the title "My Study Routine".\n\n**Which word will you probably <u>NOT</u> read in the text?**',
  "airport",
  [("homework", "Çalışma sözcüğü."),
   ("desk", "Çalışma sözcüğü."),
   ("revise", "Çalışma sözcüğü.")],
  "Başlıkla ilgisiz sözcük elenir.", "Study routine.", "airport.",
  kt="olumsuz", uyaran="metin", beceri="okumaya hazırlık",
  surum=2)
# 15
Q("R3", "Uzun şıklı", "zor",
  'The school website has news about the reading competition:\n\n"Ayşe is the 21st student in the school\'s reading competition list. She reads two books every week. Her friend Ece is the 12th on the list and she reads one book every week. The competition finishes on the 30th of December."\n\n**Which sentence about the news is correct?**',
  "Ayşe reads more books every week than Ece, but Ece is higher on the list.",
  [("Ece reads two books a week and she is the 21st on the list.", "Bilgiler ters."),
   ("The competition finishes on the 13th of December.", "30th."),
   ("Ayşe and Ece read the same number of books every week.", "2 ≠ 1.")],
  "Sıra sayısı ve sayılar karşılaştırılır.", "Ayşe 21st, 2 kitap; Ece 12th, 1 kitap.", "Ayşe çok okur, Ece listede önde.",
  uzun=True, uyaran="metin", beceri="ayrıntılı okuma",
  surum=2)
# 16
Q("R4", "K2 Görüş", "orta",
  'After reading a text about group work, Defne talks to her group.\n\n**How does Defne feel about group work?**',
  "Positive, because she learns and feels more confident.",
  [("Negative, because she feels shy.", "'not shy anymore'."),
   ("Bored, because it is too easy.", "Yok."),
   ("Angry, because friends don't help.", "Yok.")],
  "Okuma sonrası tutum belirlenir.", "Balon: 'Group work helps me learn from my friends. I'm not shy anymore!'", "Olumlu.",
  g=SAHNE_BALON(dict(bg="ap_sinif", kisiler=[("defne", "on_konusan", 0.18, 0.62), ("ali", "yan_oturan", 0.4, 0.55), ("ece", "yan_oturan", 0.7, 0.55, True)], ham=[MASA_HAM(0.33, 0.64, 0.36)], nesneler=[("kitap_acik", 0.5, 0.645, 0.08), ("boya_paleti", 0.6, 0.645, 0.06)]), [(0.3, 0.03, 0.55, 0.26, 0.2, 0.36, "Group work helps me learn from my friends. I'm not shy anymore!")], ad_etiket=[("Defne", 0.18, 0.96)]), tarif='Grup masasında Defne konuşuyor; balonda grup çalışması hakkındaki görüşü.', beceri="okuma sonrası tutum",
  surum=2)
# 17
Q("R3", "K13 Çıkarım", "zor",
  "Can is ill at home today. In the evening, he gets a message from Elif.\n\n**What can we understand from Elif's message?**",
  "Can didn't come to school today and needs to study 16 pages.",
  [("Can is at school today.", "absent."),
   ("The exam is today.", "tomorrow."),
   ("Can needs to study five pages.", "145-160 = 16 sayfa.")],
  "Mesajdan çıkarım ve sayı hesabı.", 'Mesaj (görselde): exam tomorrow; absent today; pages 145 to 160.', "Okula gelmedi, 16 sayfa.",
  g=SOHBET("elif", "can", [("sol", "Can, the Maths exam is tomorrow. You are absent today, so here are the pages: 145 to 160."), ("sol", "Good luck!"), ("sag", "Thanks a lot, Elif!")]),
  uzun=True, tarif="Elif-Can mesajı.", beceri="çıkarım",
  surum=2)
# 18
Q("R2", "K2 Ana fikir", "orta",
  "Ece starts a new post on her blog, and Kerem reads the title and the first sentence quickly.\n\n**What is Ece's blog post mainly about?**",
  "How a student won a spelling competition",
  [("How to cook a cake", "İlgisiz."),
   ("A trip to Ankara", "İlgisiz."),
   ("A new computer game", "İlgisiz.")],
  "Başlık + ilk cümle ana fikri verir.", "Blog (görselde): 'How I Became the 1st in Spelling' / 'I practised ten new words every day…'", "Heceleme yarışması.",
  g=BELGE("Ece's Blog", "**How I Became the 1st in Spelling**\nI practised ten new words every day…", ["kupa"], kisi="ece", renk="#FCE4EC"), uyaran="belge", tarif="Blog başlığı.", beceri="göz gezdirme",
  surum=2)
# 19
Q("R4", "K10 Bağlam", "zor",
  'A student writes a comment under Ece\'s blog:\n\n"Great tips, Ece! I always forget new words. I\'ll write ten words on cards and study them on the bus."\n\n**What is the writer going to do?**',
  "Use word cards and study on the way to school",
  [("Stop learning new words", "Tersi."),
   ("Write a blog about buses", "İlgisiz."),
   ("Join the spelling competition tomorrow", "Söylenmiyor.")],
  "Okunan öneri kişisel plana dönüştürülür.", "'write ten words on cards… on the bus'.", "Kelime kartı.",
  uyaran="metin", beceri="okunanı kendine aktarma",
  surum=2)
# 20
Q("R3", "Görsel seçenek", "orta",
  'Zeynep is reading a sentence in her English book: "Students are working in pairs and using a dictionary."\n\n**Which picture matches the sentence?**',
  "B",
  [("A", "Tek öğrenci."),
   ("C", "Sınıf önünde sunum."),
   ("B and C", "Yalnız B.")],
  "Cümledeki her ayrıntı resimde aranır.", "A tek kişi, B iki kişi kitapla, C sunum.", "B.",
  g=SC(dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(bg="ap_sinif", masa=[(0.25, 0.66, 0.5)], kisiler=[("can", "yan_oturan", 0.3, 0.56)], nesneler=[("kitap_acik", 0.6, 0.665, 0.1)]),
      dict(bg="ap_sinif", masa=[(0.15, 0.66, 0.7)], kisiler=[("can", "yan_oturan", 0.2, 0.56), ("elif", "yan_oturan", 0.8, 0.56, True)], nesneler=[("kitap_acik", 0.5, 0.665, 0.12)]),
      dict(bg="ap_sinif", kisiler=[("elif", "on_gosteren", 0.5, 0.62)])]), [bant(3, 1, 0.14, ["A", "B", "C"])]),
  tarif="3 panel: tek, ikili, sunum.", beceri="metin-resim eşleme",
  surum=2)

# ---------------- OYSS
OY("R3", "OYSS (görselli)", "orta",
   'Ayşe makes a weekly study plan before the exams.',
   [P("**Answer:** When does Ayşe revise English?", "On Tuesdays (and Thursdays).", 2),
    P("**Answer:** How many minutes does she study on Saturday?", "Ninety minutes / one and a half hours.", 2),
    P("**Write** one day she doesn't study.", "Sunday.", 1)],
   "Plan okuma.", g=TABLO(["Day", "Subject", "Minutes"], [["Monday", "Maths", "45"], ["Tuesday", "English", "30"], ["Thursday", "English", "30"], ["Saturday", "Science", "90"], ["Sunday", "–", "0"]], renk="#FCE4EC"),
   uyaran="tablo", tarif="Ayşe'nin çalışma planı.", beceri="tablo okuma",
  surum=2)

OY("R2", "OYSS (görselli)", "kolay",
   'There is a new poster in the school hall, and you read it quickly.',
   [P("**Write** what the event is.", "A book fair.", 2),
    P("**Write** the date and how many books there are.", "On the 18th of November; four hundred books.", 2, "Bir bilgi 1 puan.")],
   "Göz gezdirme.", g=BELGE("Book Fair!", "18th November – School Hall\n400 books for children\nCome and meet the writers!", ["kitap_yigini", "kitaplik"], renk="#FFF2C2"),
   uyaran="belge", tarif="Kitap fuarı afişi.", beceri="göz gezdirme",
  surum=2)

OY("R3", "OYSS (bağlam)", "orta",
   'A text about Kerem\'s school day says:\n"Kerem gets up at 7. He has breakfast and walks to school. In the first lesson, he has English. At lunch, he eats in the canteen. After school, he does homework for an hour."',
   [P("**Write** three things Kerem does before the first lesson.", "He gets up at 7, has breakfast and walks to school.", 3, "Her doğru eylem 1 puan."),
    P("**Write** how long he does his homework.", "For an hour.", 1)],
   "Ayrıntılı okuma.", uyaran="metin", beceri="ayrıntılı okuma",
  surum=2)

OY("R4", "OYSS (görselli)", "zor",
   'Ece shares four study tips on her blog.',
   [P("**Write** which tip is the most useful for you and why.", "Tip 2 is useful for me because I always forget words.", 3, "Seçim var, gerekçe yoksa 1 puan."),
    P("**Write** one more tip of your own.", "Study in a quiet room.", 2)],
   "Okunanı kendine aktarma.", g=BELGE("Ece's Study Tips", "1. Make a plan for the week.\n2. Learn ten new words every day.\n3. Take short breaks.\n4. Sleep early before exams.", ["kum_saati"], kisi="ece", renk="#E8E0F7"),
   uyaran="belge", tarif="Ece'nin çalışma ipuçları.", beceri="okuma sonrası görüş",
  surum=2)

OY("R1", "OYSS (bağlam)", "kolay",
   'Your class is going to read a text called "A Day in the Science Lab".',
   [P("**Write** three words you think you will see.", "experiment, microscope, test tube, goggles (herhangi üçü)", 3, "Her uygun sözcük 1 puan.")],
   "Okumaya hazırlık.", uyaran="metin", beceri="okumaya hazırlık",
  surum=2)
