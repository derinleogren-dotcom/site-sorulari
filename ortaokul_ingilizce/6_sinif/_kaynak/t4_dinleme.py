from t4_ortak import *
# Tema 4 Family Life: meslekler, iş yerleri, iş rutinleri, ev türleri
# 1
Q("L1", "K2 Tahmin", "kolay",
  "Look at the pictures before you listen.\n\n**What will the speakers probably talk about?**",
  "Their parents' jobs",
  [("Their favourite clothes", "Meslek kıyafetleri."),
   ("Their school timetable", "Yok."),
   ("Their pets", "Yok.")],
  "Görseller dinleme konusunu tahmin ettirir.", "Doktor, itfaiyeci, çiftçi, esnaf.", "Meslekler.",
  g=kisiler([("doktor", "on_duz"), ("itfaiye", "on_duz"), ("ciftci", "on_duz"), ("esnaf", "on_duz")]), tarif="Dört meslek sahibi yan yana.", beceri="dinlemeye hazırlık")
# 2
Q("L2", "K6 Kişi seçme", "orta",
  "Listen to Elif.\n\nElif: \"My mother works at a hospital. She helps sick people. She wears a white coat.\"\n\n**Which person is Elif's mother?**",
  "the second person",
  [("the first person", "Bilim insanı, laboratuvar."),
   ("the third person", "Temizlik görevlisi."),
   ("the fourth person", "Astronot.")],
  "Anahtar bilgiler: hospital, white coat.", "Hastane, beyaz önlük.", "Doktor (ikinci kişi).",
  g=kisiler([("bilimci", "on_duz"), ("doktor", "on_duz"), ("hizmetli", "on_duz"), ("astronot", "on_duz")], zr="#F3EEFB"),
  tarif="Dört meslek; soldan sağa 1-4.", beceri="ayrıntı dinleme")
# 3
Q("L3", "K1 Öncüllü", "orta",
  "Listen to Can talking about his father.\n\nCan: \"My father is a farmer. He gets up at five o'clock. He feeds the animals and works in the fields. He comes home at seven in the evening.\"\n\n**I.** Can's father gets up early.\n**II.** He works in a factory.\n**III.** He comes home in the evening.\n\n**Which are correct?**",
  "I and III",
  [("Only I", "III de doğru."),
   ("II and III", "Fabrika değil."),
   ("I, II and III", "II yanlış.")],
  "Dinlenen bilgi önermelerle karşılaştırılır.", "5.00 kalkar, tarlada, 19.00 eve.", "I ve III.",
  g=yer("ap_ciftlik", [("ciftci", "yan_gosteren", 0.4, 0.62)], [("inek", 0.75, 0.62, 0.2, "merkez")]), tarif="Çiftlikte çiftçi ve inek.", beceri="ayrıntı dinleme")
# 4
Q("L2", "K4 Tamamlama", "orta",
  "Listen to Zeynep.\n\nZeynep: \"My aunt is a firefighter. She works at the ___. She puts out fires and helps people.\"\n\n**Which word completes the sentence?**",
  "fire station",
  [("hospital", "Doktor."),
   ("bakery", "Fırıncı."),
   ("farm", "Çiftçi.")],
  "İş-yer eşleştirmesi.", "firefighter → fire station.", "fire station.",
  g=SC(dict(zemin_renk="#FDECEA", nesneler=[("itfaiye_bina", 0.62, 0.5, 0.5, "merkez")], kisiler=[("itfaiye", "on_duz", 0.2, 0.8)])), tarif="İtfaiyeci ve itfaiye binası.", beceri="ayrıntı dinleme")
# 5
Q("L4", "K11 Grafik", "orta",
  "Listen to the survey results.\n\nTeacher: \"In our class, eight students' parents work in offices, six work in hospitals, four work in shops and two work on farms.\"\n\nEce drew this chart while she was listening. **Which bar is wrong?**",
  "shop",
  [("office", "8 doğru."),
   ("hospital", "6 doğru."),
   ("farm", "2 doğru.")],
  "Dinlenen sayılar grafikle karşılaştırılır.", "Dükkan 4 olmalı, grafikte 6.", "shop.",
  g=CUBUK([8, 6, 6, 2], ["bilgisayar", "hastane", "market_kasasi", "traktor"], 10, 5, adlar=["office", "hospital", "shop", "farm"], baslik="Where do our parents work?"), uyaran="grafik", tarif="Ebeveyn iş yeri grafiği.", beceri="sayısal dinleme")
