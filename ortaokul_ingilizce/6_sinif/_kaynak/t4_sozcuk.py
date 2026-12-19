from t4_ortak import *
def tek(kisi, bg=None, zr="#F3EEFB", ek=None):
    d = dict(kisiler=[(kisi, "on_duz", 0.5, 0.8 if not bg else 0.62)])
    if bg: d["bg"] = bg
    else: d["zemin_renk"] = zr
    if ek: d["nesneler"] = ek
    return SC(d)
# 1
Q("V1", "K3 Görsel-sözcük", "kolay", "A visitor comes to Kerem's school on Career Day and shows the students his equipment.\n\n**What is the visitor's job, according to the picture?**", "firefighter",
  [("farmer", "Tarla."), ("cook", "Mutfak."), ("pilot", "Uçak.")],
  "Görsel-meslek.", 'Görsel: kask, üniforma, yangın tüpü → firefighter.', "İtfaiyeci.", g=SC(dict(bg="ap_okul_bahce", kisiler=[("itfaiye", "on_gosteren", 0.3, 0.62), ("kerem", "yan_duz", 0.62, 0.66, True), ("ece", "yan_duz", 0.8, 0.66, True)], nesneler=[("yangin_sondurucu", 0.44, 0.92, 0.1, "merkez")])), tarif='Kariyer gününde okul bahçesinde ekipmanını gösteren itfaiyeci.', beceri="sözcük tanıma",
  surum=2,
  uyaran='gorsel')
# 2
Q("V1", "K3 Görsel-sözcük", "kolay", "Elif's uncle sends her a photo of his workplace.\n\n**Where does Elif's uncle work, according to the photo?**", "on a farm",
  [("in a hospital", "Doktor."), ("in an office", "Bilgisayar."), ("in a school", "Öğretmen.")],
  "Meslek-iş yeri.", "Çiftçi.", "Çiftlik.", g=yer("ap_tarla", [("ciftci", "on_duz", 0.35, 0.62)], [("traktor", 0.72, 0.62, 0.28, "merkez")]), tarif="Tarlada çiftçi, traktör.", beceri="iş yeri",
  surum=2)
# 3
Q("V1", "K6 Eşleştirme", "orta",
  'On a school trip, 6A students visit three workplaces (a), (b) and (c). Ms Kaya asks them to match the jobs with the places:\n\n(1) vet (2) chef (3) librarian\n\n**Which matching of jobs and places is correct?**',
  "1-c, 2-a, 3-b", [("1-a, 2-b, 3-c", "Karışık."), ("1-b, 2-c, 3-a", "Karışık."), ("1-c, 2-b, 3-a", "Aşçı-restoran.")],
  "Meslek-yer.", '(a) restoran mutfağı – şef, (b) kütüphane – kütüphaneci, (c) hayvan kliniği – veteriner → 1-c, 2-a, 3-b.', "1-c, 2-a, 3-b.",
  g=SC(dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[dict(bg="ap_mutfak", kisiler=[("baba", "yan_gosteren", 0.4, 0.62)], nesneler=[("pizza", 0.7, 0.62, 0.16, "merkez")]), dict(bg="ap_kutuphane", kisiler=[("nine", "on_duz", 0.5, 0.62)], nesneler=[("kitap_yigini", 0.78, 0.8, 0.14, "merkez")]), dict(bg="ap_hastane", kisiler=[("doktor", "yan_gosteren", 0.35, 0.62)], nesneler=[("kedi", 0.62, 0.8, 0.14, "merkez"), ("kopek", 0.82, 0.82, 0.16, "merkez")])]), [bant(3, 1, 0.14, ["(a) restaurant", "(b) library", "(c) animal clinic"])]), tarif='Üç iş yeri paneli: restoran, kütüphane, hayvan kliniği.', beceri="eşleştirme",
  surum=2,
  uyaran='gorsel')
