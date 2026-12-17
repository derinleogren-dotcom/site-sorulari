from kit6 import *

def izgara(ikonlar, su=4):
    n = len(ikonlar); sa = math.ceil(n / su); W, H = 1600, 450 * sa
    def h(W_, H_):
        o = []; cw, ch = W_ / su, H_ / sa
        for i, a in enumerate(ikonlar):
            r, c = divmod(i, su); x, y = c * cw, r * ch
            o.append(K.rect(x + 10, y + 10, cw - 20, ch - 20, "#FFFFFF", rx=14, sw=3))
            o.append(K.ikon(a)(x + cw / 2, y + ch * 0.5, min(cw, ch) * 0.55))
        return "".join(o)
    ek = [kutu((i % su) * (1 / su) + 0.01, (i // su) * (1 / sa) + 0.02, 0.06, 0.16 / sa, str(i + 1), kalin=True, maks=64) for i in range(n)]
    return SC(dict(_boyut=(W, H), ham=[h]), ek)

# 1
Q("V1", "K8 Resim ↔ sözcük", "kolay",
  "Look at the pictures.\n\n**Which word goes with picture 3?**",
  "microscope",
  [("ruler", "Resim 2."),
   ("calculator", "Resim 1."),
   ("dictionary", "Resim 4 (kitap).")],
  "Numaralı resim sözcükle eşlenir.", "1 hesap makinesi, 2 cetvel, 3 mikroskop, 4 kitap.", "microscope.",
  g=izgara(["hesap_makinesi", "cetvel", "mikroskop", "kitap_acik"]), tarif="4 numaralı sınıf nesnesi.", beceri="sınıf nesneleri")
# 2
Q("V1", "K8 Sayı yazımı", "kolay",
  "**How do we write 415 in words?**",
  "four hundred and fifteen",
  [("four hundred and fifty", "450."),
   ("forty-one", "41."),
   ("four hundred and five", "405.")],
  "Yüzler + and + onlar/birler.", "415.", "four hundred and fifteen.",
  g=SC(dict(bg="ap_sinif", kisiler=[("yusuf", "on_gosteren", 0.3, 0.6)]), [kutu(0.45, 0.12, 0.3, 0.18, "415", kalin=True, maks=120)]), tarif="Tahtada 415.", beceri="sayılar 100-500")
# 3
Q("V1", "K8 Sıra sayısı", "kolay",
  "Today is the 22nd of November.\n\n**How do we say \"22nd\"?**",
  "twenty-second",
  [("twenty-two", "Asıl sayı."),
   ("twelfth", "12th."),
   ("twentieth", "20th.")],
  "Sıra sayısı -nd ile biten second.", "22nd.", "twenty-second.",
  g=TABLO(["November"], [["!hediye_kutusu:22nd"]], punto=50), uyaran="tablo", tarif="Takvim yaprağı 22.", beceri="sıra sayıları")
# 4
Q("V1", "K6 Eylem ↔ ifade", "orta",
  "Look at pictures I–IV.\n\n**Which picture shows \"do an experiment\"?**",
  "II",
  [("I", "Resim yapma."),
   ("III", "Kitap okuma."),
   ("IV", "Şarkı/ müzik.")],
  "Sınıf etkinliği ifadeleri resimle eşlenir.", "I resim, II deney, III okuma, IV müzik.", "II.",
  g=SC(dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_sinif", kisiler=[("ayse", "yan_duz", 0.3, 0.6)], nesneler=[("tuval_sovale", 0.65, 0.97, 0.55)]),
      dict(bg="ap_lab", kisiler=[("kerem", "yan_duz", 0.3, 0.6)], nesneler=[("beherglas", 0.65, 0.8, 0.15)]),
      dict(bg="ap_kutuphane", kisiler=[("ece", "yan_oturan", 0.35, 0.6)], nesneler=[("kitap_acik", 0.65, 0.75, 0.12)]),
      dict(bg="ap_sahne", kisiler=[("yusuf", "on_duz", 0.4, 0.6)], nesneler=[("gitar", 0.7, 0.9, 0.35)])]), [bant(4, 1, 0.14, ["I", "II", "III", "IV"])], boyut=(1800, 700)),
  tarif="4 panel sınıf etkinliği.", beceri="etkinlik ifadeleri")
# 5
Q("V1", "K8 Boşluk doldurma", "kolay",
  "Teacher: \"Please ______ your hand before you speak.\"\n\n**Which word completes the sentence?**",
  "raise",
  [("close", "El kapatılmaz."),
   ("open", "Kitap açılır."),
   ("borrow", "Ödünç almak.")],
  "Eşdizim: raise your hand.", "before you speak.", "raise.",
  g=SC(dict(bg="ap_sinif", kisiler=[("can", "on_el_sallama", 0.4, 0.6)])), tarif="Can elini kaldırıyor.", beceri="sınıf ifadeleri")
# 6
Q("V1", "K5 Farklı olan", "orta",
  "**Which word is different from the others?**",
  "breakfast",
  [("worksheet", "Ders materyali."),
   ("notebook", "Ders materyali."),
   ("dictionary", "Ders materyali.")],
  "Kategori bulunur.", "Diğerleri çalışma araçları.", "breakfast.",
  g=izgara(["kitap_acik", "mektup", "kalemlik", "ekmek"]), tarif="4 numaralı nesne.", beceri="kategori")
# 7
Q("V1", "K3 Kategori", "orta",
  "**Which group shows only study routines?**",
  "revise notes – do homework – check answers",
  [("brush teeth – have a shower – get dressed", "Kişisel rutin."),
   ("play football – ride a bike – swim", "Spor."),
   ("have lunch – eat a snack – drink water", "Yeme içme.")],
  "Rutin türleri sınıflandırılır.", "study routines.", "revise, homework, check.",
  uyaran="metin", uzun=True, beceri="rutin sözcükleri")
# 8
Q("V1", "Grafikli", "orta",
  "The graph shows the number of students in four schools.\n\n**Which school has three hundred and sixty students?**",
  "School C",
  [("School A", "480."),
   ("School B", "240."),
   ("School D", "120.")],
  "Sayı sözcüğü grafik değeriyle eşlenir.", "A 480, B 240, C 360, D 120.", "C.",
  g=CUBUK([480, 240, 360, 120], ["okul", "okul", "okul", "okul"], 500, 5, adlar=["A", "B", "C", "D"], baslik="Students in four schools"), uyaran="grafik", tarif="Okul öğrenci sayıları grafiği.", beceri="sayılar")
# 9
Q("V1", "K8 Sıra sayısı", "orta",
  "Look at the line. Count from the left. Ayşe is the fifth student from the left.\n\n**Which number shows Ayşe?**",
  "5",
  [("4", "fourth."),
   ("3", "third."),
   ("1", "first.")],
  "fifth = 5.", "Sırada numaralı öğrenciler.", "5.",
  g=SC(dict(bg="ap_sinif", kisiler=[(n, "yan_duz", 0.12 + i * 0.16, 0.55) for i, n in enumerate(["ali", "elif", "kerem", "ece", "ayse", "yusuf"])]),
       [kutu(0.07 + i * 0.16, 0.05, 0.1, 0.1, str(i + 1), kalin=True, maks=56) for i in range(6)]), tarif="Sırada 6 öğrenci.", beceri="sıra sayıları")
# 10
Q("V1", "K6 Eşleştirme", "orta",
  "**Which word matches the definition?** \"A book that gives the meanings of words.\"",
  "dictionary",
  [("diary", "Günlük."),
   ("timetable", "Ders programı."),
   ("worksheet", "Çalışma kâğıdı.")],
  "Tanım-sözcük eşleşmesi.", "meanings of words.", "dictionary.",
  uyaran="metin", beceri="tanım")
# 11
Q("V1", "K1 Öncüllü", "zor",
  "Look at the pictures.\n\n**I.** Picture 1: take notes\n**II.** Picture 2: work in pairs\n**III.** Picture 3: give a presentation\n\n**Which of the matches are correct?**",
  "I, II and III",
  [("Only I", "II ve III de doğru."),
   ("I and II", "III de doğru."),
   ("II and III", "I de doğru.")],
  "Her eşleşme resimle kontrol edilir.", "1 not alma, 2 ikili, 3 sunum.", "Hepsi.",
  g=SC(dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(bg="ap_sinif", masa=[(0.25, 0.66, 0.5)], kisiler=[("kerem", "yan_oturan", 0.3, 0.56)], nesneler=[("kalem", 0.55, 0.665, 0.08), ("mektup", 0.65, 0.665, 0.07)]),
      dict(bg="ap_sinif", masa=[(0.15, 0.66, 0.7)], kisiler=[("ece", "yan_oturan", 0.2, 0.56), ("ayse", "yan_oturan", 0.8, 0.56, True)]),
      dict(bg="ap_sinif", kisiler=[("yusuf", "on_gosteren", 0.5, 0.62)], nesneler=[("projeksiyon", 0.85, 0.4, 0.12, "merkez")])]), [bant(3, 1, 0.14, ["1", "2", "3"])]),
  tarif="3 panel: not alma, ikili, sunum.", beceri="etkinlik sözcükleri")