# 6
Q("L3", "K8 Ana fikir", "orta",
  "Listen to Kerem.\n\nKerem: \"We live in a flat on the fifth floor. It's in the city centre. There are twenty flats in our building and there's a lift.\"\n\n**Which home is Kerem's?**",
  "the first home",
  [("the second home", "Müstakil."),
   ("the third home", "Köy evi."),
   ("the fourth home", "Ahşap ev.")],
  "Ev türü tanınır.", "flat, fifth floor, building.", "Apartman (birinci).",
  g=evler(["apartman", "mustakil_ev", "koy_evi", "ahsap_ev"]), tarif="Soldan sağa apartman, müstakil, köy evi, ahşap ev.", beceri="ayrıntı dinleme")
# 7
Q("L2", "K6 Kişi seçme", "kolay",
  "Listen.\n\nYusuf: \"My uncle works in a factory. He makes cars. He wears a helmet at work.\"\n\n**What is Yusuf's uncle's job?**",
  "He is a factory worker.",
  [("He is a doctor.", "Hastane."),
   ("He is a farmer.", "Tarla."),
   ("He is a teacher.", "Okul.")],
  "Meslek tanıma.", "factory, helmet.", "Fabrika işçisi.",
  g=SC(dict(zemin_renk="#E8EEF5", nesneler=[("fabrika", 0.62, 0.5, 0.5, "merkez")], kisiler=[("isci", "on_duz", 0.2, 0.8)])), tarif="İşçi ve fabrika.", beceri="ayrıntı dinleme")
# 8
Q("L4", "K3 Tablo", "orta",
  "Listen to Ayşe's mother talking about her week.\n\nMother: \"I'm a teacher. I work from Monday to Friday. I don't work at weekends. On Wednesdays I finish early.\"\n\n**Which is correct according to the table?**",
  "She works on Thursday but not on Sunday.",
  [("She works on Saturday.", "Hafta sonu yok."),
   ("She doesn't work on Monday.", "Çalışır."),
   ("She finishes early on Friday.", "Çarşamba.")],
  "Rutin bilgisi tabloya göre.", "Pzt–Cum çalışır.", "Perşembe evet, Pazar hayır.",
  g=TABLO(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], [["@tik", "@tik", "@tik", "@tik", "@tik", "@carpi", "@carpi"]], punto=32, renk="#E1F0FA"), uyaran="tablo", tarif="Haftalık çalışma tablosu.", beceri="rutin dinleme", uzun=True)
# 9
Q("L1", "K2 Tahmin", "orta",
  "You are going to listen to a radio programme called \"A Day at Work\".\n\n**Which words will you probably hear?**",
  "work, start, finish, colleagues",
  [("beach, swim, holiday", "Tatil."),
   ("cake, candles, party", "Parti."),
   ("snow, gloves, skiing", "Kış.")],
  "Başlıktan sözcük tahmini.", "A Day at Work.", "İş sözcükleri.",
  g=SC(dict(bg="ap_salon", kisiler=[("baba", "yan_oturan", 0.35, 0.62)], nesneler=[("radyo", 0.65, 0.62, 0.12, "merkez")])), tarif="Baba radyo dinliyor.", beceri="dinlemeye hazırlık")
