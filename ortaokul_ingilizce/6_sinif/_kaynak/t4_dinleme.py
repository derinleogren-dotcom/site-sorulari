from t4_ortak import *
# Tema 4 Family Life: meslekler, iş yerleri, iş rutinleri, ev türleri
# 1
Q("L1", "K2 Tahmin", "kolay",
  'Before a listening task, Ms Kaya puts four pictures of people at work on the board.\n\n**What will the speakers probably talk about, according to the pictures?**',
  "Their parents' jobs",
  [("Their favourite clothes", "Meslek kıyafetleri."),
   ("Their school timetable", "Yok."),
   ("Their pets", "Yok.")],
  "Görseller dinleme konusunu tahmin ettirir.", "Doktor, itfaiyeci, çiftçi, esnaf.", "Meslekler.",
  g=kisiler([("doktor", "on_duz"), ("itfaiye", "on_duz"), ("ciftci", "on_duz"), ("esnaf", "on_duz")]), tarif="Dört meslek sahibi yan yana.", beceri="dinlemeye hazırlık",
  surum=2)
# 2
Q("L2", "K6 Kişi seçme", "orta",
  'On Family Day, Elif talks about her mother in front of the class:\n\nElif: "My mother works at a hospital. She helps sick people. She wears a white coat."\n\n**Which person in the pictures is Elif\'s mother?**',
  "the second person",
  [("the first person", "Bilim insanı, laboratuvar."),
   ("the third person", "Temizlik görevlisi."),
   ("the fourth person", "Astronot.")],
  "Anahtar bilgiler: hospital, white coat.", "Hastane, beyaz önlük.", "Doktor (ikinci kişi).",
  g=kisiler([("bilimci", "on_duz"), ("doktor", "on_duz"), ("hizmetli", "on_duz"), ("astronot", "on_duz")], zr="#F3EEFB"),
  tarif="Dört meslek; soldan sağa 1-4.", beceri="ayrıntı dinleme",
  surum=2)
# 3
Q("L3", "K1 Öncüllü", "orta",
  'In a class podcast, Can talks about his father:\n\nCan: "My father is a farmer. He gets up at five o\'clock. He feeds the animals and works in the fields. He comes home at seven in the evening."\n\n**I.** Can\'s father gets up early.\n**II.** He works in a factory.\n**III.** He comes home in the evening.\n\n**Which statements are correct according to Can\'s podcast?**',
  "I and III",
  [("Only I", "III de doğru."),
   ("II and III", "Fabrika değil."),
   ("I, II and III", "II yanlış.")],
  "Dinlenen bilgi önermelerle karşılaştırılır.", "5.00 kalkar, tarlada, 19.00 eve.", "I ve III.",
  g=yer("ap_ciftlik", [("ciftci", "yan_gosteren", 0.4, 0.62)], [("inek", 0.75, 0.62, 0.2, "merkez")]), tarif="Çiftlikte çiftçi ve inek.", beceri="ayrıntı dinleme",
  surum=2)
# 4
Q("L2", "K4 Tamamlama", "orta",
  'Zeynep is talking about her aunt on the school radio:\n\nZeynep: "My aunt is a firefighter. She works at the ___. She puts out fires and helps people."\n\n**Which word completes Zeynep\'s sentence?**',
  "fire station",
  [("hospital", "Doktor."),
   ("bakery", "Fırıncı."),
   ("farm", "Çiftçi.")],
  "İş-yer eşleştirmesi.", "firefighter → fire station.", "fire station.",
  g=SC(dict(zemin_renk="#FDECEA", nesneler=[("itfaiye_bina", 0.62, 0.5, 0.5, "merkez")], kisiler=[("itfaiye", "on_duz", 0.2, 0.8)])), tarif="İtfaiyeci ve itfaiye binası.", beceri="ayrıntı dinleme",
  surum=2)
