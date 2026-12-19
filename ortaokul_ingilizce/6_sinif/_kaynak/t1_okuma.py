from kit6 import *

BLOG = ("**My Name is Elif – Plant Monitor of 6C**\nHi! I'm Elif and I'm in 6C. This term, I'm the plant monitor of my class. "
        "Every Monday and Thursday, I water the plants before the first lesson. On Fridays, I open the windows because plants need fresh air. "
        "My friend Can is the board monitor. He cleans the board after every lesson. We love our classroom!")
Q("R3", "K10 Bağlam", "kolay",
  'Elif writes a school blog about her duty in 6C.\n\n**According to her blog, what does Elif do on Mondays?**',
  "She waters the plants before the first lesson.",
  [("She cleans the board after every lesson.", "Bu Can'ın görevi."),
   ("She opens the windows for fresh air.", "Bunu Cuma günleri yapıyor."),
   ("She gives out the books.", "Metinde yok.")],
  "Gün-görev eşlemesi metinden bulunur.", "Monday and Thursday → water the plants.", "Pazartesi bitki sular.",
  g=BELGE("Elif's School Blog", BLOG, ["saksi_bitki", "sulama_kabi"], kisi="elif"), uyaran="belge", tarif="Elif'in blog sayfası.", beceri="ayrıntı okuma",
  surum=2)

Q("R3", "K1 Öncüllü", "orta",
  'Ms Kaya hangs a duty chart on the wall of 6C.\n\n**I.** Elif is in 6C.\n**II.** Can cleans the board once a week.\n**III.** Elif opens the windows on Fridays.\n\n**According to the duty chart, which of the sentences above are correct?**',
  "I and III",
  [("Only I", "III de doğru."),
   ("I and II", "Can tahtayı her dersten sonra siler."),
   ("I, II and III", "II yanlış.")],
  'Her yargı çizelgedeki satırla karşılaştırılır.', 'Başlık 6C; Can: after every lesson; Elif: open the windows – Fridays.', 'I ve III doğru.',
  g=TABLO(["Student (6C)", "Duty", "When?"], [["Elif", "water the plants", "Mon and Thu"], ["Elif", "open the windows", "Fridays"], ["Can", "clean the board", "after every lesson"], ["Ece", "give out the books", "Tuesdays"]], ikon_sutun=["elif_on_duz", "elif_on_duz", "can_on_duz", "ece_on_duz"], renk="#D9F0D3", punto=40), uyaran='tablo', tarif='6C görev çizelgesi: öğrenci portresi, görev, gün.', beceri="ayrıntı doğrulama",
  surum=2)

Q("R2", "K2 Ana fikir", "kolay",
  'The students of 6A are getting ready for a special day, and they put a poster in the school corridor.\n\n**What is the poster mainly about?**',
  "A Republic Day ceremony at school",
  [("A school trip to a museum", "Posterde gezi bilgisi yok."),
   ("A chess tournament in the library", "Program bayram töreni."),
   ("A Teachers' Day party in the classroom", "Tarih 29 Ekim; bayrak teması.")],
  "Hızlı okumada başlık, tarih ve resim ana fikri verir.", "29 October, flag, ceremony program.", "Cumhuriyet Bayramı töreni.",
  g=BELGE("29th October – Republic Day Ceremony", "**Schoolyard, 9.00 – 11.00**\n9.00 Flag ceremony and National Anthem\n9.30 Poems by 6A students\n10.00 Music show by the school choir\n10.30 Red and white balloons\n11.00 Prizes for the best posters", ["turk_bayragi", "balonlar"], renk="#F6C9C9"),
  uyaran="belge", tarif="Tören programı afişi.", beceri="göz gezdirme (skimming)",
  surum=2)