# 10
Q("L3", "K7 Sıralama", "zor",
  "Listen to Dr Demir's day.\n\n\"I get up at six thirty. I have breakfast with my family. Then I drive to the hospital. I check my patients in the morning. In the afternoon I have meetings.\"\n\n(1) checks patients (2) has breakfast (3) has meetings (4) drives to work\n\n**Which order is correct?**",
  "2 – 4 – 1 – 3",
  [("4 – 2 – 1 – 3", "Önce kahvaltı."),
   ("2 – 1 – 4 – 3", "Önce yol."),
   ("2 – 4 – 3 – 1", "Hasta sabah.")],
  "Rutin sıralaması.", "Kahvaltı, araba, hasta, toplantı.", "2-4-1-3.",
  g=yer("ap_hastane", [("doktor", "yan_gosteren", 0.4, 0.62)]), tarif="Hastanede doktor.", beceri="sıralama dinleme")
# 11
Q("L2", "K4 Tamamlama", "orta",
  "Listen to Defne.\n\nDefne: \"My grandparents live in a village. Their house has got a big garden and two floors. It's made of ___.\"\n\n**Look at the picture. Which word completes it?**",
  "wood",
  [("glass", "Ahşap."),
   ("paper", "Ahşap."),
   ("plastic", "Ahşap.")],
  "Görsel + dinleme.", "Ahşap köy evi.", "wood.",
  g=SC(dict(bg="ap_koy", nesneler=[("ahsap_ev", 0.55, 0.55, 0.42, "merkez")], kisiler=[("defne", "on_duz", 0.15, 0.8)])), tarif="Köyde ahşap ev.", beceri="ayrıntı dinleme")
# 12
Q("L4", "K2 Konuşmacının amacı", "orta",
  "Listen.\n\nAli: \"Dad, why do you work at night?\"\nDad: \"Because I'm a security guard. I protect the shopping centre when it is closed.\"\n\n**Why does Ali's dad work at night?**",
  "Because he protects a closed shopping centre.",
  [("Because he doesn't like the day.", "Söylenmedi."),
   ("Because he is a farmer.", "Güvenlik."),
   ("Because his office is far.", "Söylenmedi.")],
  "Neden-sonuç dinleme.", "security guard.", "Kapalı AVM'yi korur.",
  g=SOHBET("ali", "baba", [("sol", "Dad, why do you work at night?"), ("sag", "Because I'm a security guard.")]) if False else SC(dict(bg="ap_salon", kisiler=[("ali", "yan_duz", 0.3, 0.62), ("baba", "on_duz", 0.62, 0.62)], nesneler=[("saat_duvar", 0.5, 0.25, 0.08, "merkez")])),
  tarif="Ali babasıyla konuşuyor.", beceri="çıkarım", uzun=True)
# 13
Q("L3", "K6 Eşleştirme", "orta",
  "Listen to three children.\n\nEce: \"My mum works with computers in an office.\"\nEmre: \"My dad grows vegetables.\"\nZeynep: \"My mum sells bread.\"\n\n**Which matching is correct?**",
  "Ece – office, Emre – farm, Zeynep – bakery",
  [("Ece – farm, Emre – office, Zeynep – bakery", "Karışık."),
   ("Ece – office, Emre – bakery, Zeynep – farm", "Karışık."),
   ("Ece – bakery, Emre – farm, Zeynep – office", "Karışık.")],
  "Kişi-iş yeri eşleştirmesi.", "bilgisayar/sebze/ekmek.", "Doğru eşleşme.",
  g=TABLO(["", "office", "farm", "bakery"], [["!bilgisayar:computers", "", "", ""], ["!havuc:vegetables", "", "", ""], ["!ekmek:bread", "", "", ""]], ikon_sutun=0, punto=32, renk="#D9F0D3"), uyaran="tablo", tarif="Eşleştirme tablosu.", beceri="eşleştirme", uzun=True)
# 14
Q("L1", "K3 Görsel", "kolay",
  "Look at the picture.\n\n**Where is the speaker probably?**",
  "At a farm",
  [("At a hospital", "Hayvanlar."),
   ("At a library", "Hayvanlar."),
   ("In space", "Hayvanlar.")],
  "Ortam tahmini.", "Ahır, inek, traktör.", "Çiftlik.",
  g=SC(dict(bg="ap_tarla", nesneler=[("traktor", 0.7, 0.62, 0.3, "merkez"), ("koyun", 0.25, 0.75, 0.15, "merkez")])), tarif="Tarlada traktör ve koyun.", beceri="dinlemeye hazırlık")