# 4
Q("V1", "K4 Tamamlama", "kolay", 'Zeynep is making a job dictionary, and she writes a definition under a farm photo:\n\n"A ___ grows vegetables and looks after animals."\n\n**Which word completes Zeynep\'s definition?**', "farmer",
  [("dentist", "Diş."), ("pilot", "Uçak."), ("waiter", "Restoran.")],
  "Tanımdan sözcük.", "grows vegetables.", "farmer.", g=SC(dict(bg="ap_ciftlik", kisiler=[("ciftci", "yan_gosteren", 0.55, 0.6)], nesneler=[("tavuk", 0.75, 0.95, 0.12), ("tavuk_civciv", 0.84, 0.96, 0.06)],
           ham=[lambda W, H: K.ellipse(0.24 * W, 0.86 * H, 0.17 * W, 0.07 * H, "#8B5E3C", sw=2.5) if hasattr(K, "ellipse") else "",
                lambda W, H: "".join(K.nesne("havuc", x * W, 0.885 * H, h=0.1 * H, capa="alt", aci=-45) for x in (0.12, 0.18, 0.24, 0.30, 0.36)),
                lambda W, H: K.ellipse(0.24 * W, 0.885 * H, 0.165 * W, 0.04 * H, "#7A5030", sw=0.01)])), tarif="Çiftlikte havuç ve tavuk.", beceri="tanım",
  surum=2)
# 5
Q("V1", "K3 Görsel-sözcük", "orta", 'Ece invites her friends to her home. She sends them a picture of her building.\n\n**Which type of home does Ece live in?**', "a block of flats",
  [("a detached house", "Tek ev."), ("a wooden house", "Ahşap."), ("a tent", "Çadır.")],
  "Ev türleri.", 'Görsel: 5 katlı, her katta iki daire → block of flats.', "Apartman.", g=KAT_PLANI([("5th floor", [("yatak_yan", "Flat 9", None), ("televizyon", "Flat 10 · Ece", "#FDE2E4")]), ("4th floor", [(None, "Flat 7", None), (None, "Flat 8", None)]), ("3rd floor", [(None, "Flat 5", None), (None, "Flat 6", None)]), ("2nd floor", [(None, "Flat 3", None), (None, "Flat 4", None)]), ("Ground floor", [(None, "Flat 1", None), (None, "Flat 2", None)])], baslik="Ece's Building · Gül Apartment", H=1200), tarif="Ece'nin oturduğu beş katlı binanın kesiti.", beceri="sözcük tanıma",
  surum=2,
  uyaran='grafik')
# 6
Q("V1", "K1 Öncüllü", "orta",
  'In the vocabulary lesson, Ms Kaya pins three sentences about jobs on the board.\n\n**Which of the sentences on the board are correct?**', "I and III",
  [("Only II", "Yanlış."), ("I and II", "Dişçi."), ("II and III", "II yanlış.")],
  "Meslek tanımları.", 'I doğru, II yanlış (diş hekimi ekmek satmaz), III doğru.', "I ve III.", g=PANO("True or False? · Jobs", [("ucak", "I. A pilot flies planes.", "#FFF6B3"), ("ekmek", "II. A dentist sells bread.", "#D7F0FF"), ("hastane", "III. A nurse works in a hospital.", "#E2F7D5"), ("dis_fircasi", "Think: What does a dentist do?", "#FDE2E4")]), tarif='Meslek cümleleri panosu.', beceri="sözcük anlamı",
  surum=2,
  uyaran='belge')
# 7
Q("V1", "K3 Görsel-sözcük", "orta", "Can is ill, and his dad takes him to the hospital. Can's dad takes a photo of the doctor.\n\n**What is the doctor doing at work, according to the photo?**", "She is checking a patient.",
  [("She is cooking dinner.", "Hastane."), ("She is driving a bus.", "Hastane."), ("She is selling fruit.", "Hastane.")],
  "İş rutini sözcükleri.", "Doktor, hasta çocuk.", "Hasta muayenesi.", g=yer("ap_hastane", [("doktor", "yan_gosteren", 0.4, 0.62), ("can", "yan_oturan", 0.6, 0.5, True)]), tarif="Doktor çocuğu muayene ediyor.", beceri="eylem sözcükleri", uzun=True,
  surum=2)
# 8
Q("V1", "K8 Farklı olan", "orta", 'Ali is sorting words into groups for his vocabulary notebook.\n\n**Which word is different from the others?**', "garden",
  [("teacher", "Meslek."), ("engineer", "Meslek."), ("mechanic", "Meslek.")],
  "Kategori dışı sözcük.", "Üçü meslek.", "garden.", uyaran="metin", beceri="kategori",
  surum=2)