# 5
Q("L4", "K11 Grafik", "orta",
  'Ms Kaya reads the results of the class survey aloud:\n\nMs Kaya: "In our class, eight students\' parents work in offices, six work in hospitals, four work in shops and two work on farms."\n\nEce drew this chart while she was listening.\n\n**Which bar in Ece\'s chart is wrong?**',
  "shop",
  [("office", "8 doğru."),
   ("hospital", "6 doğru."),
   ("farm", "2 doğru.")],
  "Dinlenen sayılar grafikle karşılaştırılır.", "Dükkan 4 olmalı, grafikte 6.", "shop.",
  g=CUBUK([8, 6, 6, 2], ["bilgisayar", "hastane", "market_kasasi", "traktor"], 10, 5, adlar=["office", "hospital", "shop", "farm"], baslik="Where do our parents work?"), uyaran="grafik", tarif="Ebeveyn iş yeri grafiği.", beceri="sayısal dinleme",
  surum=2)
# 6
Q("L3", "K8 Ana fikir", "orta",
  'Kerem is talking about his home in a video call with his e-pal:\n\nKerem: "We live in a flat on the fifth floor. It\'s in the city centre. There are twenty flats in our building and there\'s a lift."\n\n**Which home in the pictures is Kerem\'s?**',
  "the first home",
  [("the second home", "Müstakil."),
   ("the third home", "Köy evi."),
   ("the fourth home", "Ahşap ev.")],
  "Ev türü tanınır.", "flat, fifth floor, building.", "Apartman (birinci).",
  g=evler(["apartman", "mustakil_ev", "koy_evi", "ahsap_ev"]), tarif="Soldan sağa apartman, müstakil, köy evi, ahşap ev.", beceri="ayrıntı dinleme",
  surum=2)
# 7
Q("L2", "K6 Kişi seçme", "kolay",
  'At the school gate, Yusuf tells his friends about his uncle:\n\nYusuf: "My uncle works in a factory. He makes cars. He wears a helmet at work."\n\n**What is Yusuf\'s uncle\'s job?**',
  "He is a factory worker.",
  [("He is a doctor.", "Hastane."),
   ("He is a farmer.", "Tarla."),
   ("He is a teacher.", "Okul.")],
  "Meslek tanıma.", "factory, helmet.", "Fabrika işçisi.",
  g=SC(dict(zemin_renk="#E8EEF5", nesneler=[("fabrika", 0.62, 0.5, 0.5, "merkez")], kisiler=[("isci", "on_duz", 0.2, 0.8)])), tarif="İşçi ve fabrika.", beceri="ayrıntı dinleme",
  surum=2)
# 8
Q("L4", "K3 Tablo", "orta",
  'Ayşe\'s mother is talking about her week at the parents\' meeting:\n\nMother: "I\'m a teacher. I work from Monday to Friday. I don\'t work at weekends. On Wednesdays I finish early."\n\n**Which sentence is correct according to the table and the talk?**',
  "She works on Thursday but not on Sunday.",
  [("She works on Saturday.", "Hafta sonu yok."),
   ("She doesn't work on Monday.", "Çalışır."),
   ("She finishes early on Friday.", "Çarşamba.")],
  "Rutin bilgisi tabloya göre.", "Pzt–Cum çalışır.", "Perşembe evet, Pazar hayır.",
  g=TABLO(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], [["@tik", "@tik", "@tik", "@tik", "@tik", "@carpi", "@carpi"]], punto=32, renk="#E1F0FA"), uyaran="tablo", tarif="Haftalık çalışma tablosu.", beceri="rutin dinleme", uzun=True,
  surum=2)
