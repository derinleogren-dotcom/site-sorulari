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
  'Before the Science lesson, Mr Demir shows four numbered pictures of things in the lab and the classroom.\n\n**Which word goes with picture 3?**',
  "microscope",
  [("ruler", "Resim 2."),
   ("calculator", "Resim 1."),
   ("dictionary", "Resim 4 (kitap).")],
  "Numaralı resim sözcükle eşlenir.", "1 hesap makinesi, 2 cetvel, 3 mikroskop, 4 kitap.", "microscope.",
  g=izgara(["hesap_makinesi", "cetvel", "mikroskop", "kitap_acik"]), tarif="4 numaralı sınıf nesnesi.", beceri="sınıf nesneleri",
  surum=2)
# 2
Q("V1", "K8 Sayı yazımı", "kolay",
  'The school librarian counts the books in the library and writes the numbers in a table.\n\n**How do we say the number of storybooks in words?**',
  "four hundred and fifteen",
  [("four hundred and fifty", "450."),
   ("forty-one", "41."),
   ("four hundred and five", "405.")],
  "Yüzler + and + onlar/birler.", 'Tablo: storybooks 415, comics 150, science books 230.', "four hundred and fifteen.",
  g=TABLO(["School Library", "Number of books"], [["!kitap_yigini:storybooks", "415"], ["!gazete:comics", "150"], ["!mikroskop:science books", "230"]], renk="#E2F7D5", punto=48), tarif='Kütüphane kitap sayıları tablosu (415, 150, 230).', beceri="sayılar 100-500",
  surum=2,
  uyaran='tablo')
# 3
Q("V1", "K8 Sıra sayısı", "kolay",
  "Ece circles her birthday on the November calendar.\n\n**How do we say the date of Ece's birthday?**",
  'the twenty-second of November',
  [('the twenty-two of November', 'Tarihte sıra sayısı kullanılır.'),
      ('the twelfth of November', 'Takvimde 22 işaretli, 12 değil.'),
      ('the twentieth of November', '20 değil 22.')],
  "Sıra sayısı -nd ile biten second.", "Takvim: 22 Kasım 'Ece's birthday'.", 'the twenty-second of November.',
  g=TAKVIM_AY("NOVEMBER", 6, 30, {22: ("hediye_kutusu", "Ece's birthday", "#FDE2E4"), 12: ("kitap_acik", "Book club", None), 24: ("cicek_saksi_pembe", "Teachers' Day", None)}), uyaran='tablo', tarif="Kasım takvimi: 22 Ece'nin doğum günü, 12 kitap kulübü, 24 Öğretmenler Günü.", beceri="sıra sayıları",
  surum=2)
# 4
Q("V1", "K6 Eylem ↔ ifade", "orta",
  'Four groups are doing different activities in the Science lesson in pictures I–IV.\n\n**Which picture shows "do an experiment"?**',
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
  tarif="4 panel sınıf etkinliği.", beceri="etkinlik ifadeleri",
  surum=2)
# 5
Q("V1", "K8 Boşluk doldurma", "kolay",
  '6C has a poster of class rules on the wall, but one word on the poster is missing.\n\n**Which word completes rule 2 on the poster?**',
  "raise",
  [("close", "El kapatılmaz."),
   ("open", "Kitap açılır."),
   ("borrow", "Ödünç almak.")],
  "Eşdizim: raise your hand.", "Afiş: '2. ____ your hand before you speak.' .", "raise.",
  g=ILAN("6C Class Rules", "1. Listen to the teacher.\n2. ______ your hand before you speak.\n3. Work quietly in pairs.\n4. Check your answers.", sahne=dict(bg="ap_sinif", kisiler=[("ali", "yan_yukari", 0.5, 0.72)]), renk="#D7F0FF"), tarif='Sınıf kuralları afişi; 2. kural boş; sınıfta öğrenci resmi.', beceri="sınıf ifadeleri",
  surum=2,
  uyaran='belge')