# 12
Q("V1", "K8 Boşluk doldurma", "orta",
  "\"Our class has a ______. It shows our lessons for every day of the week.\"\n\n**Which word completes the sentence?**",
  "timetable",
  [("calendar", "Tarihler; ders değil."),
   ("dictionary", "Sözcük anlamı."),
   ("notebook", "Not defteri.")],
  "Bağlamdan sözcük.", "lessons for every day.", "timetable.",
  g=TABLO(["", "Mon", "Tue", "Wed"], [["1st", "!kitap_acik", "!hesap_makinesi", "!mikroskop"], ["2nd", "!boya_paleti", "!dunya", "!gitar"]], punto=36), uyaran="tablo", tarif="İkonlu ders programı.", beceri="bağlamda sözcük")
# 13
Q("V1", "K9 Tanım", "zor",
  "**Which definition is <u>NOT</u> correct?**",
  "revise: to sleep after lunch",
  [("absent: not at school", "Doğru."),
   ("quiz: a short test", "Doğru."),
   ("pair work: working with one friend", "Doğru.")],
  "Sözcük-tanım uyumu.", "revise = tekrar etmek.", "revise tanımı yanlış.",
  kt="olumsuz", uyaran="metin", uzun=True, beceri="tanım")
# 14
Q("V1", "K8 Sayı", "zor",
  "Ayşe has 125 stickers. Ece gives her 75 more.\n\n**How many stickers does Ayşe have now?**",
  "two hundred",
  [("one hundred and ninety", "125+75 = 200."),
   ("two hundred and fifty", "Hesap hatası."),
   ("one hundred and fifty", "Hesap hatası.")],
  "Sayı işlemi + yazımı.", "125 + 75.", "200 = two hundred.",
  g=SC(dict(bg="ap_sinif", kisiler=[("ece", "yan_duz", 0.3, 0.55), ("ayse", "yan_duz", 0.65, 0.55, True)], nesneler=[("koli", 0.47, 0.6, 0.12)])), tarif="Ece Ayşe'ye kutu veriyor.", beceri="sayılar")