# 9
Q("L1", "K2 Tahmin", "orta",
  'Kerem\'s dad is reading the programme guide of the local radio station. He wants to listen to "A Day at Work".\n\n**Which words will he probably hear in "A Day at Work", according to the guide?**',
  "work, start, finish, colleagues",
  [("beach, swim, holiday", "Tatil."),
   ("cake, candles, party", "Parti."),
   ("snow, gloves, skiing", "Kış.")],
  "Başlıktan sözcük tahmini.", "Rehber: 'A Day at Work' – hemşire, pilot ve aşçı işlerini anlatıyor → work, start, finish, colleagues.", "İş sözcükleri.",
  g=ILAN("Radio 6 · Today's Programmes", "09.00  Morning Music\n10.00  A Day at Work: a nurse, a pilot and a chef talk about their jobs\n11.00  Sports News\n12.00  Weather and Traffic", ikonlar=["radyo"], renk="#D7F0FF", punto=44), tarif='Yerel radyo program rehberi.', beceri="dinlemeye hazırlık",
  surum=2,
  uyaran='belge')
# 10
Q("L3", "K7 Sıralama", "zor",
  'Dr Demir is talking about her day in a hospital video for students:\n\n"I get up at six thirty. I have breakfast with my family. Then I drive to the hospital. I check my patients in the morning. In the afternoon I have meetings."\n\n**In which order does Dr Demir do the activities on the cards?**',
  "2 – 4 – 1 – 3",
  [("4 – 2 – 1 – 3", "Önce kahvaltı."),
   ("2 – 1 – 4 – 3", "Önce yol."),
   ("2 – 4 – 3 – 1", "Hasta sabah.")],
  "Rutin sıralaması.", 'Kartlar: 1 hasta kontrol, 2 kahvaltı, 3 toplantı, 4 işe araba. Dinleme sırası: kahvaltı → araba → hasta → toplantı = 2-4-1-3.', "2-4-1-3.",
  g=SERIT([(1, "doktor:yan_gosteren", "checks patients"), (2, "yemek_sofrasi", "has breakfast"), (3, "toplanti_masasi", "has meetings"), (4, "araba_mavi", "drives to work")], baslik="Dr Demir's Day · Activity Cards", renk="#D7F0FF"), tarif='Numaralı dört etkinlik kartı.', beceri="sıralama dinleme",
  surum=2,
  uyaran='grafik')
# 11
Q("L2", "K4 Tamamlama", "orta",
  'Defne is telling her classmates about her grandparents\' home:\n\nDefne: "My grandparents live in a village. Their house has got a big garden and two floors. It\'s made of ___."\n\n**Which word completes Defne\'s sentence, according to the picture?**',
  "wood",
  [("glass", "Ahşap."),
   ("paper", "Ahşap."),
   ("plastic", "Ahşap.")],
  "Görsel + dinleme.", "Ahşap köy evi.", "wood.",
  g=SC(dict(bg="ap_koy", nesneler=[("ahsap_ev", 0.55, 0.55, 0.42, "merkez")], kisiler=[("defne", "on_duz", 0.15, 0.8)])), tarif="Köyde ahşap ev.", beceri="ayrıntı dinleme",
  surum=2)
# 12
Q("L4", "K2 Konuşmacının amacı", "orta",
  'Ali and his dad are talking at dinner:\n\nAli: "Dad, why do you work at night?"\nDad: "Because I\'m a security guard. I protect the shopping centre when it is closed."\n\n**Why does Ali\'s dad work at night?**',
  "Because he protects a closed shopping centre.",
  [("Because he doesn't like the day.", "Söylenmedi."),
   ("Because he is a farmer.", "Güvenlik."),
   ("Because his office is far.", "Söylenmedi.")],
  "Neden-sonuç dinleme.", "Kart: güvenlik görevlisi; AVM 22.00'de kapanıyor, babanın mesaisi 22.00–06.00.", "Kapalı AVM'yi korur.",
  g=KARTLAR([("baba", "Ali's Dad · Mr Yılmaz", [("Job:", "security guard"), ("Workplace:", "Star Shopping Centre"), ("Shop hours:", "10 a.m. – 10 p.m."), ("His hours:", "10 p.m. – 6 a.m.")], "saat_duvar")], su=1, W=900, H=780, punto=36, renk="#E8EEF5"),
  tarif="Ali'nin babasının iş kartı: çalışma saatleri.", beceri="çıkarım", uzun=True,
  surum=2,
  uyaran='belge')
