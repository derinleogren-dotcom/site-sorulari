# 5. sınıf · Theme 1 School Life · Okuma (R1–R4) · 20 test + 5 OYSS
D = "ENG.5.1_Okuma/"

# ---- belge metinleri: havuz görselindeki gri yer tutucular yerine gerçek metin (yazi.py) ----
KART = [("Name", "Zeynep Kaya"), ("School", "Atatürk Secondary School"), ("Class", "5/C"), ("Club", "Science club"), ("Nationality", "Turkish")]
def kart_g():
    return belgeli(D + "ING5_T1R_G03.png", [("baslik", (0.25, 0.12, 0.62, 0.152), "STUDENT CARD", {}),
                                            ("metin", (0.43, 0.35, 0.46, 0.47), KART, {"punto": 42})])
def kurallar_g():
    kur_ = ["Don't use your phone.", "Don't eat in the lab.", "Don't play ball.", "Don't take photos."]
    return belgeli(D + "ING5_T1R_G02.png", [("baslik", (0.08, 0.03, 0.84, 0.13), "LAB RULES", {"punto": 90})] +
                   [("metin", (0.29, 0.19 + i * 0.188 + 0.03, 0.6, 0.13), [k], {"punto": 66}) for i, k in enumerate(kur_)])
def eposta_g(konu, govde):
    al = [("baslik", (0.0572, 0.1504 + i * 0.0644, 0.0816, 0.046), a, {"punto": 30}) for i, a in enumerate(["From", "To", "Subject"])]
    al += [("metin", (0.1524, 0.1504 + i * 0.0644, 0.5304, 0.046), [v], {"punto": 30, "temiz": False, "ic": 0.02}) for i, v in
           enumerate(["marco.rossi@mail.com", "emre.yilmaz@mail.com", konu])]
    return belgeli(D + "ING5_T1R_G04.png", al + [("metin", (0.058, 0.385, 0.625, 0.53), govde, {"punto": 40, "aralik": 1.5})])


T("K2 En uygun", "kolay", "R2",
  "Ali and Elif stop in front of a new poster on the school board. They read it quickly before the bell rings.\n\n**What is the poster on the board about?**",
  "a school music club",
  [("a sports day at school", "Afişte gitar ve şarkı var; spor bilgisi yok."),
   ("the library rules", "Kural afişi değil; davet afişi."),
   ("a national day celebration", "Tarih/bayram bilgisi yok.")],
  "Hızlı okumada başlık ve resim konuyu verir.", "Afiş: 'MUSIC CLUB · Do you like singing or playing the guitar? Join us!'",
  "Afiş müzik kulübü hakkındadır.",
  g=belgeli(D + "ING5_T1R_G01.png", [("baslik", (0.371, 0.378, 0.258, 0.076), "MUSIC CLUB", {"punto": 46}), ("metin", (0.352, 0.47, 0.296, 0.37), ["Do you like singing or playing the guitar? Join us!", ("When", "Every Monday, 3.30 p.m."), ("Where", "Music Room"), ("Teacher", "Ms. Arslan")], {"punto": 30, "aralik": 1.45})]), belge=dict(baslik="MUSIC CLUB", satirlar=[["", "Do you like singing or playing the guitar? Join us!"], ["When", "Every Monday, 3.30 p.m."], ["Where", "Music Room"], ["Teacher", "Ms. Arslan"]]),
  cizim="Okul panosunda gitarlı kulüp afişi; afişe bakan Ali ve Elif.", uyaran="afiş", beceri="göz gezdirerek konu bulma")

T("K1 Öncüllü", "orta", "R3",
  "Mr. Demir puts a rules poster on the door of the science lab.\n\nI. Students can eat sandwiches in the lab.\nII. Taking photos is not allowed in the lab.\nIII. Students can't play football in the lab.\n\n**According to the rules poster, which statements are correct?**",
  "II and III",
  [("I only", "'Don't eat in the lab' kuralını ters anlama."),
   ("I and II", "Yiyecek yasağını kaçırma."),
   ("III only", "Fotoğraf yasağını (kamera) atlama.")],
  "Her ifadeyi afişteki kuralla tek tek karşılaştır.", "Kurallar: telefon yok, yemek yok, top yok, fotoğraf yok.", "II ve III doğru.",
  g=kurallar_g(), belge=dict(baslik="LAB RULES", satirlar=[["1", "Don't use your phone."], ["2", "Don't eat in the lab."], ["3", "Don't play ball."], ["4", "Don't take photos."]]),
  cizim="Kural afişi: telefon, sandviç, top, kamera yasak işaretleri.", uyaran="afiş", beceri="kural metninden ayrıntı")