# 15
Q("L2", "K1 Öncüllü", "zor",
  "Listen to the astronaut.\n\n\"I work in space. I live on a space station for six months. I do experiments every day. I can't see my family, but I call them.\"\n\n**I.** She does experiments.\n**II.** She sees her family every day.\n**III.** She lives on a space station.\n\n**Which are correct?**",
  "I and III",
  [("Only II", "Göremez."),
   ("II and III", "II yanlış."),
   ("I, II and III", "II yanlış.")],
  "Bilgi doğrulama.", "Deney, istasyon; aileyi göremez.", "I ve III.",
  g=SC(dict(bg="ap_uzay", kisiler=[("astronot", "on_duz", 0.35, 0.65)], nesneler=[("uzay_istasyonu", 0.72, 0.35, 0.3, "merkez")])), tarif="Uzayda astronot ve istasyon.", beceri="ayrıntı dinleme")
# 16
Q("L4", "K10 Çıkarım", "zor",
  "Listen.\n\nWoman: \"Good morning! Two loaves of bread, please.\"\nMan: \"Here you are. They're fresh. I bake them at four every morning.\"\n\n**What is the man's job?**",
  "He is a baker.",
  [("He is a doctor.", "Ekmek."),
   ("He is a pilot.", "Ekmek."),
   ("He is a cleaner.", "Ekmek.")],
  "İpuçlarından meslek çıkarımı.", "bread, bake.", "Fırıncı.",
  g=SC(dict(bg="ap_market", kisiler=[("esnaf", "on_duz", 0.65, 0.62), ("anne", "yan_duz", 0.3, 0.62)], nesneler=[("ekmek", 0.5, 0.55, 0.1, "merkez")])), tarif="Dükkanda ekmek alışverişi.", beceri="çıkarım")
# 17
Q("L3", "K11 Grafik", "orta",
  "Listen to Can: \"My mum is a nurse. On Tuesdays she works eight hours. On the day after Tuesday she works one hour less.\"\n\n**Look at the chart. How many hours does she work on that day?**",
  "seven",
  [("eight", "Salı."),
   ("six", "Perşembe."),
   ("ten", "Pazartesi.")],
  "Dinleme + grafik.", "Salıdan sonraki gün = Çarşamba, 7 saat.", "seven.",
  g=CUBUK([10, 8, 7, 6, 4], ["saat_duvar"] * 5, 12, 6, adlar=["Mon", "Tue", "Wed", "Thu", "Fri"], baslik="Mum's working hours"), uyaran="grafik", tarif="Annenin çalışma saatleri.", beceri="sayısal dinleme", uzun=True)
# 18
Q("L2", "K2 Soru", "orta",
  "Listen.\n\nGirl: \"___ does your father work?\"\nBoy: \"He works at the post office.\"\n\n**Which word completes the question?**",
  "Where",
  [("When", "Yer."),
   ("What", "Yer."),
   ("Who", "Yer.")],
  "Soru-cevap uyumu.", "at the post office.", "Where.",
  g=SC(dict(bg="ap_sokak", nesneler=[("posta_kutusu", 0.7, 0.66, 0.14, "merkez")], kisiler=[("elif", "yan_konusan", 0.25, 0.62), ("emre", "on_duz", 0.45, 0.62)])), tarif="Sokakta iki çocuk, posta kutusu.", beceri="soru dinleme")
# 19
Q("L4", "K1 Öncüllü", "orta",
  "Listen to Ece describing her home.\n\n\"We live in a detached house. It has got a garden and a garage. There are three bedrooms.\"\n\n**I.** Ece's house has got a garden.\n**II.** It is a flat.\n**III.** It has got three bedrooms.\n\n**Which are correct?**",
  "I and III",
  [("Only II", "Müstakil."),
   ("I and II", "Flat değil."),
   ("II and III", "II yanlış.")],
  "Ev betimleme dinleme.", "detached, garden, 3 bedroom.", "I ve III.",
  g=SC(dict(zemin_renk="#EAF4E4", nesneler=[("mustakil_ev", 0.55, 0.5, 0.5, "merkez")], kisiler=[("ece", "on_duz", 0.15, 0.8)])), tarif="Ece ve müstakil ev.", beceri="ayrıntı dinleme")