Q("R3", "K8 Program okuma", "orta",
  "Defne's grandparents arrive at the schoolyard at half past nine on 29th October.\n\n**According to the ceremony timeline, what do they watch at that time?**",
  "Students from 6A read poems.",
  [("The school choir gives a music show.", "Bu 10.00'da."),
   ("Students get prizes for posters.", "Bu 11.00'de."),
   ("Everybody sings the National Anthem.", "Bu 9.00'da.")],
  'Saat ifadesi (half past nine) zaman şeridindeki 9.30 kadranıyla eşlenir.', 'Şerit: 9.00 bayrak, 9.30 6A şiir, 10.00 koro, 10.30 balon, 11.00 ödül.', '6A şiir okur.',
  g=SERIT([((9, 0), "turk_bayragi", "Flag ceremony and National Anthem"), ((9, 30), "parsomen", "Poems by 6A students"), ((10, 0), "davul_zurna", "Music show by the school choir"), ((10, 30), "balonlar", "Red and white balloons"), ((11, 0), "kupa", "Prizes for the best posters")], baslik="Republic Day Ceremony · Schoolyard", renk="#FBE3E3", H=820),
  uyaran='grafik', tarif='Saat kadranlı tören zaman şeridi (5 adım).', beceri="belge okuma (saat)",
  surum=2)

Q("R3", "K7 Sıralama", "orta",
  "Defne tells us about her morning in four sentences.\n\n(1) I go to school by school bus.\n(2) I wake up at seven o'clock.\n(3) I buy a sandwich in the canteen.\n(4) I listen to my teacher in the classroom.\n\n**Which order of the sentences matches pictures I–IV?**",
  "2 – 1 – 4 – 3",
  [("1 – 2 – 3 – 4", "Önce uyanır; servis ikinci."),
   ("2 – 1 – 3 – 4", "III sınıf, IV kantin."),
   ("2 – 4 – 1 – 3", "Servis sınıftan önce.")],
  "Resim sırası günün akışıdır; cümleler resimlere eşlenir.", "I uyanma (saat 7), II servis, III sınıf, IV kantin.", "2-1-4-3.",
  g=TB("ING6_T1R_G12", ["I", "II", "III", "IV"]), tarif="4 panel: Defne uyanıyor, servis, sınıf, kantin.", beceri="olay sırası",
  surum=2)

Q("R1", "K2 Tahmin", "kolay",
  'Before a reading lesson, Ms Kaya shows 6A a poster with four signs.\n\n**What will the reading text most probably be about?**',
  "Things we mustn't do in the classroom",
  [("Our favourite food in the canteen", "Yiyecek yasak işaretli."),
   ("How to play football", "Top yasak işaretinde."),
   ("A new mobile phone", "Telefon da yasaklı; reklam değil.")],
  "Okuma öncesi resim/işaretler içerik tahmini sağlar.", "4 yasak işareti: telefon, yiyecek, top, çöp.", "Sınıf kuralları (yasaklar).",
  g=ILAN("6A Classroom Rules", "1. Don't use your phone in class.\n2. Don't eat in the classroom.\n3. Don't play ball in the classroom.\n4. Don't bring crisps or fizzy drinks.", sahne=dict(bg="ap_sinif", kisiler=[("ogrt_k", "on_gosteren", 0.5, 0.8)]), renk="#F6C9C9", alt="Thank you, 6A!"), tarif='Sınıf kuralları afişi: öğretmen resmi ve dört yasak cümlesi.', beceri="okumaya hazırlık",
  surum=2,
  uyaran='belge')

Q("R3", "K9 Doğru/Yanlış", "orta",
  "Before school, Defne finds four notes from her mum on the fridge.\n\n**Which sentence about Mum's notes is <u>NOT</u> correct?**",
  "Defne must take her lunch box to the library.",
  [("Defne must get up at seven.", "Notta var."),
   ("Defne mustn't forget her school bag.", "Notta var."),
   ("Mum wants Defne to eat breakfast.", "Notta var.")],
  "Notlardaki bilgilerle çelişen seçenek aranır.", "Notlar: saat 7 kalk, çanta, beslenme çantası okula, kahvaltı.", "Beslenme çantası okula götürülür; kütüphane değil.",
  g=BELGE("Notes from Mum", "• Get up at 7 o'clock, Defne!\n• Don't forget your school bag.\n• Take your lunch box to school.\n• Eat your breakfast. It's on the table.\nLove, Mum", ["saat_duvar", "beslenme_cantasi"], kisi="anne", renk="#FFE7C2"),
  kt="olumsuz", uyaran="belge", tarif="Anneden not kâğıdı.", beceri="ayrıntı okuma",
  surum=2)