T("K9 D/Y dizisi", "orta", "R3",
  "Zeynep loses her student card in the garden, and a teacher finds it.\n\n1. Zeynep is in class 5/C.\n2. Zeynep is in the art club.\n3. Zeynep is from Türkiye.\n4. Zeynep's surname is Atatürk.\n\n**According to the student card, which option shows True (T) and False (F) in order?**",
  "T – F – T – F",
  [("T – T – T – F", "Kulübü (Science) yanlış okuma."),
   ("T – F – T – T", "Okul adını soyadı sanma."),
   ("F – F – T – F", "Sınıf bilgisini kaçırma.")],
  "Her cümleyi kartın ilgili satırıyla karşılaştır.", "Kart: Zeynep Kaya, Atatürk Secondary School, 5/C, Science club, Turkish.", "T – F – T – F.",
  g=kart_g(), belge=dict(baslik="STUDENT CARD", satirlar=[["Name", "Zeynep Kaya"], ["School", "Atatürk Secondary School"], ["Class", "5/C"], ["Club", "Science club"], ["Nationality", "Turkish"]]),
  cizim="Öğrenci kimlik kartı: Zeynep'in fotoğrafı, okul simgesi.", uyaran="belge", beceri="kimlik kartından bilgi")

T("K8 Boşluk doldurma", "kolay", "R3",
  "Emre gets an e-mail from Marco, his new pen friend. One word in the e-mail is missing.\n\n**Which word completes the gap in Marco's e-mail?**",
  "Italian",
  [("Italy", "Ülke adı; 'I'm ...' kalıbında milliyet gerekir."),
   ("German", "Ülke ile milliyet uyumsuz."),
   ("Turkish", "Marco İtalya'dan; Emre'nin milliyeti ile karıştırma.")],
  "'I'm from + ülke, so I'm + milliyet' uyumu.", "I'm from Italy, so I'm ______.", "Italy → Italian.",
  g=eposta_g("Hello from Italy!", ["Hi Emre!", "My name is Marco. I'm from Italy, so I'm ______. I'm eleven years old. I'm in the football club at my school.", "Write soon!", "Marco"]), cizim="E-posta penceresi; yanda dünya küresi ve Emre'nin portresi.", uyaran="e-posta", beceri="ülke-milliyet")

T("K7 Sıralama", "orta", "R2",
  "Cumhuriyet Secondary School prepares a programme for the 23 April celebration.\na) Students read poems.\nb) Students do folk dances.\nc) Everybody sings the National Anthem.\n\n**According to the programme, which is the correct order of these events?**",
  "c – a – b",
  [("a – b – c", "Programdaki saatleri dikkate almama."),
   ("c – b – a", "Şiir ile halk oyununu yer değiştirme."),
   ("a – c – b", "İstiklal Marşı'nın açılışta olduğunu kaçırma.")],
  "Programdaki saatlere bakarak olayları sırala.", "09.00 anthem, 09.30 poems, 10.00 folk dances.", "c – a – b.",
  g=belgeli(D + "ING5_T1R_G05.png", [("baslik", (0.196, 0.3496, 0.608, 0.094), "23 APRIL PROGRAMME", {"punto": 80}), ("metin", (0.18, 0.49, 0.64, 0.4), [("09.00", "The National Anthem"), ("09.15", "Opening speech by the principal"), ("09.30", "Poems by 5th grade students"), ("10.00", "Folk dances"), ("10.30", "Songs by children from other countries")], {"punto": 52, "aralik": 1.7})]),
  belge=dict(baslik="23 APRIL PROGRAMME", satirlar=[["09.00", "The National Anthem"], ["09.15", "Opening speech by the principal"], ["09.30", "Poems by 5th grade students"], ["10.00", "Folk dances"], ["10.30", "Songs by children from other countries"]]),
  cizim="Bayram programı afişi: bayrak dizisi, balon, davul-zurna ikonları.", uyaran="program", beceri="programdan sıra")

