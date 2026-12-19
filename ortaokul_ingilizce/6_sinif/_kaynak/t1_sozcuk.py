from kit6 import *

Q("V1", "K8 Resim ↔ sözcük", "kolay",
  'Ms Kaya is preparing word cards for a vocabulary game. Each card has a number.\n\n**Which word goes with card 1?**',
  "broom",
  [("bell", "Zil resim 5."),
   ("bin", "Çöp kutusu resim 3."),
   ("watering can", "Sulama kabı resim 2.")],
  "Numaralı nesne adıyla eşlenir.", "1 süpürge, 2 sulama kabı, 3 çöp kutusu, 4 kitap yığını, 5 zil.", "1 = broom.",
  g=TBY("ING6_T1V_G01", [("boya", (0.033 + c * 0.25, y - 0.008, 0.184, 0.066)) for c in range(4) for y in (0.401, 0.901)], numara=(8, 4)), tarif="2×4 numaralı görev nesneleri ızgarası.", beceri="nesne adı",
  surum=2)

Q("V1", "K6 Eylem ↔ ifade", "kolay",
  'Four students are doing their classroom duties in pictures I–IV.\n\n**Which picture shows "give out the books"?**',
  "IV",
  [("I", "Bitki sulama."),
   ("II", "Süpürme."),
   ("III", "Çöp atma.")],
  "Eylem ifadesi resimle eşlenir.", "I water, II sweep, III throw rubbish, IV books.", "IV.",
  g=TB("ING6_T1V_G02", ["I", "II", "III", "IV"]), tarif="4 panel görev eylemleri.", beceri="eylem öbeği",
  surum=2)

Q("V1", "K8 Boşluk doldurma", "kolay",
  "It is the end of the lesson, and Mr Demir is talking to Can in front of the board.\n\n**Which word completes Mr Demir's sentence in the speech bubble?**",
  "clean",
  [("water", "Tahta sulanmaz."),
   ("ring", "Zil çalınır, tahta değil."),
   ("give out", "Dağıtılan kitaptır.")],
  "Fiil-nesne eşdizimi: clean the board.", "the board.", "clean.",
  g=SC(dict(bg="ap_sinif", kisiler=[("ogrt_e", "yan_gosteren", 0.2, 0.72), ("can", "yan_duz", 0.6, 0.56, True)], balon=[(0.3, 0.03, 0.45, 0.2, 0.25, 0.3)]),
       [balon(0.3, 0.03, 0.45, 0.2, "Can, please ______ the board.")]), tarif="Öğretmen Can'a tahtayı gösteriyor.", beceri="eşdizim",
  surum=2)

Q("V1", "K8 Saat ↔ ifade", "orta",
  'Kerem\'s little sister is learning to tell the time with eight clock cards.\n\n**Which clock shows "half past twelve"?**',
  "5",
  [("3", "8.30."),
   ("2", "7.30."),
   ("6", "3.00.")],
  "half past = buçuk.", "Saatler: 1 7.00, 2 7.30, 3 8.30, 4 10.00, 5 12.30, 6 3.00, 7 4.30, 8 9.00.", "5 numaralı saat.",
  g=TBY("ING6_T1V_G03", [("boya", (0.033 + c * 0.25, y - 0.008, 0.184, 0.066)) for c in range(4) for y in (0.401, 0.901)], numara=(8, 4)), tarif="2×4 numaralı saat ızgarası.", beceri="saat ifadesi",
  surum=2)

Q("V1", "K8 Kişi ↔ rol", "orta",
  'Four students wear badges for their school roles. Each badge has a symbol of the duty.\n\n**Which student is the "recycling monitor"?**',
  "the third student",
  [("the first student", "Rozetinde okul (başkan)."),
   ("the second student", "Rozetinde kitap (kütüphane)."),
   ("the fourth student", "Rozetinde sulama (bitki).")],
  "Rozet ikonu rol sözcüğüyle eşlenir.", "Rozetler: okul, kitap, çöp, sulama.", "Üçüncü öğrenci.",
  g=TBY("ING6_T1V_G04", [("baslik", (0.045 + i * 0.25, 0.831, 0.159, 0.069), t, {"punto": 44}) for i, t in enumerate(["1st", "2nd", "3rd", "4th"])]), tarif="4 öğrenci portresi ve rol rozetleri.", beceri="rol sözcükleri",
  surum=2)