Q("R2", "Grafikli", "orta",
  'This year, 100 students at Atatürk Middle School joined clubs. The school newsletter says:\n\n"Chess is the most popular club. Music is second. Fewer students joined the football club than the art club."\n\n**Which bar in the graph shows the art club?**',
  "III",
  [("I", "En yüksek çubuk satranç."),
   ("II", "İkinci yüksek müzik."),
   ("IV", "En kısa çubuk futbol; futbol sanattan az.")],
  "Metindeki sıralama ifadeleri grafikle eşlenir.", "Çubuklar: I 40, II 25, III 20, IV 15; futbol sanattan az.", "Sanat III (20).",
  g=CUBUK([40, 25, 20, 15], None, 50, 5, adlar=["I", "II", "III", "IV"], baslik="School Clubs"),
  uyaran="grafik", tarif="Kulüp çubuk grafiği; ikonlar ve I-IV.", beceri="metin + grafik",
  surum=2)

Q("R3", "K10 E-posta", "orta",
  'Can sends an e-mail to his cousin Mert about his school days.\n\n**Why does Can get up early on Wednesdays?**',
  "Because he is on duty and opens the classroom.",
  [("Because the school bus comes at six.", "Servis 7.45'te."),
   ("Because he has a football match.", "Maç Cumartesi."),
   ("Because he goes to the library before school.", "Metinde yok.")],
  "Neden sorusu 'because' cümlesinden cevaplanır.", "'On Wednesdays I get up at 6.30 because I'm on duty. I open the classroom.'", "Nöbetçi olduğu için.",
  g=BELGE("To: Mert  |  From: Can", "Hi Mert,\nHow are you? My school starts at 8.30. I usually get up at 7 and the school bus comes at 7.45. On Wednesdays I get up at 6.30 because I'm on duty. I open the classroom and clean the board. On Saturdays, I have a football match. Write soon!\nCan", ["saat_duvar"], kisi="can", renk="#D7E8F7"),
  uyaran="belge", tarif="E-posta penceresi.", beceri="neden-sonuç okuma",
  surum=2)

Q("R4", "K2 En uygun", "zor",
  'Can tells his cousin Mert: "I\'m on duty on Wednesdays. I open the classroom and clean the board." Mert wants to write back to him.\n\n**Which reply from Mert is the most suitable?**',
  "Hi Can! Being on duty sounds fun. At my school, I'm the plant monitor.",
  [("Hi Can! I'm sorry, I can't come to your birthday party.", "E-postada parti yok."),
   ("Hi Can! My favourite food is pizza.", "Konuyla bağı yok."),
   ("Hi Can! Where do you live?", "E-posta okul rutini hakkında; yanıt konuya değinmeli.")],
  "Okunan metne kişisel tepki, metnin konusuyla ilişkili olmalı.", "Can'ın e-postası: okul rutini ve nöbet.", "Kendi görevini paylaşan yanıt.",
  uyaran="metin", beceri="okunan metne kişisel tepki", uzun=True,
  surum=2)

Q("R3", "K3 Tablo", "zor",
  'Four students are in the eco-team of the school. A text about the team says:\n\n"Zeynep collects paper on Mondays. Emre collects plastic bottles on Tuesdays. Defne doesn\'t collect anything; she makes posters. Ali collects glass on Fridays."\n\nKerem puts the information in a table.\n\n**Which row in Kerem\'s table is <u>NOT</u> correct?**',
  "Defne – plastic – Tuesday",
  [("Zeynep – paper – Monday", "Doğru."),
   ("Emre – plastic – Tuesday", "Doğru."),
   ("Ali – glass – Friday", "Doğru.")],
  "Metin bilgisi tabloya aktarılarak karşılaştırılır.", "Defne poster yapıyor, toplamıyor.", "Defne satırı yanlış.",
  g=TABLO(["Student", "Material", "Day"], [["Zeynep", "paper", "Monday"], ["Emre", "plastic", "Tuesday"], ["Defne", "plastic", "Tuesday"], ["Ali", "glass", "Friday"]],
          ikon_sutun=["zeynep_on_duz", "emre_on_duz", "defne_on_duz", "ali_on_duz"], renk="#D9F0D3"), kt="olumsuz", uyaran="tablo", tarif="Eko takım tablosu.", beceri="metinden tabloya aktarma",
  surum=2)