T("K6 Eşleştirme", "orta", "R2",
  "The school gives a brochure to new students. Its sections from left to right are I, II and III. Three texts for the brochure are missing.\na) You can borrow books and read quietly here.\nb) You can do experiments with microscopes here.\nc) You can run and play football here.\n\n**Which option matches the texts with brochure sections I, II and III in order?**",
  "b – a – c",
  [("a – b – c", "Laboratuvar ile kütüphaneyi karıştırma."),
   ("b – c – a", "Kütüphane ile spor sahasını karıştırma."),
   ("c – a – b", "Bölüm sırasını tersten okuma.")],
  "Her metnin anahtar sözcüğünü (books, microscopes, football) bölümdeki resimle eşle.",
  "I laboratuvar, II kütüphane, III spor sahası.", "b – a – c.",
  g=belgeli(D + "ING5_T1R_G06.png", [("baslik", (0.030 + i * 0.326, 0.521, 0.29, 0.059), t, {"punto": 44, "temiz": True}) for i, t in enumerate(["SCIENCE LAB", "LIBRARY", "SPORTS FIELD"])] + [("metin", (0.033 + i * 0.326, 0.625, 0.285, 0.28), m, {"punto": 34, "aralik": 1.55}) for i, m in enumerate([[("Where", "Second floor"), ("Open", "Monday to Friday"), ("Teacher", "Mr. Demir")], [("Where", "First floor"), ("Open", "8.30 – 16.00"), ("Librarian", "Ms. Öz")], [("Where", "Next to school"), ("Open", "After lessons"), ("Coach", "Mr. Kaya")]])]), cizim="Üç bölmeli broşür: laboratuvar, kütüphane, spor sahası fotoğrafları.", uyaran="broşür", beceri="metni bölümle eşleme")

T("K5 Çok sütunlu", "zor", "R3",
  "Ali sticks his timetable on his bedroom wall. The icons show the lessons: book = Turkish, calculator = Maths, globe = Social Studies, microscope = Science, guitar = Music, paints = Art, ball = PE.\n\n**According to Ali's timetable, which option is correct?**",
  ["Monday and Wednesday", "PE"],
  [(["Monday and Wednesday", "Maths"], "Cuma ilk dersi yanlış okuma."),
   (["Tuesday and Thursday", "PE"], "Müzik ile fen ikonlarını karıştırma."),
   (["Monday and Thursday", "Science"], "Satır ve sütunu karıştırma.")],
  "Önce gitar ikonlu günleri, sonra Cuma sütununun ilk satırını bul.", "Gitar: Pazartesi 4. ve Çarşamba 2. ders; Cuma 1. ders top (PE).",
  "Music days: Monday and Wednesday; first lesson on Friday: PE.",
  g=program([["kitap_acik", "mikroskop", "kure", "hesap_makinesi", "futbol_topu"], ["hesap_makinesi", "kitap_acik", "gitar", "mikroskop", "kure"],
             ["kure", "futbol_topu", "kitap_acik", "boya_paleti", "hesap_makinesi"], ["gitar", "hesap_makinesi", "boya_paleti", "kitap_acik", "mikroskop"]],
            ["Mon", "Tue", "Wed", "Thu", "Fri"], ["1st", "2nd", "3rd", "4th"]),
  sutun=["Music days", "First lesson on Friday"], cizim="Ders programı: 5 gün × 4 ders, ikonlu.", uyaran="tablo", beceri="programdan iki bilgi")

T("K3 Olumsuz kök", "orta", "R3", kt="olumsuz",
  kok="The club teacher keeps a list of four students' clubs. The rows from top to bottom are Emre, Elif, Ali and Zeynep. The columns are the chess club, the art club and the science club (✓ = member).\n\n**Which sentence about the club list is <u>NOT</u> true?**",
  dogru="Zeynep and Elif are in the same club.",
  celd=[("Emre is in the chess club and the science club.", "Tabloda doğru."), ("Elif is only in the art club.", "Tabloda doğru."),
        ("Ali and Emre are both in the chess club.", "Tabloda doğru.")],
  ilke="Her ifadeyi satır satır sına.", veri="Emre: satranç, bilim · Elif: resim · Ali: satranç, resim · Zeynep: bilim.",
  sonuc="Zeynep bilim, Elif resim kulübünde; aynı kulüpte değiller.",
  g=havuz(D + "ING5_T1R_G08.png"), cizim="4 öğrenci × 3 kulüp tik/çarpı çizelgesi.", uyaran="tablo", beceri="çizelgeden bilgi")