# 13
Q("L3", "K6 Eşleştirme", "orta",
  'Three children are talking about their parents in the English club:\n\nEce: "My mum works with computers in an office."\nEmre: "My dad grows vegetables."\nZeynep: "My mum sells bread."\n\n**Which matching in the table is correct?**',
  "Ece – office, Emre – farm, Zeynep – bakery",
  [("Ece – farm, Emre – office, Zeynep – bakery", "Karışık."),
   ("Ece – office, Emre – bakery, Zeynep – farm", "Karışık."),
   ("Ece – bakery, Emre – farm, Zeynep – office", "Karışık.")],
  "Kişi-iş yeri eşleştirmesi.", "bilgisayar/sebze/ekmek.", "Doğru eşleşme.",
  g=TABLO(["", "office", "farm", "bakery"], [["!bilgisayar:computers", "", "", ""], ["!havuc:vegetables", "", "", ""], ["!ekmek:bread", "", "", ""]], ikon_sutun=0, punto=32, renk="#D9F0D3"), uyaran="tablo", tarif="Eşleştirme tablosu.", beceri="eşleştirme", uzun=True,
  surum=2)
# 14
Q("L1", "K3 Görsel", "kolay",
  "Before a listening task about jobs, the students look at a picture of the speaker's workplace.\n\n**Where is the speaker probably, according to the picture?**",
  "At a farm",
  [("At a hospital", "Hayvanlar."),
   ("At a library", "Hayvanlar."),
   ("In space", "Hayvanlar.")],
  "Ortam tahmini.", "Ahır, inek, traktör.", "Çiftlik.",
  g=SC(dict(bg="ap_tarla", nesneler=[("traktor", 0.7, 0.62, 0.3, "merkez"), ("koyun", 0.25, 0.75, 0.15, "merkez")])), tarif="Tarlada traktör ve koyun.", beceri="dinlemeye hazırlık",
  surum=2)
# 15
Q("L2", "K1 Öncüllü", "zor",
  'An astronaut visits the school and talks to the students:\n\n"I work in space. I live on a space station for six months. I do experiments every day. I can\'t see my family, but I call them."\n\n**I.** She does experiments.\n**II.** She sees her family every day.\n**III.** She lives on a space station.\n\n**Which statements are true about the astronaut\'s life?**',
  "I and III",
  [("Only II", "Göremez."),
   ("II and III", "II yanlış."),
   ("I, II and III", "II yanlış.")],
  "Bilgi doğrulama.", "Deney, istasyon; aileyi göremez.", "I ve III.",
  g=SC(dict(bg="ap_uzay", kisiler=[("astronot", "on_duz", 0.35, 0.65)], nesneler=[("uzay_istasyonu", 0.72, 0.35, 0.3, "merkez")])), tarif="Uzayda astronot ve istasyon.", beceri="ayrıntı dinleme",
  surum=2)
# 16
Q("L4", "K10 Çıkarım", "zor",
  'Early in the morning, a woman goes into a small shop:\n\nWoman: "Good morning! Two loaves of bread, please."\nMan: "Here you are. They\'re fresh. I bake them at four every morning."\n\n**What is the man\'s job?**',
  "He is a baker.",
  [("He is a doctor.", "Ekmek."),
   ("He is a pilot.", "Ekmek."),
   ("He is a cleaner.", "Ekmek.")],
  "İpuçlarından meslek çıkarımı.", "bread, bake.", "Fırıncı.",
  g=SC(dict(bg="ap_market", kisiler=[("esnaf", "on_duz", 0.65, 0.62), ("anne", "yan_duz", 0.3, 0.62)], nesneler=[("ekmek", 0.5, 0.55, 0.1, "merkez")])), tarif="Dükkanda ekmek alışverişi.", beceri="çıkarım",
  surum=2)