Q("V1", "K5 Farklı olan", "orta",
  'In a word game, there are three rows of pictures, and each row has an odd one out.\n\n**In which row is the odd one out a kind of food?**',
  "In the first row",
  [("In the second row", "İkinci satır kutlama nesneleri; farklı olan yiyecek değil."),
   ("In the third row", "Üçüncü satır zaten yiyecekler."),
   ("In none of the rows", "Birinci satırda görev nesneleri arasında yiyecek var.")],
  "Her satırın kategorisi bulunur, farklı olan belirlenir.", "1: görev nesneleri + bir yiyecek; 2: kutlama + bir farklı; 3: yiyecek + bir farklı.", "Birinci satır.",
  g=TB("ING6_T1V_G06"), tarif="3 satır × 4: farklı olanı bul.", beceri="kategori", kt="olumlu",
  surum=2)

Q("V1", "K3 Kategori", "kolay",
  'Zeynep is making a word web for her English notebook. She draws pictures around a word in the centre.\n\n**Which word can Zeynep write in the centre of the web?**',
  "celebration",
  [("homework", "Dallar balon, konfeti, hediye."),
   ("breakfast", "Yiyecek ağı değil."),
   ("classroom duties", "Görev nesneleri yok.")],
  "Dallardaki ortak kavram merkez sözcüktür.", "Bayrak, balon, konfeti, davul-zurna, hediye, kek.", "celebration.",
  g=TB("ING6_T1V_G08"), tarif="Kutlama sözcük ağı.", beceri="kavram ağı",
  surum=2)

Q("V1", "K6 Eşleştirme", "orta",
  "Ali's morning starts at home and ends at the school bus in pictures I–III.\n\n**Which expressions match the pictures?**",
  "I: wake up   II: have breakfast   III: walk to the bus",
  [("I: have breakfast   II: wake up   III: walk to the bus", "Sıra karışık."),
   ("I: wake up   II: go to bed   III: have lunch", "Akşam ve öğle yok."),
   ("I: get dressed   II: brush teeth   III: do homework", "Resimlerde yok.")],
  "Her panel bir rutin ifadesi.", "I saat 7 ayakta, II sandviç-süt, III servise yürüme.", "wake up / have breakfast / walk to the bus.",
  g=TB("ING6_T1V_G10", ["I", "II", "III"]), tarif="3 panel sabah rutini.", beceri="rutin ifadeleri", uzun=True,
  surum=2)

Q("V1", "K8 Kişi ↔ meslek", "orta",
  'There are six people who work at the school. Each portrait has a small object under it.\n\n**Who sells sandwiches in the school canteen?**',
  "the shopkeeper",
  [("the cleaner", "Temizlik görevlisi."),
   ("the school nurse", "Revirde çalışır."),
   ("the teacher", "Ders verir.")],
  "Okul çalışanı rol sözcüğüyle eşlenir.", "Portreler: öğretmenler, işçi, esnaf, doktor, dede.", "Kantinci = esnaf.",
  g=SC(dict(ham=[lambda W, H: "".join(K.rect(c * W / 3 + 10, r * H / 2 + 10, W / 3 - 20, H / 2 - 20, "#FFFFFF", rx=16, sw=3) +
                                             K.ikon(a + "_on_duz")(c * W / 3 + W / 6, r * H / 2 + H * 0.21, H * 0.3) +
                                             K.ikon(n)(c * W / 3 + W / 6, r * H / 2 + H * 0.42, H * 0.11)
                                             for i, (a, n) in enumerate(zip(["ogrt_k", "ogrt_e", "isci", "esnaf", "doktor", "dede"],
                                                                            ["kitap_acik", "cetvel", "supurge_cocuk", "sandvic", "ilac_seti", "okul_zili"]))
                                             for r, c in [divmod(i, 3)])])), tarif="Okul çalışanları portre ızgarası.", beceri="okul çalışanları",
  surum=2)