T("K13 Görüş değerlendirme", "zor", "R4", kt="görüş", grafik=True,
  kok="The school newspaper of Gazi Secondary School shows what students buy at the canteen at lunch: sandwiches, pizza, salad and fruit juice. Four students comment on the pie chart.\n"
  "<i>Ece:</i> Sandwiches are the most popular.\n<i>Kerem:</i> More students buy salad than fruit juice.\n<i>Yusuf:</i> Pizza and salad together are as popular as sandwiches and fruit juice together.\n<i>Ayşe:</i> Salad is the least popular.\n\n**According to the pie chart, whose comments are correct?**",
  dogru="Ece and Ayşe",
  celd=[("Ece, Kerem and Ayşe", "Salata (%15) ile meyve suyunu (%20) karşılaştırmama."),
        ("Ece, Yusuf and Ayşe", "30+15=45 ile 35+20=55'i eşit sanma."),
        ("Kerem and Yusuf", "En büyük ve en küçük dilimi karıştırma.")],
  ilke="Her yorumu yüzdelerle sına.", veri="Sandviç %35, pizza %30, salata %15, meyve suyu %20.", sonuc="Ece ve Ayşe doğru.",
  g=pasta([35, 30, 15, 20], ["sandvic", "pizza", "salata", "meyve_suyu"]), cizim="Daire grafiği: sandviç 35, pizza 30, salata 15, meyve suyu 20.", uyaran="grafik", beceri="grafiği yorumlama")

T("Görsel seçenek", "kolay", "R2",
  "Can finds a text from a club poster on the school website.\n\"Are you good at thinking games? Do you want to be a champion? Come to Room 12 on Wednesdays!\"\n\n**Which poster on the board does Can's text belong to?**",
  "II",
  [("I", "Müzik kulübü afişi."), ("III", "Resim kulübü afişi."), ("IV", "Bilim kulübü afişi.")],
  "'thinking games' satranca işaret eder.", "I müzik, II satranç, III resim, IV bilim.", "II.",
  g=belgeli(D + "ING5_T1R_G10.png", [("baslik", (0.0512 + i * 0.2467, 0.307, 0.148, 0.068), t, {"punto": 30}) for i, t in enumerate(["MUSIC CLUB", "CHESS CLUB", "ART CLUB", "SCIENCE CLUB"])] + [("metin", (0.048 + i * 0.2467, 0.43, 0.16, 0.25), [m], {"punto": 34, "hiza": "orta"}) for i, m in enumerate(["Sing and play with us!", "Think, play and win!", "Paint and draw with us!", "Do experiments with us!"])], [bant(4, 1, 0.14, ["I", "II", "III", "IV"])]), cizim="4 küçük kulüp afişi (müzik, satranç, resim, bilim).", uyaran="resim", beceri="metni afişle eşleme")

