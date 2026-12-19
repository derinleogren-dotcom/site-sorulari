from t4_ortak import *
def tek(kisi, bg=None, zr="#F3EEFB", ek=None):
    d = dict(kisiler=[(kisi, "on_duz", 0.5, 0.8 if not bg else 0.62)])
    if bg: d["bg"] = bg
    else: d["zemin_renk"] = zr
    if ek: d["nesneler"] = ek
    return SC(d)
# 1
Q("V1", "K3 Görsel-sözcük", "kolay", "Look at the picture.\n\n**What is his job?**", "firefighter",
  [("farmer", "Tarla."), ("cook", "Mutfak."), ("pilot", "Uçak.")],
  "Görsel-meslek.", "Kask, üniforma.", "İtfaiyeci.", g=tek("itfaiye", zr="#FDECEA"), tarif="İtfaiyeci.", beceri="sözcük tanıma")
# 2
Q("V1", "K3 Görsel-sözcük", "kolay", "Look at the picture.\n\n**Where does this person work?**", "on a farm",
  [("in a hospital", "Doktor."), ("in an office", "Bilgisayar."), ("in a school", "Öğretmen.")],
  "Meslek-iş yeri.", "Çiftçi.", "Çiftlik.", g=yer("ap_tarla", [("ciftci", "on_duz", 0.35, 0.62)], [("traktor", 0.72, 0.62, 0.28, "merkez")]), tarif="Tarlada çiftçi, traktör.", beceri="iş yeri")
# 3
Q("V1", "K6 Eşleştirme", "orta",
  "Match the jobs with the places.\n\n(1) vet (2) chef (3) librarian\n(a) restaurant (b) library (c) animal clinic\n\n**Which matching is correct?**",
  "1-c, 2-a, 3-b", [("1-a, 2-b, 3-c", "Karışık."), ("1-b, 2-c, 3-a", "Karışık."), ("1-c, 2-b, 3-a", "Aşçı-restoran.")],
  "Meslek-yer.", "vet-clinic, chef-restaurant, librarian-library.", "1-c, 2-a, 3-b.",
  g=evler(["kedi", "pizza", "kitap_yigini"], zr="#FFF0C9"), tarif="Kedi, pizza, kitap yığını.", beceri="eşleştirme")
# 4
Q("V1", "K4 Tamamlama", "kolay", "\"A ___ grows vegetables and looks after animals.\"\n\n**Which word completes the sentence?**", "farmer",
  [("dentist", "Diş."), ("pilot", "Uçak."), ("waiter", "Restoran.")],
  "Tanımdan sözcük.", "grows vegetables.", "farmer.", g=SC(dict(bg="ap_ciftlik", kisiler=[("ciftci", "yan_gosteren", 0.55, 0.6)], nesneler=[("tavuk", 0.75, 0.95, 0.12), ("tavuk_civciv", 0.84, 0.96, 0.06)],
           ham=[lambda W, H: K.ellipse(0.24 * W, 0.86 * H, 0.17 * W, 0.07 * H, "#8B5E3C", sw=2.5) if hasattr(K, "ellipse") else "",
                lambda W, H: "".join(K.nesne("havuc", x * W, 0.885 * H, h=0.1 * H, capa="alt", aci=-45) for x in (0.12, 0.18, 0.24, 0.30, 0.36)),
                lambda W, H: K.ellipse(0.24 * W, 0.885 * H, 0.165 * W, 0.04 * H, "#7A5030", sw=0.01)])), tarif="Çiftlikte havuç ve tavuk.", beceri="tanım")
# 5
Q("V1", "K3 Görsel-sözcük", "orta", "Look at the picture.\n\n**Which type of home is it?**", "a block of flats",
  [("a detached house", "Tek ev."), ("a wooden house", "Ahşap."), ("a tent", "Çadır.")],
  "Ev türleri.", "Çok katlı bina.", "Apartman.", g=SC(dict(zemin_renk="#E1F0FA", nesneler=[("apartman", 0.5, 0.5, 0.4, "merkez")])), tarif="Apartman.", beceri="sözcük tanıma")