# 6
Q("V1", "K5 Farklı olan", "orta",
  'Defne is putting her things in her school bag. Three of the words are things for studying.\n\n**Which word is different from the others?**',
  "breakfast",
  [("worksheet", "Ders materyali."),
   ("notebook", "Ders materyali."),
   ("dictionary", "Ders materyali.")],
  "Kategori bulunur.", "Diğerleri çalışma araçları.", "breakfast.",
  g=izgara(["kitap_acik", "mektup", "kalemlik", "ekmek"]), tarif="4 numaralı nesne.", beceri="kategori",
  surum=2)
# 7
Q("V1", "K3 Kategori", "orta",
  'Kerem writes groups of daily activities in his vocabulary notebook.\n\n**Which group shows only study routines?**',
  "revise notes – do homework – check answers",
  [("brush teeth – have a shower – get dressed", "Kişisel rutin."),
   ("play football – ride a bike – swim", "Spor."),
   ("have lunch – eat a snack – drink water", "Yeme içme.")],
  "Rutin türleri sınıflandırılır.", "study routines.", "revise, homework, check.",
  uyaran="metin", uzun=True, beceri="rutin sözcükleri",
  surum=2)
# 8
Q("V1", "Grafikli", "orta",
  'A newspaper compares the number of students in four schools in the town.\n\n**Which school has three hundred and sixty students?**',
  "School C",
  [("School A", "480."),
   ("School B", "240."),
   ("School D", "120.")],
  "Sayı sözcüğü grafik değeriyle eşlenir.", "A 480, B 240, C 360, D 120.", "C.",
  g=CUBUK([480, 240, 360, 120], ["okul", "okul", "okul", "okul"], 500, 5, adlar=["A", "B", "C", "D"], baslik="Students in four schools"), uyaran="grafik", tarif="Okul öğrenci sayıları grafiği.", beceri="sayılar",
  surum=2)
# 9
Q("V1", "K8 Sıra sayısı", "orta",
  "Six students are waiting in a line in front of the canteen. Ms Kaya counts them from the left.\n\n**What is Ayşe's place in the line from the left?**",
  'fifth',
  [('fourth', 'Soldan dördüncü Ali.'),
      ('sixth', 'Soldan altıncı Yusuf.'),
      ('third', 'Soldan üçüncü Can.')],
  'Görselde soldan sayılır ve sıra sayısıyla söylenir.', 'Soldan: Kerem, Ece, Can, Ali, Ayşe, Yusuf.', 'Ayşe beşinci (fifth).',
  g=SC(dict(bg="ap_sinif", kisiler=[("kerem", "yan_duz", 0.1, 0.58), ("ece", "yan_duz", 0.25, 0.56), ("can", "yan_duz", 0.4, 0.58), ("ali", "yan_duz", 0.55, 0.58), ("ayse", "yan_duz", 0.7, 0.56), ("yusuf", "yan_duz", 0.85, 0.58)], ham=AD_ETIKET([("Kerem", 0.1, 0.96), ("Ece", 0.25, 0.96), ("Can", 0.4, 0.96), ("Ali", 0.55, 0.96), ("Ayşe", 0.7, 0.96), ("Yusuf", 0.85, 0.96)])[0]), AD_ETIKET([("Kerem", 0.1, 0.96), ("Ece", 0.25, 0.96), ("Can", 0.4, 0.96), ("Ali", 0.55, 0.96), ("Ayşe", 0.7, 0.96), ("Yusuf", 0.85, 0.96)])[1]), tarif='Sırada bekleyen altı öğrenci, ad etiketli.', beceri="sıra sayıları",
  surum=2)
# 10
Q("V1", "K6 Eşleştirme", "orta",
  'In a word game, Elif reads a definition: "A book that gives the meanings of words."\n\n**Which word matches Elif\'s definition?**',
  "dictionary",
  [("diary", "Günlük."),
   ("timetable", "Ders programı."),
   ("worksheet", "Çalışma kâğıdı.")],
  "Tanım-sözcük eşleşmesi.", "meanings of words.", "dictionary.",
  uyaran="metin", beceri="tanım",
  surum=2)