T("K10 Hata bulma", "orta", "R3", kt="olumsuz",
  kok="The principal sends a letter to parents, but a student adds a wrong sentence to it by mistake.\n\n**Which sentence does <u>NOT</u> fit the principal's letter?**",
  dogru="III",
  celd=[("I", "Mektubun konusu (bayram)."), ("II", "Tören yeri ve saati."), ("IV", "Velilere uygun istek.")],
  ilke="Mektubun konusu ve amacıyla ilgisiz cümleyi bul.", veri="Konu: Cumhuriyet Bayramı töreni; (III) 'My favourite food is pizza.'", sonuc="III konudan kopuk.",
  g=belgeli(D + "ING5_T1R_G14.png", [("baslik", (0.34, 0.07, 0.5, 0.059), "Atatürk Secondary School", {"punto": 46, "temiz": True}), ("metin", (0.17, 0.19, 0.68, 0.61), ["Dear Parents,", "(I) On 29 October, we celebrate Republic Day at our school.", "(II) The ceremony starts at 10 a.m. in the school garden.", "(III) My favourite food is pizza.", "(IV) Please send your children in their school uniforms."], {"punto": 46, "cizgi": (0.2070, 0.06423)}), ("baslik", (0.585, 0.86, 0.27, 0.049), "Principal Ayşe Demir", {"punto": 30, "temiz": True})]),
  belge=dict(baslik="Dear Parents,", satirlar=[["(I)", "On 29 October, we celebrate Republic Day at our school."], ["(II)", "The ceremony starts at 10 a.m. in the school garden."],
                                              ["(III)", "My favourite food is pizza."], ["(IV)", "Please send your children in their school uniforms."], ["", "Principal Ayşe Demir"]]),
  cizim="Okul simgeli mektup kâğıdı.", uyaran="mektup", beceri="metnin bütünlüğü")

T("K2 En uygun", "kolay", "R1",
  "Ali is reading the school newspaper in the library. The title of the first text is \"SCHOOL NEWS: Our New Chess Club!\"\n\n**What is the text in Ali's newspaper probably about?**",
  "a new club at school",
  [("a football match", "Başlıktaki 'Chess' sözcüğünü atlama."), ("a trip to another country", "Başlıkta ülke bilgisi yok."), ("the canteen menu", "Resim ve başlıkla ilgisiz.")],
  "Okuma öncesi başlık ve resimden konu tahmin edilir.", "Başlık: 'Our New Chess Club!'; resimde gazete okuyan Ali ve satranç tahtası.", "Metin yeni satranç kulübü hakkındadır.",
  g=sahne(dict(bg="ap_kutuphane", masa=[(0.3, 0.62, 0.45)], kisiler=[("ali", "yan_oturan", 0.22, 0.56)], nesneler=[("gazete", 0.4, 0.625, 0.1), ("satranc", 0.6, 0.625, 0.12)])), cizim="Kütüphanede okul gazetesi okuyan Ali; masada satranç tahtası.", uyaran="resim", beceri="okuma öncesi tahmin")

T("K1 Öncüllü (grafik)", "zor", "R3", grafik=True,
  kok="An international school in İstanbul shows its students' countries on a chart.\n\nI. The biggest group of students is from Türkiye.\nII. There are more students from England than from Germany.\nIII. Twelve students are from other countries.\n\n**Which statements about the chart are correct?**",
  dogru="I, II and III",
  celd=[("I only", "İngiltere-Almanya karşılaştırmasını yapmama."), ("I and II", "4+3+5=12 toplamını yapmama."), ("II and III", "En uzun sütunu gözden kaçırma.")],
  ilke="Her yargıyı sütun değerleriyle sına; III için toplama yap.", veri="Türkiye 10, Germany 4, Japan 3, England 5.", sonuc="Üçü de doğru.",
  g=cubuk([10, 4, 3, 5], ["kure", "kure", "kure", "kure"], ["Türkiye", "Germany", "Japan", "England"], 12, 6),
  cizim="Sütun grafiği: Türkiye 10, Almanya 4, Japonya 3, İngiltere 5.", uyaran="grafik", beceri="grafikten çıkarım")

T("K2 En uygun", "zor", "R4", uzun=True,
  kok="Elif writes a post on the school website.\n\"Hi! I'm Elif from 5/B. I'm in the drama club. We meet every Friday after school. Last week we started a play about 23 April. I love acting, and I make new friends in the club.\"\n\n**Which comment is the best reply to Elif's post?**",
  dogru="I love acting too! Can I join your drama club and watch your play about 23 April?",
  celd=[("I'm from 5/A and my favourite lesson is Maths, so I study every day.", "Elif'in yazısıyla ilgisiz; tepki değil."),
        ("You mustn't use your phone in the library, so please be quiet there.", "Kural bildirimi; yazıya yanıt değil."),
        ("The football club meets on Monday, and we play in the sports field.", "Başka kulüp bilgisi; yazıyla bağ kurmaz.")],
  ilke="Okuduğuna kendi düşünce ve isteğiyle tepki veren cümle seçilir.", veri="Elif: drama club, Friday, play about 23 April.", sonuc="Yazıyla doğrudan bağ kuran ilk seçenek.",
  uyaran="metin", beceri="okuduğuna tepki")