# 6
Q("V1", "K1 Öncüllü", "orta",
  "**I.** A pilot flies planes.\n**II.** A dentist sells bread.\n**III.** A nurse works in a hospital.\n\n**Which are correct?**", "I and III",
  [("Only II", "Yanlış."), ("I and II", "Dişçi."), ("II and III", "II yanlış.")],
  "Meslek tanımları.", "pilot, nurse doğru.", "I ve III.", g=SC(dict(zemin_renk="#E8EEF5", nesneler=[("ucak", 0.2, 0.45, 0.3, "merkez"), ("ekmek", 0.52, 0.5, 0.14, "merkez"), ("hastane", 0.82, 0.45, 0.28, "merkez")])), tarif="Uçak, ekmek, hastane.", beceri="sözcük anlamı")
# 7
Q("V1", "K3 Görsel-sözcük", "orta", "Look at the picture.\n\n**What is she doing at work?**", "She is checking a patient.",
  [("She is cooking dinner.", "Hastane."), ("She is driving a bus.", "Hastane."), ("She is selling fruit.", "Hastane.")],
  "İş rutini sözcükleri.", "Doktor, hasta çocuk.", "Hasta muayenesi.", g=yer("ap_hastane", [("doktor", "yan_gosteren", 0.4, 0.62), ("can", "yan_oturan", 0.6, 0.5, True)]), tarif="Doktor çocuğu muayene ediyor.", beceri="eylem sözcükleri", uzun=True)
# 8
Q("V1", "K8 Farklı olan", "orta", "**Which word is different?**", "garden",
  [("teacher", "Meslek."), ("engineer", "Meslek."), ("mechanic", "Meslek.")],
  "Kategori dışı sözcük.", "Üçü meslek.", "garden.", uyaran="metin", beceri="kategori")
# 9
Q("V1", "K11 Grafik", "orta", "Look at the chart about workplaces in Ece's town.\n\n**Which workplace is there the most of?**", "shops",
  [("hospitals", "1."), ("factories", "3."), ("schools", "5.")],
  "Grafikte sözcük.", "shops 9.", "shops.",
  g=CUBUK([1, 3, 5, 9], ["hastane", "fabrika", "okul", "market_kasasi"], 10, 5, adlar=["hospital", "factory", "school", "shop"], baslik="Workplaces in our town"), uyaran="grafik", tarif="Kasaba iş yerleri grafiği.", beceri="grafik")
# 10
Q("V1", "K4 Tamamlama", "orta", "\"My grandparents live in the countryside. Their house is made of ___.\"\n\n**Look at the picture. Which word completes it?**", "stone",
  [("glass", "Taş."), ("snow", "Taş."), ("paper", "Taş.")],
  "Malzeme sözcükleri.", "Taş ev.", "stone.", g=SC(dict(bg="ap_koy", nesneler=[("koy_evi", 0.6, 0.55, 0.38, "merkez")], kisiler=[("nine", "on_duz", 0.2, 0.8)])), tarif="Köyde taş ev ve nine.", beceri="malzeme")
# 11
Q("V1", "K3 Görsel-sözcük", "orta", "Look at the picture.\n\n**Who is he?**", "a scientist",
  [("a waiter", "Lab."), ("a builder", "Lab."), ("a postman", "Lab.")],
  "Meslek tanıma.", "Laboratuvar, mikroskop.", "Bilim insanı.", g=yer("ap_lab", [("bilimci", "on_duz", 0.4, 0.62)], [("deney_tupu_spor", 0.75, 0.6, 0.12, "merkez")]), tarif="Laboratuvarda bilim insanı.", beceri="sözcük tanıma")