# 15
Q("V1", "K2 En uygun", "orta",
  "Kerem doesn't understand a word in the text.\n\n**What does he say to his teacher?**",
  "Excuse me, what does this word mean?",
  [("Excuse me, can I open the window?", "İlgisiz."),
   ("Excuse me, what time is it?", "İlgisiz."),
   ("Excuse me, where is the canteen?", "İlgisiz.")],
  "Sınıf dili kalıbı.", "Anlamını bilmiyor.", "What does this word mean?",
  g=SC(dict(bg="ap_sinif", kisiler=[("kerem", "yan_duz", 0.35, 0.56), ("ogrt_k", "yan_duz", 0.7, 0.7, True)], nesneler=[("kitap_acik", 0.5, 0.55, 0.1, "merkez")], dusunce=[(0.05, 0.03, 0.3, 0.25, 0.3, 0.3, ["yuz:uzgun"])])),
  tarif="Kerem kitapla öğretmene soruyor.", beceri="sınıf dili")
# 16
Q("V1", "K6 Zıt anlam", "kolay",
  "**Which pair is opposite?**",
  "easy – difficult",
  [("quick – fast", "Eş anlam."),
   ("quiet – silent", "Eş anlam."),
   ("big – large", "Eş anlam.")],
  "Zıt anlamlı çift.", "easy/difficult.", "easy – difficult.",
  uyaran="metin", beceri="zıt anlam")
# 17
Q("V1", "K8 Sıra sayısı", "zor",
  "Look at the calendar.\n\n**Which day is the science fair?**",
  "the fifteenth of October",
  [("the fifth of October", "5th."),
   ("the fiftieth of October", "Yok."),
   ("the twenty-fifth of October", "25th.")],
  "Takvimdeki sıra sayısı yazıyla okunur.", "Mikroskop 15th.", "fifteenth.",
  g=TABLO(["October", "", ""], [["!kitap_acik:5th", "!mikroskop:15th", "!gitar:25th"]], punto=40), uyaran="tablo", tarif="Ekim takvimi ikonlu.", beceri="sıra sayıları")
# 18
Q("V1", "K8 Boşluk doldurma", "orta",
  "\"Elif is ______ today. She is ill, so she is at home.\"\n\n**Which word completes the sentence?**",
  "absent",
  [("present", "Okulda olmak."),
   ("early", "Hasta-evde ile çelişir."),
   ("ready", "Uygun değil.")],
  "Bağlam: hasta, evde.", "ill, at home.", "absent.",
  g=SC(dict(bg="ap_yatak_oda", kisiler=[("elif", "yan_uyuyan", 0.45, 0.25, False, 0.62)], nesneler=[("termometre", 0.75, 0.6, 0.12)])), tarif="Elif yatakta hasta.", beceri="sınıf sözcükleri")