Q("R2", "Görsel seçenek", "kolay",
  'The students of 6B write a card to their teacher:\n\n"Dear Ms Aydın, thank you for teaching us with love. You are the best! Happy 24th November! – 6B"\n\n**Which picture shows the special day of the card?**',
  "II",
  [("I", "Bayrak töreni; kart öğretmene teşekkür."),
   ("III", "Spor sahası; bağlam yok."),
   ("IV", "Doğum günü pastası; tarih 24 Kasım Öğretmenler Günü.")],
  "Kartın amacı (öğretmene teşekkür) resimle eşlenir.", "24 Kasım, öğretmen, teşekkür.", "II: öğrenciler öğretmene hediye veriyor.",
  g=SC(dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_okul_bahce", nesneler=[("turk_bayragi", 0.5, 0.35, 0.35, "merkez")], kisiler=[("ece", "on_duz", 0.5, 0.45)]),
      dict(bg="ap_sinif", kisiler=[("ogrt_k", "yan_duz", 0.7, 0.66, True), ("ece", "yan_duz", 0.3, 0.5)], nesneler=[("hediye_kutusu", 0.5, 0.6, 0.14)]),
      dict(bg="ap_park", kisiler=[("kerem", "yan_kosan", 0.4, 0.55)], nesneler=[("top", 0.7, 0.97, 0.1)]),
      dict(bg="ap_salon", kisiler=[("yusuf", "on_mutlu", 0.35, 0.55)], nesneler=[("kek", 0.7, 0.75, 0.15)])]), [bant(4, 1, 0.14, ["I", "II", "III", "IV"])], boyut=(1800, 700)),
  tarif="4 panel: bayrak, öğretmene hediye, koşu, pasta.", beceri="metin-resim eşleme",
  surum=2)

Q("R1", "K5 Farklı olan", "kolay",
  'Kerem\'s English book has a new text with the title "My Duties at School".\n\n**Which word will Kerem probably <u>NOT</u> see in the text?**',
  "holiday",
  [("monitor", "Görev metinlerinde 'monitor' geçer."),
   ("responsible", "Sorumluluk anlatılır."),
   ("tidy", "Sınıfı toplamak görevdir.")],
  "Başlık okunacak metnin sözcüklerini öngörmeye yardım eder.", "Başlık: My Duties at School.", "'holiday' görevle ilgisiz.",
  kt="olumsuz", uyaran="metin", beceri="okumaya hazırlık (başlık)",
  surum=2)

Q("R3", "Uzun şıklı", "zor",
  'The school newspaper prints an article about 29th October:\n\n"On 29th October, our school celebrated Republic Day. Students decorated the classrooms with red and white flags. Defne from 6A read a poem about Atatürk. After the ceremony, the school choir sang songs and the younger students released red balloons."\n\n**Which of the following is correct according to the article?**',
  "Students put flags in the classrooms before the celebration.",
  [("Defne sang songs with the school choir after the ceremony.", "Defne şiir okudu; şarkıyı koro söyledi."),
   ("The younger students read poems about Atatürk.", "Şiiri Defne okudu."),
   ("The choir released white balloons before the ceremony.", "Balonları küçükler, törenden sonra ve kırmızı.")],
  "Uzun şıklarda kişi-eylem-zaman ayrıntıları tek tek kontrol edilir.", "decorated with flags; Defne poem; choir songs; younger students balloons.", "Sınıfları bayraklarla süslediler.",
  g=TBY("ING6_T1R_G03", [("baslik", (0.12, 0.06, 0.759, 0.079), "OUR SCHOOL NEWS", {"punto": 80}), ("metin", (0.61, 0.2, 0.28, 0.33), ["**Republic Day at Our School**", "29th October", "Photo: Defne and Can in the school garden"], {"punto": 40, "aralik": 1.4}), ("metin", (0.11, 0.57, 0.38, 0.36), ["On 29th October, our school celebrated Republic Day. Students decorated the classrooms with red and white flags. Defne from 6A read a poem about Atatürk."], {"punto": 44, "aralik": 1.35, "dikey": "ust"}), ("metin", (0.51, 0.57, 0.38, 0.36), ["After the ceremony, the school choir sang songs and the younger students released red balloons. Everybody had a great day!"], {"punto": 44, "aralik": 1.35, "dikey": "ust"})]), uyaran="belge", uzun=True, tarif="Okul gazetesi: 29 Ekim törenini gösteren fotoğraf.", beceri="ayrıntılı okuma",
  surum=2)