# 11
Q("V1", "K1 Öncüllü", "zor",
  'Ms Kaya takes three photos of 6B during the week.\n\n**I.** Picture 1: take notes\n**II.** Picture 2: work in pairs\n**III.** Picture 3: give a presentation\n\n**Which of the matches are correct?**',
  "I, II and III",
  [("Only I", "II ve III de doğru."),
   ("I and II", "III de doğru."),
   ("II and III", "I de doğru.")],
  "Her eşleşme resimle kontrol edilir.", "1 not alma, 2 ikili, 3 sunum.", "Hepsi.",
  g=SC(dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(bg="ap_sinif", masa=[(0.25, 0.66, 0.5)], kisiler=[("kerem", "yan_oturan", 0.3, 0.56)], nesneler=[("kalem", 0.55, 0.665, 0.08), ("mektup", 0.65, 0.665, 0.07)]),
      dict(bg="ap_sinif", masa=[(0.15, 0.66, 0.7)], kisiler=[("ece", "yan_oturan", 0.2, 0.56), ("ayse", "yan_oturan", 0.8, 0.56, True)]),
      dict(bg="ap_sinif", kisiler=[("yusuf", "on_gosteren", 0.5, 0.62)], nesneler=[("projeksiyon", 0.85, 0.4, 0.12, "merkez")])]), [bant(3, 1, 0.14, ["1", "2", "3"])]),
  tarif="3 panel: not alma, ikili, sunum.", beceri="etkinlik sözcükleri",
  surum=2)
# 12
Q("V1", "K8 Boşluk doldurma", "orta",
  'Yusuf is new in 6A. On the first day, Kerem shows him the chart on the classroom wall:\n\n"Look! This is our ______. We check it every morning."\n\n**Which word completes Kerem\'s sentence?**',
  "timetable",
  [("calendar", "Tarihler; ders değil."),
   ("dictionary", "Sözcük anlamı."),
   ("notebook", "Not defteri.")],
  "Bağlamdan sözcük.", "lessons for every day.", "timetable.",
  g=TABLO(["", "Mon", "Tue", "Wed"], [["1st", "!kitap_acik", "!hesap_makinesi", "!mikroskop"], ["2nd", "!boya_paleti", "!dunya", "!gitar"]], punto=36), uyaran="tablo", tarif="İkonlu ders programı.", beceri="bağlamda sözcük",
  surum=2)
# 13
Q("V1", "K9 Tanım", "zor",
  'Zeynep writes definitions for a class vocabulary quiz, but one of them is wrong.\n\n**Which definition is <u>NOT</u> correct?**',
  "revise: to sleep after lunch",
  [("absent: not at school", "Doğru."),
   ("quiz: a short test", "Doğru."),
   ("pair work: working with one friend", "Doğru.")],
  "Sözcük-tanım uyumu.", "revise = tekrar etmek.", "revise tanımı yanlış.",
  kt="olumsuz", uyaran="metin", uzun=True, beceri="tanım",
  surum=2)
# 14
Q("V1", "K8 Sayı", "zor",
  "Ayşe and Ece collect stickers, and they are texting about them.\n\n**How many stickers does Ayşe have after Ece's present?**",
  "two hundred",
  [("one hundred and ninety", "125+75 = 200."),
   ("two hundred and fifty", "Hesap hatası."),
   ("one hundred and fifty", "Hesap hatası.")],
  'Mesajlardaki sayılar toplanır ve sözcükle söylenir.', 'Mesaj: Ayşe 125; Ece 75 veriyor; 125 + 75 = 200.', "200 = two hundred.",
  g=SOHBET("ayse", "ece", [("sag", "I've got seventy-five stickers for you! They're a present."), ("sol", "Thank you! I've got one hundred and twenty-five stickers in my album now."), ("sag", "Great! Count them all again tonight!")], renk="#FDE2E4"), tarif="Ayşe ile Ece'nin mesajları: 75 çıkartma hediye, albümde 125.", beceri="sayılar",
  surum=2,
  uyaran='belge')