# 9
Q("V1", "K11 Grafik", "orta", "Ece counted the workplaces in her town and made a chart for her project.\n\n**Which workplace is there the most of in Ece's town?**", "shops",
  [("hospitals", "1."), ("factories", "3."), ("schools", "5.")],
  "Grafikte sözcük.", "shops 9.", "shops.",
  g=CUBUK([1, 3, 5, 9], ["hastane", "fabrika", "okul", "market_kasasi"], 10, 5, adlar=["hospital", "factory", "school", "shop"], baslik="Workplaces in our town"), uyaran="grafik", tarif="Kasaba iş yerleri grafiği.", beceri="grafik",
  surum=2)
# 10
Q("V1", "K4 Tamamlama", "orta", 'Defne is visiting her grandma in the countryside. She writes:\n\n"My grandparents live in the countryside. Their house is made of ___."\n\n**Which word completes Defne\'s sentence, according to the picture?**', "stone",
  [("glass", "Taş."), ("snow", "Taş."), ("paper", "Taş.")],
  "Malzeme sözcükleri.", 'Görsel: ninenin evi gri taş duvarlı → stone.', "stone.", g=SAHNE_BALON(dict(bg="ap_koy", kisiler=[("nine", "on_duz", 0.18, 0.64), ("defne", "yan_duz", 0.85, 0.66, True)], nesneler=[("koy_evi", 0.5, 0.6, 0.5, "merkez")]), [(0.02, 0.03, 0.44, 0.2, 0.18, 0.34, "Our house is 100 years old. It's cool in summer!")], ad_etiket=[("Grandma", 0.18, 0.97), ("Defne", 0.85, 0.97)]), tarif='Köyde taş ev önünde nine ve Defne.', beceri="malzeme",
  surum=2,
  uyaran='gorsel')
# 11
Q("V1", "K3 Görsel-sözcük", "orta", "6B visits the science centre, and the students read a poster about a man who works there.\n\n**What is the man's job, according to the poster?**", "a scientist",
  [("a waiter", "Lab."), ("a builder", "Lab."), ("a postman", "Lab.")],
  "Meslek tanıma.", 'Afiş: laboratuvar, deney, mikroskop → scientist.', "Bilim insanı.", g=ILAN("Science Centre · Meet Dr Aksoy", "• works in a laboratory\n• does experiments every day\n• uses a microscope\n• writes reports about new medicines", sahne=dict(bg="ap_lab", kisiler=[("bilimci", "on_duz", 0.4, 0.62)], nesneler=[("mikroskop", 0.75, 0.6, 0.16, "merkez")]), renk="#E1F0FA"), tarif='Bilim merkezi afişi: Dr Aksoy.', beceri="sözcük tanıma",
  surum=2,
  uyaran='belge')
# 12
Q("V1", "K2 Anlam", "orta", 'Ece writes in her diary: "My mum works **shifts**." She also sticks her mum\'s weekly timetable in the diary.\n\n**What does "shifts" mean, according to the timetable?**', "different working times",
  [("a kind of shirt", "İlgisiz."), ("a day off", "Ters."), ("a holiday", "Ters.")],
  "Bağlamdan anlam.", 'Çizelge: bazı günler gündüz, bazı günler gece çalışıyor → farklı çalışma saatleri.', "Vardiya.", g=TABLO(["Mum's week", "Mon", "Tue", "Wed", "Thu", "Fri"], [["Work time", "day\n8–16", "night\n22–6", "day\n8–16", "night\n22–6", "day\n8–16"]], punto=32, renk="#E1F0FA"), uyaran='tablo', tarif='Annenin haftalık vardiya çizelgesi.', beceri="bağlamdan anlam",
  surum=2)
# 13
Q("V1", "K3 Görsel-sözcük", "kolay", "Every morning, Yusuf's dad and his colleagues go to work in this building. They make cars there.\n\n**What is this building, according to the picture?**", "a factory",
  [("a library", "Baca."), ("a hospital", "Baca."), ("a mosque", "Baca.")],
  "İş yeri sözcükleri.", 'Görsel: bacalı büyük üretim binası, işçiler, araba → factory.', "Fabrika.", g=SC(dict(bg="ap_sehir", kisiler=[("isci", "yan_duz", 0.15, 0.66), ("baba", "yan_duz", 0.27, 0.66)], nesneler=[("fabrika", 0.62, 0.55, 0.48, "merkez"), ("araba_mavi", 0.9, 0.86, 0.12, "merkez")])), tarif='İşçilerin girdiği araba fabrikası.', beceri="sözcük tanıma",
  surum=2,
  uyaran='gorsel')