# 19
Q("V1", "K2 En uygun", "orta",
  "**Which sentence uses \"revise\" correctly?**",
  "I revise my notes before the exam.",
  [("I revise my bike to school.", "Anlamsız."),
   ("I revise breakfast at seven.", "Anlamsız."),
   ("I revise the door.", "Anlamsız.")],
  "Sözcük bağlamda doğru kullanılır.", "revise = tekrar etmek.", "revise my notes.",
  uyaran="metin", beceri="sözcük kullanımı")
# 20
Q("V1", "K8 Resim ↔ sözcük", "orta",
  "Look at the pictures.\n\n**Which picture shows \"goggles\"?**",
  "2",
  [("1", "Önlük."),
   ("3", "Damlalık."),
   ("4", "Büyüteç.")],
  "Laboratuvar nesneleri.", "1 önlük, 2 gözlük, 3 damlalık, 4 büyüteç.", "2.",
  g=izgara(["lab_onlugu", "koruyucu_gozluk", "damlalik", "buyutec"]), tarif="4 laboratuvar nesnesi.", beceri="lab sözcükleri")

# ---------------- OYSS
OY("V1", "OYSS (görselli)", "kolay",
   "Look at the pictures. **Write** the names.",
   [P("**Write** the names of objects 1–4.", "1 ruler, 2 calculator, 3 dictionary/book, 4 pencil case", 4, "Her doğru ad 1 puan.")],
   "Nesne adları.", g=izgara(["cetvel", "hesap_makinesi", "kitap_yigini", "kalemlik"]), tarif="4 sınıf nesnesi.", beceri="nesneler")

OY("V1", "OYSS (bağlam)", "orta",
   "**Write** the numbers in words.",
   [P("130", "one hundred and thirty", 1), P("275", "two hundred and seventy-five", 1), P("490", "four hundred and ninety", 1), P("21st", "twenty-first", 1), P("43rd", "forty-third", 1)],
   "Sayı yazımı.", uyaran="metin", beceri="sayılar")

OY("V1", "OYSS (görselli)", "orta",
   "Look at the classroom activities.",
   [P("**Write** the activities in pictures I–III.", "I do an experiment, II work in groups, III give a presentation", 3, "Her doğru ifade 1 puan."),
    P("**Write** which activity you like most and why.", "I like experiments because they are fun.", 2)],
   "Etkinlik sözcükleri.", g=SC(dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
       dict(bg="ap_lab", kisiler=[("ece", "yan_duz", 0.3, 0.6)], nesneler=[("erlenmayer", 0.65, 0.8, 0.15)]),
       dict(bg="ap_sinif", masa=[(0.1, 0.66, 0.8)], kisiler=[("ali", "yan_oturan", 0.15, 0.56), ("defne", "yan_oturan", 0.85, 0.56, True), ("emre", "on_duz", 0.5, 0.52, False, 0.66)]),
       dict(bg="ap_sinif", kisiler=[("zeynep", "on_gosteren", 0.5, 0.62)], nesneler=[("pano_bos", 0.8, 0.4, 0.25, "merkez")])]), [bant(3, 1, 0.14, ["I", "II", "III"])]),
   tarif="3 panel: deney, grup, sunum.", beceri="etkinlikler")

OY("V1", "OYSS (bağlam)", "orta",
   "Complete the sentences with: **absent – revise – timetable – raise**",
   [P("\"Look at the ______. We have Science now.\"", "timetable", 1), P("\"______ your hand, please.\"", "Raise", 1),
    P("\"Can is ______. He is ill.\"", "absent", 1), P("\"I ______ my notes every evening.\"", "revise", 1)],
   "Bağlamda sözcük.", uyaran="metin", beceri="bağlamda sözcük")

OY("V1", "OYSS (görselli)", "kolay",
   "Look at the race results.",
   [P("**Write** each student's place in words.", "Kerem – first, Ece – second, Ayşe – third, Yusuf – fourth", 4, "Her doğru 1 puan.")],
   "Sıra sayıları.", g=TABLO(["Student", "Place"], [["Kerem", "1st"], ["Ece", "2nd"], ["Ayşe", "3rd"], ["Yusuf", "4th"]], ikon_sutun=["kerem_on_duz", "ece_on_duz", "ayse_on_duz", "yusuf_on_duz"], renk="#FFF2C2"),
   uyaran="tablo", tarif="Yarış sonuç tablosu.", beceri="sıra sayıları")