# 15
Q("V1", "K2 En uygun", "orta",
  "Kerem is reading a text about the science fair, but he doesn't know one word. He writes it in his note under the text.\n\n**What does Kerem say to his teacher?**",
  "Excuse me, what does this word mean?",
  [("Excuse me, can I open the window?", "İlgisiz."),
   ("Excuse me, what time is it?", "İlgisiz."),
   ("Excuse me, where is the canteen?", "İlgisiz.")],
  "Sınıf dili kalıbı.", "Anlamını bilmiyor.", "What does this word mean?",
  g=BELGE("Reading Text · The Science Fair", "Our school has a science fair every year. This year, 6A students made a **volcano** with water, soap and colours.\nThe visitors loved it!\n\nKerem's note: volcano = ???", ["mikroskop"], kisi="kerem", renk="#FFF3C4"),
  tarif="Okuma metni; bilinmeyen sözcük (volcano) ve Kerem'in soru işaretli notu.", beceri="sınıf dili",
  surum=2,
  uyaran='belge')
# 16
Q("V1", "K6 Zıt anlam", "kolay",
  'Can is matching words with their opposites in a puzzle.\n\n**Which pair is opposite?**',
  "easy – difficult",
  [("quick – fast", "Eş anlam."),
   ("quiet – silent", "Eş anlam."),
   ("big – large", "Eş anlam.")],
  "Zıt anlamlı çift.", "easy/difficult.", "easy – difficult.",
  uyaran="metin", beceri="zıt anlam",
  surum=2)
# 17
Q("V1", "K8 Sıra sayısı", "zor",
  'The class calendar for October shows the date of the science fair.\n\n**Which day is the science fair?**',
  "the fifteenth of October",
  [("the fifth of October", "5th."),
   ("the fiftieth of October", "Yok."),
   ("the twenty-fifth of October", "25th.")],
  "Takvimdeki sıra sayısı yazıyla okunur.", "Mikroskop 15th.", "fifteenth.",
  g=TABLO(["October", "", ""], [["!kitap_acik:5th", "!mikroskop:15th", "!gitar:25th"]], punto=40), uyaran="tablo", tarif="Ekim takvimi ikonlu.", beceri="sıra sayıları",
  surum=2)
# 18
Q("V1", "K8 Boşluk doldurma", "orta",
  'Elif\'s mum calls the school in the morning, and Ms Kaya writes a note:\n\n"Elif is ______ today. She is ill, so she is at home."\n\n**Which word completes Ms Kaya\'s note?**',
  "absent",
  [("present", "Okulda olmak."),
   ("early", "Hasta-evde ile çelişir."),
   ("ready", "Uygun değil.")],
  "Bağlam: hasta, evde.", "ill, at home.", "absent.",
  g=SC(HASTA_ODASI("elif")), tarif="Elif yatakta hasta.", beceri="sınıf sözcükleri",
  surum=2)
# 19
Q("V1", "K2 En uygun", "orta",
  'Students write sentences with the word "revise" in their notebooks.\n\n**Which sentence uses "revise" correctly?**',
  "I revise my notes before the exam.",
  [("I revise my bike to school.", "Anlamsız."),
   ("I revise breakfast at seven.", "Anlamsız."),
   ("I revise the door.", "Anlamsız.")],
  "Sözcük bağlamda doğru kullanılır.", "revise = tekrar etmek.", "revise my notes.",
  uyaran="metin", beceri="sözcük kullanımı",
  surum=2)