T("K6 Eşleştirme", "orta", "R3",
  "Three cards (I–III, from left to right) are on the school notice board. A teacher wants to pin a note on each card.\n1. Please bring your library books back by Friday.\n2. We are visiting Anıtkabir on 10 November. The bus leaves at 8 a.m.\n3. Football match: 5/A and 5/B, Thursday after lunch.\n\n**Which option matches the teacher's notes with the cards on the notice board?**",
  "1 – II, 2 – III, 3 – I",
  [("1 – I, 2 – III, 3 – II", "Futbol ile kütüphane kartını karıştırma."),
   ("1 – II, 2 – I, 3 – III", "Gezi otobüsü ile maç kartını karıştırma."),
   ("1 – III, 2 – II, 3 – I", "Kitap ile otobüs ikonunu karıştırma.")],
  "Her notun anahtar sözcüğünü (books, bus, football) kart ikonuyla eşle.", "I futbol, II kütüphane, III otobüs.", "1–II, 2–III, 3–I.",
  g=belgeli(D + "ING5_T1R_G09.png", [("metin", (x, 0.5, 0.25, 0.3), [t], {"punto": 56, "hiza": "orta", "aci": a}) for x, t, a in [(0.09, "SPORTS", -3), (0.372, "LIBRARY", 2), (0.667, "SCHOOL TRIP", -2)]]), cizim="Mantar panoda 3 not kartı: futbol topu, kitap, otobüs ikonları.", uyaran="duyuru panosu", beceri="notu kartla eşleme")

T("Tip3k Karar", "orta", "R3",
  "Kerem is choosing a club. The club days are under the pictures.\n<i>Kerem:</i> I'm only free on Tuesdays. I don't like painting, but I love nature and experiments.\n\n**According to the club days, which club does Kerem choose?**",
  "the science club",
  [("the art club", "Salı günü ama resim sevmiyor."), ("the music club", "Pazartesi; gün şartına uymaz."), ("the chess club", "Perşembe; gün şartına uymaz.")],
  "Gün ve ilgi şartını birlikte uygula.", "Music Monday, Science Tuesday, Chess Thursday, Art Tuesday.", "Salı + deney = bilim kulübü.",
  g=ikon_satiri(["gitar", "mikroskop", "satranc", "boya_paleti"], ["Monday", "Tuesday", "Thursday", "Tuesday"]),
  cizim="4 kulüp ikonu ve altında günleri.", uyaran="resim", beceri="bilgiye göre karar")

T("K8 Boşluk doldurma", "orta", "R3",
  "Ece and Yusuf are texting about a new student in their class.\n\n**Which question completes Ece's second message on the screen?**",
  "Can she speak English?",
  [("Where is she from?", "Bu bilgi önceki mesajda verilmiş; 'Yes' cevabına uymaz."),
   ("What's her name?", "Ad zaten verilmiş; 'Yes' ile cevaplanmaz."),
   ("How old is she?", "'Yes, she speaks…' cevabıyla uyumsuz.")],
  "Boşluktaki soru sonraki 'Yes, …' cevabına uymalı.", "Yusuf: 'Yes, she speaks Japanese and a little English.'", "Evet/hayır sorusu 'Can she speak English?'.",
  g=sohbet("ece", "yusuf", [("sol", "Where is the new student from?"), ("sag", "She's from Japan. Her name is Yuki."), ("sol", "______"), ("sag", "Yes, she speaks Japanese and a little English.")]),
  cizim="Ece ile Yusuf'un mesajlaşma ekranı; Ece'nin ikinci mesajı boş.", uyaran="sohbet ekranı", beceri="mesajdaki boşluk")