Q("R4", "K2 Görüş", "orta",
  "Three students write comments under an online text about school roles.\n\n**What is Zeynep's opinion in her comment?**",
  "Duties help students to make the school a better place.",
  [("Students shouldn't help teachers.", 'Kimsenin yorumunda yok.'),
      ('Only teachers should clean the school.', "Emre'nin yorumuyla da çelişir; Zeynep herkes görev almalı diyor."),
      ('Duties are boring and difficult.', "Bu Ali'nin görüşü, Zeynep'in değil.")],
  "Okuma sonrası görüş metindeki gerekçeyle tutarlıdır.", "Zeynep'in yorumu: 'every student should have a duty ... cleaner and happier'. Ali'nin yorumu sıkıcı der (çeldirici).", "Görevler okulu iyileştirir.",
  g=BELGE("Comments · School Roles", "**Zeynep (6B):**\nI think every student should have a duty. When we help, our school becomes cleaner and happier.\n**Ali (6A):**\nDuties are boring. I don't like cleaning the board.\n**Emre (6C):**\nI help the cleaner after lunch. It's fun!", ["kitap_acik"], kisi="zeynep", renk="#E5DCF5"),
  tarif='Çevrim içi yorum sayfası: Zeynep, Ali, Emre.', beceri="okuma sonrası görüş",
  surum=2,
  uyaran='belge')

Q("R3", "K8 Tablo okuma", "orta",
  'Class 6B gets a new timetable at the start of the term.\n\n**On which day do they have both Science and Music?**',
  "Wednesday",
  [("Monday", "Pazartesi müzik yok."),
   ("Tuesday", "Salı fen yok."),
   ("Friday", "Cuma fen yok.")],
  "Tabloda iki ders aynı sütunda aranır.", "Wed: Science, Music.", "Çarşamba.",
  g=TABLO(["", "Mon", "Tue", "Wed", "Thu", "Fri"], [["1st", "English", "Maths", "Science", "Turkish", "Art"], ["2nd", "Maths", "Music", "Music", "Science", "P.E."], ["3rd", "Science", "Turkish", "Maths", "English", "English"]], punto=34),
  uyaran="tablo", tarif="6B haftalık ders programı.", beceri="tablo okuma",
  surum=2)

Q("R2", "K6 Eşleştirme", "orta",
  'Kerem loves books and wants to help at school. There are three notices on the school board:\n\nNotice 1: "Chess Club – every Tuesday at 3.30 in Room 12."\nNotice 2: "Library helpers needed! Talk to Ms Kaya."\nNotice 3: "Clean School Week: bring a bag for rubbish."\n\n**Which notice is the best for Kerem?**',
  "Notice 2",
  [("Notice 1", "Satranç kulübü; kitapla ilgili değil."),
   ("Notice 3", "Temizlik haftası."),
   ("None of them", "Notice 2 kitap seven için uygun.")],
  "Hızlı okumada okur ihtiyacıyla duyuru eşlenir.", "Library helpers.", "Duyuru 2.",
  g=SC(dict(bg="ap_sinif", nesneler=[("pano_bos", 0.5, 0.5, 0.55, "merkez")], kisiler=[("ali", "yan_gosteren", 0.15, 0.6)]),
        [kutu(0.39, 0.275, 0.22, 0.045, "NOTICE BOARD", kalin=True, maks=27, ic=0.04), kutu(0.302, 0.375, 0.08, 0.15, "1\nChess Club", kalin=True, maks=24, ic=0.02),
         kutu(0.413, 0.45, 0.08, 0.15, "2\nLibrary helpers", kalin=True, maks=24, ic=0.02), kutu(0.545, 0.53, 0.08, 0.14, "3\nClean School Week", kalin=True, maks=24, ic=0.02)]),
  tarif="Okul panosu önünde Ali.", beceri="göz gezdirme",
  surum=2)