# 20
Q("V1", "K8 Resim ↔ sözcük", "orta",
  'Before the experiment, Mr Demir shows four pictures of things in the lab.\n\n**Which picture shows "goggles"?**',
  "2",
  [("1", "Önlük."),
   ("3", "Damlalık."),
   ("4", "Büyüteç.")],
  "Laboratuvar nesneleri.", "1 önlük, 2 gözlük, 3 damlalık, 4 büyüteç.", "2.",
  g=izgara(["lab_onlugu", "koruyucu_gozluk", "damlalik", "buyutec"]), tarif="4 laboratuvar nesnesi.", beceri="lab sözcükleri",
  surum=2)

# ---------------- OYSS
OY("V1", "OYSS (görselli)", "kolay",
   "Kerem's pencil case and desk have four objects with numbers 1–4. **Write** the names.",
   [P("**Write** the names of objects 1–4.", "1 ruler, 2 calculator, 3 dictionary/book, 4 pencil case", 4, "Her doğru ad 1 puan.")],
   "Nesne adları.", g=izgara(["cetvel", "hesap_makinesi", "kitap_yigini", "kalemlik"]), tarif="4 sınıf nesnesi.", beceri="nesneler",
  surum=2)

OY("V1", "OYSS (bağlam)", "orta",
   'Ece is practising numbers for a quiz. **Write** the numbers in words.',
   [P("130", "one hundred and thirty", 1), P("275", "two hundred and seventy-five", 1), P("490", "four hundred and ninety", 1), P("21st", "twenty-first", 1), P("43rd", "forty-third", 1)],
   "Sayı yazımı.", uyaran="metin", beceri="sayılar",
  surum=2)

OY("V1", "OYSS (görselli)", "orta",
   '6A does three different activities in a week, and each picture shows one of them.',
   [P("**Write** the activities in pictures I–III.", "I do an experiment, II work in groups, III give a presentation", 3, "Her doğru ifade 1 puan."),
    P("**Write** which activity you like most and why.", "I like experiments because they are fun.", 2)],
   "Etkinlik sözcükleri.", g=SC(dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
       dict(bg="ap_lab", kisiler=[("ece", "yan_duz", 0.3, 0.6)], nesneler=[("erlenmayer", 0.65, 0.8, 0.15)]),
       dict(bg="ap_sinif", masa=[(0.1, 0.66, 0.8)], kisiler=[("ali", "yan_oturan", 0.15, 0.56), ("defne", "yan_oturan", 0.85, 0.56, True), ("emre", "on_duz", 0.5, 0.52, False, 0.66)]),
       dict(bg="ap_sinif", kisiler=[("zeynep", "on_gosteren", 0.5, 0.62)], nesneler=[("pano_bos", 0.8, 0.4, 0.25, "merkez")])]), [bant(3, 1, 0.14, ["I", "II", "III"])]),
   tarif="3 panel: deney, grup, sunum.", beceri="etkinlikler",
  surum=2)

OY("V1", "OYSS (bağlam)", "orta",
   "Ms Kaya's sentences on the board have gaps. Complete them with: **absent – revise – timetable – raise**",
   [P("\"Look at the ______. We have Science now.\"", "timetable", 1), P("\"______ your hand, please.\"", "Raise", 1),
    P("\"Can is ______. He is ill.\"", "absent", 1), P("\"I ______ my notes every evening.\"", "revise", 1)],
   "Bağlamda sözcük.", uyaran="metin", beceri="bağlamda sözcük",
  surum=2)

OY("V1", "OYSS (görselli)", "kolay",
   'The P.E. teacher puts the race results on the board.',
   [P("**Write** each student's place in words.", "Kerem – first, Ece – second, Ayşe – third, Yusuf – fourth", 4, "Her doğru 1 puan.")],
   "Sıra sayıları.", g=TABLO(["Student", "Place"], [["Kerem", "1st"], ["Ece", "2nd"], ["Ayşe", "3rd"], ["Yusuf", "4th"]], ikon_sutun=["kerem_on_duz", "ece_on_duz", "ayse_on_duz", "yusuf_on_duz"], renk="#FFF2C2"),
   uyaran="tablo", tarif="Yarış sonuç tablosu.", beceri="sıra sayıları",
  surum=2)