# 14
Q("V1", "K6 Eşleştirme", "orta", "Kerem's school puts a job advert on the notice board.\n\n**Which job is the advert for?**", "a cleaner",
  [("a pilot", "Uçak."), ("a chef", "Mutfak."), ("an astronaut", "Uzay.")],
  "Araç-meslek.", 'İlan: sınıfları temizle, yerleri süpür, çöpleri boşalt → cleaner.', "Temizlik görevlisi.", g=ILAN("JOB ADVERT · Star School", "We need a person to:\n• clean the classrooms every evening\n• sweep the floors\n• empty the rubbish bins\nWork hours: 4 p.m. – 8 p.m.", ikonlar=["supurge_cocuk", "cop_torbasi"], renk="#E2F7D5", punto=44), tarif='Okulun iş ilanı: temizlik görevleri.', beceri="eşleştirme",
  surum=2,
  uyaran='belge')
# 15
Q("V1", "K4 Tamamlama", "orta", 'Zeynep sees a poster for a space camp. She writes a definition in her notebook:\n\n"An ___ is a person who travels into space."\n\n**Which word completes Zeynep\'s definition?**', "astronaut",
  [("artist", "Ressam."), ("engineer", "Mühendis."), ("actor", "Oyuncu.")],
  "Tanımdan sözcük.", 'Afiş: roketle uzaya gidiyor, uzay istasyonunda yaşıyor → astronaut.', "astronaut.", g=ILAN("Space Camp · Meet Captain Kara", "• He travels into space in a rocket.\n• He lives on a space station for six months.\n• He does experiments there.", sahne=dict(bg="ap_uzay", kisiler=[("astronot", "on_duz", 0.35, 0.65)], nesneler=[("roket", 0.75, 0.45, 0.3, "merkez")]), renk="#D7F0FF"), tarif='Uzay kampı afişi: Kaptan Kara.', beceri="tanım",
  surum=2,
  uyaran='belge')
# 16
Q("V1", "K1 Öncüllü", "zor",
  'Ms Kaya writes five words on the board: **flat · cottage · igloo · tent · garage**\n\n**I.** People live in all of them.\n**II.** "Garage" is for cars.\n**III.** An igloo is made of snow.\n\n**Which statements about the words are correct?**', "II and III",
  [("Only I", "Garaj ev değil."), ("I and II", "I yanlış."), ("I, II and III", "I yanlış.")],
  "Ev sözcükleri.", "garage arabalar için.", "II ve III.", uyaran="metin", beceri="sözcük anlamı", uzun=False,
  surum=2)
# 17
Q("V1", "K3 Görsel-sözcük", "orta", "Defne's family is on holiday in the forest, and they are staying in this house.\n\n**Which word describes the holiday house in the picture?**", "wooden",
  [("modern", "Ahşap."), ("glass", "Ahşap."), ("tall", "Tek katlı/iki kat.")],
  "Sıfat seçimi.", "Ahşap ev.", "wooden.", g=SC(dict(bg="ap_orman", nesneler=[("ahsap_ev", 0.5, 0.58, 0.4, "merkez")])), tarif="Ormanda ahşap ev.", beceri="sıfat",
  surum=2)
# 18
Q("V1", "K12 Bağlam", "orta", "Ali's dad fixes cars like this one in his garage.\n\n**What is Ali's dad's job?**", "mechanic",
  [("dentist", "Diş."), ("lawyer", "Hukuk."), ("baker", "Ekmek.")],
  "Bağlamdan meslek.", "fixes cars.", "mechanic.", g=SC(dict(bg="ap_sokak", nesneler=[("araba_kirmizi", 0.55, 0.7, 0.3, "merkez")])), tarif="Tamir edilecek araba.", beceri="bağlam",
  surum=2)