Q("V1", "K6 Nesne ↔ kutu", "orta",
  'The eco-team puts three recycling bins in the school corridor.\n\n"We put old newspapers and books in the ______ bin."\n\n**Which word completes the eco-team\'s sentence?**',
  "paper",
  [("glass", "Şişeler için."),
   ("plastic", "Meyve suyu kutusu için."),
   ("food", "Kâğıt atığı değil.")],
  "Atık türü kutu türüyle eşlenir.", "Kutuların üstünde kâğıt-kitap, şişe, abur cubur ikonları.", "paper bin.",
  g=TB("ING6_T1V_G12"), tarif="3 renkli geri dönüşüm kutusu.", beceri="atık sözcükleri",
  surum=2)

Q("V1", "K1 Bağlam sözcüğü", "orta",
  'On Republic Day, students are walking together in the street under flags.\n\n**Which word describes this event?**',
  "parade",
  [("exam", "Sınav sahnesi değil."),
   ("break time", "Teneffüs değil; akşam yürüyüş."),
   ("canteen", "Yer adı; etkinlik değil.")],
  "Sahne bağlamından etkinlik sözcüğü bulunur.", "Bayrak dizileri altında yürüyüş.", "parade.",
  g=TB("ING6_T1V_G13"), tarif="Bayraklı yürüyüş.", beceri="kutlama sözcükleri",
  surum=2)

Q("V1", "Görsel seçenek", "orta",
  "Elif puts her school things into numbered boxes, but one box is empty.\n\n**Which of the following is <u>NOT</u> in Elif's boxes?**",
  "scissors",
  [("ruler", "Izgarada cetvel var."),
   ("pencil case", "Kalemlik var."),
   ("water bottle", "Matara var.")],
  "Resimdeki nesneler tek tek kontrol edilir.", "kalem, silgi-kalem, kalemlik, çanta, cetvel, kitap, matara, beslenme.", "Makas yok.",
  g=TBY("ING6_T1V_G14", [("boya", (0.045 + c * 0.3335, y - 0.006, 0.243, 0.045)) for c in range(3) for y in (0.267, 0.601, 0.934)], numara=(9, 3)), kt="olumsuz", tarif="3×3 okul eşyası ızgarası, bir hücre boş.", beceri="okul eşyaları",
  surum=2)

Q("V1", "K6 Zıt anlam", "kolay",
  'Mr Demir takes two photos of the classroom: one before the cleaning and one after it.\n\n**Which words describe picture I and picture II?**',
  "I: messy   II: tidy",
  [("I: tidy   II: messy", "Ters; I'de yerde çöp var."),
   ("I: noisy   II: quiet", "Ses gösterilmiyor."),
   ("I: big   II: small", "Sınıf aynı boyutta.")],
  "Zıt sıfat çifti resimlerle eşlenir.", "I dağınık, II temiz.", "messy / tidy.",
  g=TB("ING6_T1V_G15", ["I", "II"]), tarif="Dağınık / temiz sınıf.", beceri="zıt anlamlılar",
  surum=2)

Q("V1", "K8 Boşluk doldurma", "orta",
  "On 24th November, Defne is texting her friend Ece in the morning.\n\n**Which word completes Defne's first message?**",
  "Teachers'",
  [("Republic", "29 Ekim."),
   ("Children's", "23 Nisan."),
   ("Mother's", "Mayıs.")],
  "Tarih özel günün adını belirler.", "Mesaj ekranı: 'Today is 24th November. It's ____ Day!' / 'I'm giving a card to my teacher.'", "Teachers' Day.",
  g=SOHBET("defne", "ece", [("sol", "Today is 24th November. It's ______ Day!"), ("sag", "Oh yes! What are you doing?"), ("sol", "I'm giving a card to my teacher.")]),
  tarif="Defne-Ece mesajlaşması.", beceri="özel gün adları",
  surum=2)

Q("V1", "Grafikli", "zor",
  'Students in 6C chose the school role they want. Ms Kaya says: "Most students want to be the class president. The library monitor is the least popular role."\n\n**Which role is shown with bar III in the graph?**',
  "library monitor",
  [("class president", "En yüksek çubuk I."),
   ("plant monitor", "II ya da IV ile eşleşir; en az değil."),
   ("board monitor", "En az değil.")],
  "Grafikte en yüksek ve en düşük çubuk metinle eşlenir.", "I 12, II 8, III 3, IV 6.", "III en kısa → library monitor.",
  g=CUBUK([12, 8, 3, 6], None, 14, 7, adlar=["I", "II", "III", "IV"], baslik="Roles in 6C"),
  uyaran="grafik", tarif="Rol tercihi çubuk grafiği.", beceri="rol sözcükleri + grafik",
  surum=2)