Q("R3", "K13 Çıkarım", "zor",
  "After the Maths exam, Emre's teacher Mr Demir leaves him a note.\n\n**What can we understand from Mr Demir's note?**",
  "Emre was fifteen minutes late for school.",
  [("Emre came to school early.", "8.45 > 8.30; geç kaldı."),
   ("The Maths exam started at 8.45.", "Sınav 8.30'da başladı."),
   ("Mr Demir is happy with Emre.", "Uyarı mesajı.")],
  "Saatler arasındaki fark çıkarımla hesaplanır.", "8.30 zil, 8.45 geldi.", "15 dakika gecikti.",
  g=BELGE("Message from Mr Demir", "Emre,\nThe bell rings at **8.30** but you came at **8.45** today.\nYou missed the first ten minutes of the Maths exam.\nPlease be at school on time.\n– Mr Demir", ["saat_duvar", "okul_zili"], kisi="ogrt_e", renk="#E6E0F8"),
  uyaran="belge", tarif="Öğretmen notu: zil 8.30, Emre 8.45'te geldi.", beceri="çıkarım",
  surum=2)

Q("R4", "K10 Bağlam", "zor",
  'After reading Elif\'s blog, a student from 6D writes a comment:\n\n"I want to be a plant monitor, too, but my classroom has no plants. Maybe I can bring a plant from home and ask my teacher."\n\n**What does the writer want to do?**',
  "Bring a plant to the classroom and take care of it",
  [("Write a new blog about Elif", "Amacı bu değil."),
   ("Buy flowers for his teacher's birthday", "Doğum günü yok."),
   ("Stop reading blogs about school", "Metinle ilgisiz.")],
  "Okunan metinden kendine aktarım yapılır.", "'bring a plant from home'.", "Sınıfa bitki getirip bakmak.",
  uyaran="metin", beceri="okunan metni kendine aktarma", uzun=True,
  surum=2)

Q("R1", "K2 Tahmin", "orta",
  'Zeynep\'s story "A Busy Morning" begins with a picture.\n\n**Which sentence will you probably read in the story?**',
  "Zeynep gets on the school bus at half past seven.",
  [("Zeynep sleeps until noon on school days.", "Resimde sabah servisi ve saat 7.30 var."),
   ("Zeynep is swimming in the sea.", "Deniz yok."),
   ("Zeynep is having dinner with her family.", "Akşam yemeği sahnesi değil.")],
  "Resimdeki saat ve nesneler okunacak metni tahmin ettirir.", "Servis, saat 7.30, sırt çantası.", "Servise 7.30'da biner.",
  g=SC(dict(bg="ap_sehir", arka_nesne=[("okul_servisi", 0.68, 0.95, 0.38)], kisiler=[("zeynep", "yan_kosan", 0.3, 0.55)], ham=[lambda W, H: K.circle(0.12 * W, 0.15 * H, 0.12 * H, "#FFFFFF", sw=3) + K.saat_kadran(0.12 * W, 0.15 * H, 0.2 * H, 7, 30)])), tarif="Şehirde Zeynep servise koşuyor; köşede saat 7.30.", beceri="okumaya hazırlık (resim)",
  surum=2)

# ---------------- OYSS
OY("R3", "OYSS (görselli)", "orta",
   'Ayşe writes about her Monday in her diary.',
   [P("**Answer:** What time does Ayşe get up?", "At seven o'clock.", 2),
    P("**Answer:** What is her duty at school?", "She is the library monitor / She helps in the library.", 2),
    P("**Write** one thing she does after school.", "She plays volleyball / does her homework.", 2)],
   "Günlük metninden ayrıntılar bulunur.",
   g=BELGE("Ayşe's Diary – Monday", "I get up at seven o'clock and have breakfast with my family. School starts at 8.30. This week I am the library monitor, so I help Ms Kaya at lunch break. After school, I play volleyball and then I do my homework.", ["kitap_yigini"], kisi="ece", renk="#FCE4EC"),
   uyaran="belge", tarif="Ayşe'nin günlük sayfası.", beceri="ayrıntı okuma",
  surum=2)