# 17
Q("L3", "K11 Grafik", "orta",
  'Can is talking about his mum\'s week: "My mum is a nurse. On Tuesdays she works eight hours. On the day after Tuesday she works one hour less."\n\n**How many hours does Can\'s mum work on that day, according to the chart?**',
  "seven",
  [("eight", "Salı."),
   ("six", "Perşembe."),
   ("ten", "Pazartesi.")],
  "Dinleme + grafik.", "Salıdan sonraki gün = Çarşamba, 7 saat.", "seven.",
  g=CUBUK([10, 8, 7, 6, 4], ["saat_duvar"] * 5, 12, 6, adlar=["Mon", "Tue", "Wed", "Thu", "Fri"], baslik="Mum's working hours"), uyaran="grafik", tarif="Annenin çalışma saatleri.", beceri="sayısal dinleme", uzun=True,
  surum=2)
# 18
Q("L2", "K2 Soru", "orta",
  'Elif and Emre are walking down the street after school:\n\nElif: "___ does your father work?"\nEmre: "He works at the post office."\n\n**Which question word completes Elif\'s question?**',
  "Where",
  [("When", "Yer."),
   ("What", "Yer."),
   ("Who", "Yer.")],
  "Soru-cevap uyumu.", 'Emre babasının iş yerini gösteriyor (postane) → yer sorusu Where.', "Where.",
  g=SAHNE_BALON(dict(bg="ap_sokak", kisiler=[("elif", "yan_duz", 0.22, 0.62), ("emre", "on_gosteren", 0.45, 0.62, True)], nesneler=[("posta_kutusu", 0.78, 0.7, 0.16, "merkez"), ("mektup", 0.9, 0.42, 0.08, "merkez")]), [(0.3, 0.04, 0.48, 0.22, 0.47, 0.32, "Look! That's my dad's workplace. He sorts letters there.")], ad_etiket=[("Elif", 0.22, 0.96), ("Emre", 0.45, 0.96), ("POST OFFICE", 0.8, 0.4)]), tarif='Sokakta Elif ve Emre, postane önünde.', beceri="soru dinleme",
  surum=2,
  uyaran='gorsel')
# 19
Q("L4", "K1 Öncüllü", "orta",
  'Ece is describing her home in a video for her e-pal:\n\n"We live in a detached house. It has got a garden and a garage. There are three bedrooms."\n\n**I.** Ece\'s house has got a garden.\n**II.** It is a flat.\n**III.** It has got three bedrooms.\n\n**Which statements match Ece\'s video and the plan of her house?**',
  "I and III",
  [("Only II", "Müstakil."),
   ("I and II", "Flat değil."),
   ("II and III", "II yanlış.")],
  "Ev betimleme dinleme.", 'Plan: müstakil ev; 3 yatak odası, garaj, bahçe → I ve III.', "I ve III.",
  g=KAT_PLANI([("First floor", [("yatak_yan", "bedroom 1", "#FDE2E4"), ("yatak_yan", "bedroom 2", "#D7F0FF"), ("yatak_yan", "bedroom 3", "#E2F7D5")]), ("Ground floor", [("televizyon", "living room", None), ("yemek_masasi_yan", "kitchen", None), ("araba_kirmizi", "garage", "#E8EEF5")]), ("Outside", [("bahce_ust", "garden", "#E2F7D5")])], baslik="Ece's Home · A Detached House"), tarif="Ece'nin müstakil evinin kat planı.", beceri="ayrıntı dinleme",
  surum=2,
  uyaran='grafik')