T("K3 Olumsuz kök", "kolay", "R2", kt="olumsuz",
  kok="A new student's father visits the school web page quickly before the first day.\n\n**Which information can he <u>NOT</u> find on this web page?**",
  dogru="the canteen menu",
  celd=[("the school clubs", "Sayfada 'Our clubs' bölümü var."), ("the school rules", "Sayfada 'Our rules' bölümü var."), ("the national days at school", "Sayfada 'Our national days' bölümü var.")],
  ilke="Göz gezdirerek başlıkları tara.", veri="Başlıklar: Our clubs, Our rules, Our national days.", sonuc="Kantin menüsü yok.",
  belge=dict(baslik="Welcome to Gazi Secondary School!", satirlar=[["Our clubs", "chess, music, drama, science"], ["Our rules", "Be on time. Respect your friends. Keep the school clean."],
                                                                  ["Our national days", "29 October, 23 April, 19 May"]]),
  uyaran="web sayfası", beceri="göz gezdirme")

T("K1 Öncüllü", "orta", "R4",
  "Defne writes in her diary in the evening.\n\"Today was my first day at my new school. I was nervous in the morning. Then I met Can in the canteen. He is in the chess club, like me! Now I'm happy. I love my new school.\"\n\nI. Defne felt nervous at first.\nII. Defne made a new friend.\nIII. Defne doesn't like her new school.\n\n**Which statements about Defne's diary are correct?**",
  "I and II",
  [("I only", "Can ile tanışmayı kaçırma."), ("II and III", "Son cümleyi ters anlama."), ("I, II and III", "'I love my new school' cümlesini atlama.")],
  "Duyguları ve olayları metinle karşılaştır.", "nervous in the morning; met Can; I love my new school.", "I ve II doğru.",
  uyaran="günlük", beceri="metindeki duyguları yorumlama")

T("K7 Sıralama", "kolay", "R3",
  "Yuki writes her first e-mail to Elif, but her sentences are mixed up.\nI. My school is big. I'm in the art club.\nII. Hi Elif, I'm Yuki. I'm from Japan.\nIII. Please write soon and tell me about your school!\nIV. I'm eleven years old, and I'm in class 5/A.\n\n**Which is the correct order of Yuki's sentences?**",
  "II – IV – I – III",
  [("II – I – IV – III", "Kişisel bilgiyi okul bilgisinden sonra koyma."), ("IV – II – I – III", "Selamı ortaya koyma."), ("II – IV – III – I", "Kapanışı ortaya koyma.")],
  "E-posta: selam ve tanıtım → kişisel bilgi → okul → kapanış.", "II selam, IV yaş ve sınıf, I okul, III kapanış.", "II – IV – I – III.",
  uyaran="e-posta", beceri="metin düzeni")

# ---------------- OYSS
O("kolay", "R3", "A teacher finds a student card in the school canteen and wants to give it back to its owner.",
  [("Write the student's class.", "5/D", 2, None), ("Write the name of his club.", "the drama club", 2, None),
   ("Write his school and his nationality.", "Gazi Secondary School; Turkish", 4, "Yalnız biri doğru ise 2 puan.")],
  "Kart satırlarından bilgi bulunur.",
  g=V.form("STUDENT CARD", [("Name", "Kerem Aslan"), ("School", "Gazi Secondary School"), ("Class", "5/D"), ("Club", "Drama club"), ("Nationality", "Turkish")], foto="kerem", renk=V.MAVI),
  cizim="Kerem Aslan'ın öğrenci kartı: okul, sınıf, kulüp, milliyet, fotoğraf.", uyaran="belge", beceri="belgeden bilgi")
O("orta", "R3", "Emre gets an e-mail from Marco, his new pen friend in Rome.",
  [("Write where Marco is from.", "He is from Italy. / Italy", 2, None), ("Write Marco's age and his club.", "He is eleven. He is in the football club.", 4, "Yalnız biri doğru ise 2 puan."),
   ("Answer Marco's question. Write two sentences about your school club.", "I'm in the chess club. We meet on Wednesdays. (İçerik 2 + dil 2 puan.)", 4, "Tek cümle ya da dil hatalı ise 2 puan.")],
  "E-postadan bilgi bulma ve soruya yanıt.",
  g=V.eposta("Marco Rossi", "Emre Yılmaz", "My school club", ["Hi Emre!", "My name is Marco. I'm from Italy.", "I'm eleven years old. My school is in Rome.", "I'm in the football club. We play every Tuesday.", "What about you? Which club are you in?", "Marco"], ikonlar=["futbol_topu"]),
  cizim="E-posta penceresi: Marco'nun yaşı, okulu, kulübü ve sorusu.", uyaran="e-posta", beceri="e-postaya yanıt")