# 12
Q("V1", "K2 Anlam", "orta", "\"My mum works **shifts**. Sometimes she works in the day, sometimes at night.\"\n\n**What does \"shifts\" mean?**", "different working times",
  [("a kind of shirt", "İlgisiz."), ("a day off", "Ters."), ("a holiday", "Ters.")],
  "Bağlamdan anlam.", "sometimes day, sometimes night.", "Vardiya.", g=TABLO(["Week", "Mon", "Tue", "Wed"], [["Mum", "day", "night", "day"]], punto=36, renk="#E1F0FA"), uyaran="tablo", tarif="Vardiya tablosu.", beceri="bağlamdan anlam")
# 13
Q("V1", "K3 Görsel-sözcük", "kolay", "Look at the picture.\n\n**What is this building?**", "a factory",
  [("a library", "Baca."), ("a hospital", "Baca."), ("a mosque", "Baca.")],
  "İş yeri sözcükleri.", "Baca, hangar.", "Fabrika.", g=SC(dict(zemin_renk="#E8EEF5", nesneler=[("fabrika", 0.5, 0.5, 0.45, "merkez")])), tarif="Fabrika.", beceri="sözcük tanıma")
# 14
Q("V1", "K6 Eşleştirme", "orta", "Look at the tools.\n\n**Which job uses them?**", "a cleaner",
  [("a pilot", "Uçak."), ("a chef", "Mutfak."), ("an astronaut", "Uzay.")],
  "Araç-meslek.", "Süpürge, kova.", "Temizlik görevlisi.", g=SC(dict(zemin_renk="#EAF4E4", nesneler=[("supurge_cocuk", 0.35, 0.5, 0.25, "merkez"), ("cop_torbasi", 0.65, 0.6, 0.18, "merkez")])), tarif="Süpürge ve çöp torbası.", beceri="eşleştirme")
# 15
Q("V1", "K4 Tamamlama", "orta", "\"An ___ is a person who travels into space.\"\n\n**Which word completes the sentence?**", "astronaut",
  [("artist", "Ressam."), ("engineer", "Mühendis."), ("actor", "Oyuncu.")],
  "Tanımdan sözcük.", "space.", "astronaut.", g=SC(dict(bg="ap_uzay", nesneler=[("roket", 0.5, 0.45, 0.3, "merkez")])), tarif="Uzayda roket.", beceri="tanım")
# 16
Q("V1", "K1 Öncüllü", "zor",
  "Read the words: **flat · cottage · igloo · tent · garage**\n\n**I.** People live in all of them.\n**II.** \"Garage\" is for cars.\n**III.** An igloo is made of snow.\n\n**Which are correct?**", "II and III",
  [("Only I", "Garaj ev değil."), ("I and II", "I yanlış."), ("I, II and III", "I yanlış.")],
  "Ev sözcükleri.", "garage arabalar için.", "II ve III.", uyaran="metin", beceri="sözcük anlamı", uzun=False)
# 17
Q("V1", "K3 Görsel-sözcük", "orta", "Look at the picture.\n\n**Which word describes the house?**", "wooden",
  [("modern", "Ahşap."), ("glass", "Ahşap."), ("tall", "Tek katlı/iki kat.")],
  "Sıfat seçimi.", "Ahşap ev.", "wooden.", g=SC(dict(bg="ap_orman", nesneler=[("ahsap_ev", 0.5, 0.58, 0.4, "merkez")])), tarif="Ormanda ahşap ev.", beceri="sıfat")
# 18
Q("V1", "K12 Bağlam", "orta", "Ali's dad fixes cars like this one in his garage.\n\n**What is his job?**", "mechanic",
  [("dentist", "Diş."), ("lawyer", "Hukuk."), ("baker", "Ekmek.")],
  "Bağlamdan meslek.", "fixes cars.", "mechanic.", g=SC(dict(bg="ap_sokak", nesneler=[("araba_kirmizi", 0.55, 0.7, 0.3, "merkez")])), tarif="Tamir edilecek araba.", beceri="bağlam")