# 20
Q("L3", "K8 Ana fikir", "orta",
  'Emre is talking about his grandma on the school radio:\n\nEmre: "My grandma is a retired teacher. Now she volunteers at the library. She reads stories to children every Saturday."\n\n**What is the main idea of Emre\'s talk?**',
  "Emre's grandma still helps children.",
  [("Emre's grandma is ill.", "Yok."),
   ("Emre works at a library.", "Nine."),
   ("Emre's grandma hates books.", "Ters.")],
  "Ana fikir.", 'Afiş: emekli öğretmen Ayla Hanım her cumartesi çocuklara hikâye okuyor (gönüllü).', "Hâlâ çocuklara yardım.",
  g=ILAN("City Library · Saturday Story Time", "• every Saturday, 10.00–11.00\n• storyteller: Mrs Ayla, a retired teacher\n• for children aged 5–10\n• free!", sahne=dict(bg="ap_kutuphane", kisiler=[("nine", "yan_oturan", 0.35, 0.62), ("ece", "on_duz", 0.66, 0.66), ("kerem", "on_duz", 0.84, 0.66)]), renk="#F3EEFB"), tarif='Kütüphane hikâye saati afişi.', beceri="ana fikir",
  surum=2,
  uyaran='belge')

# ---------------- OYSS
OY("L2", "OYSS (görselli)", "orta",
   'Defne is talking about her father on Family Day: "My father is a firefighter. He works at the fire station. He works for twenty-four hours, then he rests for two days."',
   [P("**Write** where Defne's father works.", "At the fire station.", 2),
    P("**Write** how long he rests after work.", "Two days.", 2)],
   "Ayrıntı dinleme.", g=SC(dict(zemin_renk="#FFF0E0", nesneler=[("itfaiye_bina", 0.42, 0.48, 0.7, "merkez"), ("yangin_sondurucu", 0.88, 0.72, 0.16, "merkez")])), tarif="İtfaiye binası ve tüp.", beceri="ayrıntı dinleme",
  surum=2)
OY("L4", "OYSS (görselli)", "orta",
   'Ms Kaya reads the results of the "Our Homes" survey: "Twelve students live in flats, five live in detached houses and three live in village houses."',
   [P("**Write** the most common home type.", "Flat.", 2),
    P("**Write** how many students live in village houses.", "Three.", 2)],
   "Grafik bilgisi.", g=CUBUK([12, 5, 3], ["apartman", "mustakil_ev", "koy_evi"], 14, 7, adlar=["flat", "detached house", "village house"], baslik="Our homes"), uyaran="grafik", tarif="Ev türü grafiği.", beceri="sayısal dinleme",
  surum=2)
OY("L3", "OYSS (görselli)", "zor",
   'A farmer talks to 6A students at the market: "I get up at five. I milk the cows at six. I work in the fields until noon. In the afternoon I sell vegetables at the market."',
   [P("**Write** what he does at six.", "He milks the cows.", 2),
    P("**Write** what he does in the afternoon.", "He sells vegetables at the market.", 3, "Sadece \"sells\" ya da \"market\": 1 puan.")],
   "Rutin dinleme.", g=SC(dict(bg="ap_market", kisiler=[("ciftci", "on_duz", 0.4, 0.62)], nesneler=[("havuc", 0.65, 0.6, 0.08, "merkez"), ("patates", 0.75, 0.6, 0.08, "merkez")])), tarif="Pazarda sebze satan çiftçi.", beceri="rutin dinleme",
  surum=2)
OY("L1", "OYSS (bağlam)", "kolay",
   'Your class is going to listen to a talk called "My Mum\'s Job".',
   [P("**Write** three words you expect to hear.", "work, office/hospital, every day", 3, "Her uygun sözcük 1 puan.")],
   "Tahmin.", uyaran="metin", beceri="dinlemeye hazırlık",
  surum=2)
OY("L2", "OYSS (bağlam)", "orta",
   'Ali is talking about his family in a class video: "My mum is a pilot. She flies to different countries. She is often away for three days, so my grandma lives with us."',
   [P("**Write** Ali's mum's job.", "Pilot.", 1),
    P("**Write** why his grandma lives with them.", "Because his mum is often away.", 3, "Nedeni eksik ifade: 1 puan.")],
   "Neden-sonuç.", uyaran="metin", beceri="çıkarım",
  surum=2)