# 20
Q("L3", "K8 Ana fikir", "orta",
  "Listen.\n\nEmre: \"My grandma is a retired teacher. Now she volunteers at the library. She reads stories to children every Saturday.\"\n\n**What is the main idea?**",
  "Emre's grandma still helps children.",
  [("Emre's grandma is ill.", "Yok."),
   ("Emre works at a library.", "Nine."),
   ("Emre's grandma hates books.", "Ters.")],
  "Ana fikir.", "Gönüllü, çocuklara okur.", "Hâlâ çocuklara yardım.",
  g=SC(dict(bg="ap_kutuphane", kisiler=[("nine", "yan_oturan", 0.35, 0.62), ("ece", "on_duz", 0.62, 0.66), ("kerem", "on_duz", 0.78, 0.66)])), tarif="Kütüphanede nine çocuklara okuyor.", beceri="ana fikir")

# ---------------- OYSS
OY("L2", "OYSS (görselli)", "orta",
   "Listen to Defne: \"My father is a firefighter. He works at the fire station. He works for twenty-four hours, then he rests for two days.\"",
   [P("**Write** where Defne's father works.", "At the fire station.", 2),
    P("**Write** how long he rests after work.", "Two days.", 2)],
   "Ayrıntı dinleme.", g=SC(dict(zemin_renk="#FFF0E0", nesneler=[("itfaiye_bina", 0.42, 0.48, 0.7, "merkez"), ("yangin_sondurucu", 0.88, 0.72, 0.16, "merkez")])), tarif="İtfaiye binası ve tüp.", beceri="ayrıntı dinleme")
OY("L4", "OYSS (görselli)", "orta",
   "Listen to the survey: \"Twelve students live in flats, five live in detached houses and three live in village houses.\"",
   [P("**Write** the most common home type.", "Flat.", 2),
    P("**Write** how many students live in village houses.", "Three.", 2)],
   "Grafik bilgisi.", g=CUBUK([12, 5, 3], ["apartman", "mustakil_ev", "koy_evi"], 14, 7, adlar=["flat", "detached house", "village house"], baslik="Our homes"), uyaran="grafik", tarif="Ev türü grafiği.", beceri="sayısal dinleme")
OY("L3", "OYSS (görselli)", "zor",
   "Listen to the farmer: \"I get up at five. I milk the cows at six. I work in the fields until noon. In the afternoon I sell vegetables at the market.\"",
   [P("**Write** what he does at six.", "He milks the cows.", 2),
    P("**Write** what he does in the afternoon.", "He sells vegetables at the market.", 3, "Sadece \"sells\" ya da \"market\": 1 puan.")],
   "Rutin dinleme.", g=SC(dict(bg="ap_market", kisiler=[("ciftci", "on_duz", 0.4, 0.62)], nesneler=[("havuc", 0.65, 0.6, 0.08, "merkez"), ("patates", 0.75, 0.6, 0.08, "merkez")])), tarif="Pazarda sebze satan çiftçi.", beceri="rutin dinleme")
OY("L1", "OYSS (bağlam)", "kolay",
   "You are going to listen to a talk called \"My Mum's Job\".",
   [P("**Write** three words you expect to hear.", "work, office/hospital, every day", 3, "Her uygun sözcük 1 puan.")],
   "Tahmin.", uyaran="metin", beceri="dinlemeye hazırlık")
OY("L2", "OYSS (bağlam)", "orta",
   "Listen to Ali: \"My mum is a pilot. She flies to different countries. She is often away for three days, so my grandma lives with us.\"",
   [P("**Write** Ali's mum's job.", "Pilot.", 1),
    P("**Write** why his grandma lives with them.", "Because his mum is often away.", 3, "Nedeni eksik ifade: 1 puan.")],
   "Neden-sonuç.", uyaran="metin", beceri="çıkarım")