OY("R2", "OYSS (görselli)", "kolay",
   'Ms Kaya hangs a classroom duties poster on the wall. Each line on the poster shows a duty.',
   [P("**Write** the four duties on the poster.", "sweep the floor, water the plants, put the rubbish in the bin / recycle, give out the books", 4, "Her doğru görev 1 puan."),
    P("**Write** which duty you want and why.", "I want to water the plants because I like flowers.", 2, "Görev var, gerekçe yoksa 1 puan.")],
   "Afişteki ikonlardan görevler hızlıca çıkarılır.", g=TBY("ING6_T1R_G02", AFIS_SATIR("CLASSROOM DUTIES", ["Sweep the floor.", "Water the plants.", "Put the rubbish in the bin.", "Give out the books."])), tarif="Sınıf görev afişi: süpürge, sulama, çöp, kitap ikonlu satırlar.", beceri="göz gezdirme",
  surum=2)

OY("R3", "OYSS (tablo)", "orta",
   'A short text about 6A says:\n"Four students have duties this week. Ali waters the plants on Monday. Elif cleans the board on Tuesday. Kerem collects the rubbish on Wednesday. Ece gives out the books on Thursday."\nComplete the table with the information in the text.',
   [P("**Complete** the table: Student – Duty – Day (four rows).", "Ali – water the plants – Monday; Elif – clean the board – Tuesday; Kerem – collect the rubbish – Wednesday; Ece – give out the books – Thursday.", 8, "Her doğru satır 2 puan.")],
   "Metinden tabloya aktarma.", g=TABLO(["Student", "Duty", "Day"], [["Ali", "", ""], ["Elif", "", ""], ["Kerem", "", ""], ["Ece", "", ""]], ikon_sutun=["ali_on_duz", "elif_on_duz", "kerem_on_duz", "ece_on_duz"], renk="#FFF2C2"),
   uyaran="tablo", tarif="Boş görev tablosu.", beceri="metinden tabloya",
  surum=2)

OY("R1", "OYSS (bağlam)", "kolay",
   'Your class is going to read a text titled "A Special Day at Our School: 29th October".',
   [P("**Write** three words you think you will read in the text.", "flag, ceremony, Republic, poem, celebrate (herhangi üçü)", 3, "Her uygun sözcük 1 puan."),
    P("**Write** one question you want the text to answer.", "What do students do on Republic Day?", 2)],
   "Okuma öncesi tahmin.", uyaran="metin", beceri="okumaya hazırlık",
  surum=2)

OY("R4", "OYSS (görselli)", "zor",
   'The newspaper of Atatürk Middle School has an article about the Republic Day ceremony:\n"Students decorated the school with flags. Defne read a poem and the choir sang songs. Everybody was proud."',
   [P("**Write** two things students did on Republic Day.", "They decorated the school with flags. Defne read a poem. / The choir sang songs.", 4, "Bir doğru bilgi 2 puan."),
    P("**Write** what you do at your school on Republic Day (two sentences).", "We sing the National Anthem. We wear red and white.", 4, "Bir doğru cümle 2 puan.")],
   "Okunan metin kişisel deneyimle ilişkilendirilir.",
   g=SC(dict(bg="ap_sahne", nesneler=[("turk_bayragi", 0.5, 0.25, 0.3, "merkez"), ("bayrak_dizisi", 0.2, 0.12, 0.1, "merkez"), ("bayrak_dizisi", 0.8, 0.12, 0.1, "merkez")], kisiler=[("defne", "on_konusan", 0.5, 0.5), ("ali", "arka", 0.2, 0.4), ("elif", "arka", 0.8, 0.4)])),
   tarif="Sahnede Defne şiir okuyor; bayraklar.", beceri="okuma sonrası aktarım",
  surum=2)