# 19
Q("V1", "K11 Tablo", "orta", "Look at the table.\n\n**Which word goes in the empty box?**", "shop assistant",
  [("farmer", "Tarla."), ("surgeon", "Hastane."), ("pilot", "Havalimanı.")],
  "Tablo tamamlama.", "shop → shop assistant.", "shop assistant.",
  g=TABLO(["Workplace", "Job"], [["!hastane:hospital", "nurse"], ["!okul:school", "teacher"], ["!market_kasasi:shop", "?"]], ikon_sutun=0, punto=34, renk="#FFF0C9"), uyaran="tablo", tarif="İş yeri-meslek tablosu.", beceri="tablo", uzun=True)
# 20
Q("V1", "K2 Eş anlam", "orta", "\"My dad is a **cook** in a hotel.\"\n\n**Which word has the same meaning as \"cook\" here?**", "chef",
  [("cooker", "Ocak."), ("waiter", "Garson."), ("guest", "Misafir.")],
  "Eş anlam.", "cook = chef.", "chef.", g=SC(dict(bg="ap_mutfak", masa=[(0.47, 0.66, 0.3)], kisiler=[("baba", "yan_gosteren", 0.4, 0.62)], nesneler=[("corba_kase", 0.56, 0.665, 0.07), ("makarna_kase", 0.67, 0.665, 0.07)])), tarif="Mutfakta aşçı baba.", beceri="eş anlam")

# ---------------- OYSS
OY("V1", "OYSS (görselli)", "orta", "Look at the people.",
   [P("**Write** the job of each person (left to right).", "doctor, farmer, shop assistant (shopkeeper), cleaner", 4, "Her doğru meslek 1 puan."),
    P("**Write** where the first person works.", "In a hospital.", 1)],
   "Meslek sözcükleri.", g=kisiler([("doktor", "on_duz"), ("ciftci", "on_duz"), ("esnaf", "on_duz"), ("hizmetli", "on_duz")], zr="#EAF4E4"), tarif="Doktor, çiftçi, esnaf, temizlikçi.", beceri="sözcük")
OY("V1", "OYSS (görselli)", "orta", "Look at the homes.",
   [P("**Write** the name of each home (left to right).", "block of flats, detached house, wooden house", 3, "Her doğru ad 1 puan."),
    P("**Write** which one you want to live in and why.", "I want to live in the wooden house because it is quiet.", 2)],
   "Ev sözcükleri.", g=evler(["apartman", "mustakil_ev", "ahsap_ev"], zr="#FFF0E0"), tarif="Apartman, müstakil ev, ahşap ev.", beceri="sözcük")
OY("V1", "OYSS (bağlam)", "kolay", "Complete the definitions.",
   [P("**Write** the job: \"This person teaches students.\"", "teacher", 1),
    P("**Write** the job: \"This person flies planes.\"", "pilot", 1),
    P("**Write** the job: \"This person helps sick animals.\"", "vet", 1)],
   "Tanım.", uyaran="metin", beceri="tanım")
OY("V1", "OYSS (bağlam)", "orta", "Think about your family.",
   [P("**Write** two family members' jobs and workplaces.", "My mother is a nurse. She works in a hospital. My uncle is a driver. He works at a bus station.", 4, "Her kişi 2 puan.")],
   "Kişisel bağlam.", uyaran="metin", beceri="sözcük kullanma")
OY("V1", "OYSS (görselli)", "zor", "Look at the table.",
   [P("**Write** the missing workplaces.", "1: fire station, 2: restaurant", 2),
    P("**Write** one sentence about the vet.", "A vet works at an animal clinic.", 2)],
   "Tablo.", g=TABLO(["Job", "Workplace"], [["firefighter", "1 ……"], ["chef", "2 ……"], ["vet", "animal clinic"]], punto=36, renk="#FCE4EC"), uyaran="tablo", tarif="Meslek-yer tablosu.", beceri="sözcük")