Q("V1", "K1 Öncüllü", "zor",
  'Kerem and Ece are playing a memory game. Five cards are open on the table.\n\n**I.** There is a bell.\n**II.** There is a school bus.\n**III.** There is a watering can.\n\n**Which of the sentences about the open cards are correct?**',
  "I and II",
  [("Only I", "Servis de açık kartlarda."),
   ("I and III", "Sulama kabı açık kartlarda yok."),
   ("I, II and III", "III yanlış.")],
  "Açık kartlar tek tek okunur.", "Açık kartlar: süpürge, zil, bayrak, saat 8, servis.", "I ve II.",
  g=TB("ING6_T1V_G09"), tarif="4×3 hafıza kartları; 5 açık.", beceri="nesne sözcükleri",
  surum=2)

Q("V1", "K2 En uygun", "orta",
  'A new student asks Emre: "What do you do as the class president?" Emre shows his role card.\n\n**Which answer uses the words on Emre\'s role card correctly?**',
  "I help my teacher and I represent my classmates.",
  [("I sell sandwiches in the canteen.", "Kantinci işi."),
   ("I drive the school bus.", "Şoför işi."),
   ("I clean the school garden every day.", "Bahçe görevlisi işi.")],
  "Rol, görevle ilgili sözcüklerle anlatılır.", "Rol kartı: help the teacher, represent the class, listen to classmates' ideas.", "Öğretmene yardım, sınıfı temsil.",
  g=KARTLAR([("emre", "Class President", [("Name:", "Emre (6B)"), ("", "• help the teacher"), ("", "• represent the class at meetings"), ("", "• listen to classmates' ideas")], "oy_sandigi"), (None, "Canteen Worker", [("Name:", "Mr Aksoy"), ("", "• sell sandwiches"), ("", "• make tea")], "sandvic"), (None, "School Cleaner", [("Name:", "Ms Ateş"), ("", "• clean the garden"), ("", "• empty the bins")], "supurge_cocuk")], su=3, baslik="School Role Cards", punto=30), tarif='Üç rol kartı: sınıf başkanı Emre, kantin görevlisi, temizlik görevlisi.', beceri="rol tanımı", uzun=True,
  surum=2,
  uyaran='belge')

Q("V1", "K8 Boşluk doldurma", "zor",
  'Ali writes a short text about his school for a pen friend:\n\n"Our school has a ______ every Monday morning. All the students stand in the schoolyard, and we sing the National Anthem."\n\n**Which word completes Ali\'s text?**',
  "flag ceremony",
  [("lunch break", "Ulusal marş söylenmez."),
   ("chess match", "Bahçede marş yok."),
   ("school trip", "Okul gezisi her Pazartesi değil.")],
  "Bağlamdaki ipuçları (Monday, National Anthem) sözcüğü belirler.", "every Monday, National Anthem.", "flag ceremony.",
  uyaran="metin", beceri="bağlamdan sözcük",
  surum=2)

Q("V1", "K9 Tanım", "zor",
  'Defne writes definitions for her school dictionary, but she makes a mistake in one of them.\n\n**Which definition is <u>NOT</u> correct?**',
  "timetable: a person who teaches at a school",
  [("canteen: a place where students buy food at school", "Doğru tanım."),
   ("monitor: a student with a special duty in the class", "Doğru tanım."),
   ("bell: it rings when lessons start and finish", "Doğru tanım.")],
  "Sözcük-tanım eşleşmesi kontrol edilir.", "timetable = ders programı.", "Yanlış tanım timetable.",
  kt="olumsuz", uyaran="metin", beceri="tanım", uzun=True,
  surum=2)

Q("V1", "K8 Harf kutusu", "orta",
  "Ece is solving a word puzzle. Each box under a picture is for one letter.\n\n**Which picture's word has five letters?**",
  "broom",
  [("bell", "4 harf."),
   ("flag", "4 harf."),
   ("bag", "3 harf.")],
  "Harf kutusu sayısı sözcük uzunluğunu verir.", "süpürge 5, zil 4, bayrak 4, çanta 3 kutu.", "broom (5).",
  g=TB("ING6_T1V_G05"), tarif="Harf kutulu bulmaca.", beceri="yazım",
  surum=2)