# 19
Q("V1", "K11 Tablo", "orta", "Can is completing a table about workplaces and jobs for his homework.\n\n**Which word goes in the empty box of Can's table?**", "shop assistant",
  [("farmer", "Tarla."), ("surgeon", "Hastane."), ("pilot", "Havalimanı.")],
  "Tablo tamamlama.", "shop → shop assistant.", "shop assistant.",
  g=TABLO(["Workplace", "Job"], [["!hastane:hospital", "nurse"], ["!okul:school", "teacher"], ["!market_kasasi:shop", "?"]], ikon_sutun=0, punto=34, renk="#FFF0C9"), uyaran="tablo", tarif="İş yeri-meslek tablosu.", beceri="tablo", uzun=True,
  surum=2)
# 20
Q("V1", "K2 Eş anlam", "orta", 'Defne says: "My dad is a **cook** in a hotel. He makes soup and pasta for the guests."\n\n**Which word has the same meaning as "cook" in Defne\'s sentence?**', "chef",
  [("cooker", "Ocak."), ("waiter", "Garson."), ("guest", "Misafir.")],
  "Eş anlam.", "cook = chef.", "chef.", g=SC(dict(bg="ap_mutfak", masa=[(0.47, 0.66, 0.3)], kisiler=[("baba", "yan_gosteren", 0.4, 0.62)], nesneler=[("corba_kase", 0.56, 0.665, 0.07), ("makarna_kase", 0.67, 0.665, 0.07)])), tarif="Mutfakta aşçı baba.", beceri="eş anlam",
  surum=2)

# ---------------- OYSS
OY("V1", "OYSS (görselli)", "orta", 'Four people are waiting at the bus stop on their way to work. **Answer** the questions about them.',
   [P("**Write** the job of each person (left to right).", "doctor, farmer, shop assistant (shopkeeper), cleaner", 4, "Her doğru meslek 1 puan."),
    P("**Write** where the first person works.", "In a hospital.", 1)],
   "Meslek sözcükleri.", g=kisiler([("doktor", "on_duz"), ("ciftci", "on_duz"), ("esnaf", "on_duz"), ("hizmetli", "on_duz")], zr="#EAF4E4"), tarif="Doktor, çiftçi, esnaf, temizlikçi.", beceri="sözcük",
  surum=2)
OY("V1", "OYSS (görselli)", "orta", 'A magazine page shows three different homes. **Answer** the questions.',
   [P("**Write** the name of each home (left to right).", "block of flats, detached house, wooden house", 3, "Her doğru ad 1 puan."),
    P("**Write** which one you want to live in and why.", "I want to live in the wooden house because it is quiet.", 2)],
   "Ev sözcükleri.", g=evler(["apartman", "mustakil_ev", "ahsap_ev"], zr="#FFF0E0"), tarif="Apartman, müstakil ev, ahşap ev.", beceri="sözcük",
  surum=2)
OY("V1", "OYSS (bağlam)", "kolay", 'Kerem is making a job quiz for his classmates. **Complete** his definitions.',
   [P("**Write** the job: \"This person teaches students.\"", "teacher", 1),
    P("**Write** the job: \"This person flies planes.\"", "pilot", 1),
    P("**Write** the job: \"This person helps sick animals.\"", "vet", 1)],
   "Tanım.", uyaran="metin", beceri="tanım",
  surum=2)
OY("V1", "OYSS (bağlam)", "orta", 'Ms Kaya asks the class to talk about the jobs in their families.',
   [P("**Write** two family members' jobs and workplaces.", "My mother is a nurse. She works in a hospital. My uncle is a driver. He works at a bus station.", 4, "Her kişi 2 puan.")],
   "Kişisel bağlam.", uyaran="metin", beceri="sözcük kullanma",
  surum=2)
OY("V1", "OYSS (görselli)", "zor", "Ali's job and workplace table has two empty boxes.",
   [P("**Write** the missing workplaces.", "1: fire station, 2: restaurant", 2),
    P("**Write** one sentence about the vet.", "A vet works at an animal clinic.", 2)],
   "Tablo.", g=TABLO(["Job", "Workplace"], [["firefighter", "1 ……"], ["chef", "2 ……"], ["vet", "animal clinic"]], punto=36, renk="#FCE4EC"), uyaran="tablo", tarif="Meslek-yer tablosu.", beceri="sözcük",
  surum=2)