O("orta", "R2", "The students of Yunus Emre Secondary School answer a question in the school newspaper: \"What do you buy at the canteen at lunch?\"",
  [("Write the most popular food or drink.", "pizza (15 students)", 2, None), ("Write the least popular food or drink.", "fruit juice (5 students)", 2, None),
   ("What do you buy at your school canteen? Write one sentence.", "I buy a sandwich and fruit juice. (Uygun cümle 2 puan.)", 2, None)],
  "Grafikten en çok/en az ve kişisel yanıt.",
  g=V.grafik(["Sandwiches", "Pizza", "Salad", "Fruit juice"], [12, 15, 7, 5], 16, 2, baslik="What do you buy at lunch?", ikonlar=["sandvic", "pizza", "salata", "meyve_suyu"]),
  cizim="Kantin öğle tercihleri sütun grafiği: sandviç 12, pizza 15, salata 7, meyve suyu 5.", uyaran="grafik", beceri="grafikten bilgi")
O("zor", "R4", "Defne writes about her first week in her diary.\n\"It's my first week at my new school. In the mornings, I'm a bit nervous. At break time, I play chess with Can in the canteen. He is in the chess club, like me! Now I'm happy at school.\"",
  [("Write how Defne feels in the mornings.", "She is (a bit) nervous.", 2, None), ("Write why Defne is happy now.", "Because she has a new friend, Can. They are both in the chess club / They play chess at break time.", 3, "x"),
   ("Write 2–3 sentences about your new school. How do you feel there? Why?", "I'm happy at my new school. My teacher is kind. I have new friends. (İçerik 3 + dil 2 puan.)", 5, "İçerik var, dil hatalı ise 3 puan.")],
  "Metindeki duyguları bulup kendi deneyimini yazma.", uyaran="günlük", beceri="okuduğunu kendine uyarlama")
O("zor", "R3", "The science teacher puts four new signs on the lab door before the first experiment.",
  [("Write two rules for the lab. Use \"Don't …\".", "Don't use your phone. Don't eat (food) in the lab.", 4, "Bir kural doğru ise 2 puan."),
   ("Write one rule for the lab. Use \"Wear …\".", "Wear your goggles. / Wear a lab coat.", 3, "Kural uygun ama cümle hatalı ise 1 puan.")],
  "Resimli işaretlerden kural cümlesi yazma.",
  g=V.isaretler([("akilli_telefon", False, "phone"), ("sandvic", False, "food"), ("koruyucu_gozluk", True, "goggles"), ("lab_onlugu", True, "lab coat")]),
  cizim="Laboratuvar kapısında 4 işaret: telefon ve yiyecek yasak; gözlük ve önlük gerekli.", uyaran="afiş", beceri="kural cümlesi")
T_LIST[9], T_LIST[10] = T_LIST[10], T_LIST[9]

# Kısmi puan ölçütleri (her alt maddenin kendi cevabına göre)
_KISMI = {(1, 3): 'Yalnız okul adını (Atatürk Secondary School) ya da yalnız milliyeti (Turkish) yazar: 2 puan.', (2, 2): 'Yalnız yaşı (eleven) ya da yalnız kulübü (the football club) yazar: 2 puan.', (2, 3): 'Kulübünü tek cümleyle yazar ya da iki cümlede dil hatası var: 2 puan.', (4, 2): 'Yeni arkadaşını (Can) yazar ama kulüp/satranç bilgisini vermez: 2 puan.', (4, 3): 'Duygusunu ve nedenini yazar ama cümlelerde dil hatası var: 3 puan; yalnız duygusunu yazar: 2 puan.', (5, 1): "İşaretlerdeki yasaklardan yalnız biri doğru (ör. 'Don't use your phone.'): 2 puan.", (5, 2): "Gözlük ya da önlük kuralını yazar ama cümle hatalı (ör. 'goggles wear'): 1 puan."}
for (_i, _j), _k in _KISMI.items():
    _p = O_LIST[_i - 1]["parts"][_j - 1]
    O_LIST[_i - 1]["parts"][_j - 1] = (_p[0], _p[1], _p[2], _k)