# ---------------- OYSS
OY("V1", "OYSS (görselli)", "kolay",
   'Ms Kaya shows four classroom objects with numbers 1–4.',
   [P("**Write** the names of the objects 1–4.", "1 broom, 2 watering can, 3 bin, 4 books", 4, "Her doğru ad 1 puan."),
    P("**Write** a sentence with \"broom\".", "I sweep the floor with a broom.", 2)],
   "Nesne adları ve kullanım.", g=SC(dict(_boyut=(1600, 700), ham=[lambda W, H: "".join(K.ikon(a)((i + 0.5) * W / 4, 0.45 * H, 0.5 * H) for i, a in enumerate(["supurge_cocuk", "sulama_kabi", "cop_kutusu_sinif", "kitap_acik"]))]),
                                       [kutu(i / 4 + 0.08, 0.8, 0.09, 0.15, str(i + 1), kalin=True, maks=60) for i in range(4)]),
   tarif="Numaralı 4 nesne.", beceri="nesne sözcükleri",
  surum=2)

OY("V1", "OYSS (görselli)", "orta",
   'The school calendar shows three special days with pictures.',
   [P("**Write** the names of the special days.", "29th October: Republic Day; 24th November: Teachers' Day; 23rd April: National Sovereignty and Children's Day", 6, "Her doğru ad 2 puan.")],
   "Tarih → özel gün adı.", g=TABLO(["Date", "Picture"], [["29th October", "!turk_bayragi"], ["24th November", "!hediye_kutusu"], ["23rd April", "!balonlar"]], renk="#FBE3E3"),
   uyaran="tablo", tarif="Tarih-ikon tablosu.", beceri="özel günler",
  surum=2)

OY("V1", "OYSS (bağlam)", "orta",
   'Kerem is writing about his school, but four words are missing. Complete his sentences with the words in the box: **monitor – bell – canteen – responsible**',
   [P("\"The ______ rings at 8.30.\"", "bell", 1), P("\"I'm the plant ______.\"", "monitor", 1),
    P("\"We buy sandwiches in the ______.\"", "canteen", 1), P("\"I'm ______ for the books.\"", "responsible", 1)],
   "Bağlamdan sözcük seçimi.", uyaran="metin", beceri="bağlamda sözcük",
  surum=2)

OY("V1", "OYSS (görselli)", "zor",
   '6C had a party in the classroom yesterday. This morning, the classroom looks like this.',
   [P("**Write** two words to describe the classroom in the picture.", "messy, dirty", 2, "Tek sözcük 1 puan."), P("**Write** two things students can do to make the classroom clean and tidy.", "We can put the rubbish in the bin. We can sweep the floor. / We can water the plants.", 4, "Bir doğru cümle 2 puan.")],
   "Zıt sıfatlar ve görev eylemleri.", g=SC(dict(bg="ap_sinif", kisiler=[("kerem", "yan_duz", 0.2, 0.6)], nesneler=[("cips_paket", 0.4, 0.97, 0.13), ("gazoz_kutu", 0.5, 0.97, 0.1), ("gazete", 0.6, 0.97, 0.08), ("pizza_dilim", 0.7, 0.97, 0.09), ("cop_torbasi", 0.84, 0.97, 0.2), ("balonlar", 0.92, 0.5, 0.3, "merkez")])),
   tarif='Partiden sonra dağınık sınıf: yerde cips paketi, kutu, kâğıt, pizza; dolu çöp torbası.', beceri="sıfatlar",
  surum=2)

OY("V1", "OYSS (bağlam)", "zor",
   'Your school has many roles for students. Think about the students who help at your school.',
   [P("**Write** three school roles.", "class president, plant monitor, library monitor, board monitor (herhangi üçü)", 3, "Her doğru rol 1 puan."),
    P("**Write** one sentence about one of these roles.", "The board monitor cleans the board after lessons.", 2)],
   "Rol sözcükleri ve kullanım.", uyaran="metin", beceri="rol sözcükleri",
  surum=2)
