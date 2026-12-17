# E8.2.SP2 · 20 soru (günlük etkinlikleri basitçe betimleme).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
B2b = [(0.03, 0.04, 0.38, 0.2, 0.3, 0.33), (0.59, 0.04, 0.38, 0.2, 0.7, 0.33)]


def serit(n, saatler, ikonlar, bos=None, W=1800, H=650, ogeler=None):
    yol = os.path.join(GD, f"{n:02d}"); s = K.Sahne(W, H); s.ekle(K.rutin_seridi(W, H, saatler, ikonlar, bos)); s.kaydet(yol)
    if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
    if ogeler: etiketle(yol + ".png", yol + ".png", ogeler)
    return f"{n:02d}.png"

# 1
Q("Rutin şeridi", "kolay", "resim",
  "The pictures show Kerem's morning routine.\n**Which sentence describes his routine correctly?**",
  "He gets up at seven, brushes his teeth and then has breakfast.",
  [("He has breakfast at seven, and then he gets up.", "Sıra ters."), ("He gets up at eight and goes to school by bike.", "Saat 7; otobüs."),
   ("He brushes his teeth after he goes to school.", "Sıra yanlış.")],
  "Saat ve ikon sırası birlikte okunur.", "7:00 kalkma, 7:15 diş, 7:30 kahvaltı, 8:00 otobüs.", "Kalkma → diş → kahvaltı.",
  g=lambda n: serit(n, [(7, 0), (7, 15), (7, 30), (8, 0)], ["yatak_yan", "dis_fircasi", "ekmek", "okul_servisi"]),
  cizim="Kerem'in sabah rutin şeridi.", beceri="rutini sırayla betimleme")

# 2
Q("K2 En uygun yanıt", "kolay", "resim",
  "**Ayşe (on the phone):** What do you usually do in the evenings, Emre?\nLook at the picture.\n**What is Emre's best answer?**",
  "I usually study in my room. Look at all these books!",
  [("Yes, I do. Every evening.", "'What…?' sorusuna Yes/No verilmez."), ("I'm in the park with my friends now.", "Odasında."), ("I went to the cinema last night.", "Geçmiş tek olay; rutin sorulmuş.")],
  "Rutin sorusu + görseldeki ipucu.", "Odasında kitap yığını.", "Odasında ders çalışıyor.",
  g=lambda n: sahne(n, dict(bg="ap_yatak_oda", kisiler=[("emre", "yan_telefon", 0.4, 0.9)], nesneler=[("kitap_yigini", 0.72, 0.8, 0.2), ("masa_lambasi", 0.85, 0.7, 0.2)])),
  cizim="Emre odasında telefonda, masada kitaplar.", beceri="günlük etkinlik")

# 3
Q("Boş ikon", "orta", "resim",
  "Look at Zeynep's afternoon. One picture is missing.\n**Zeynep:** \"I come home at four. At five I ______. Then I walk my dog at six and have dinner at seven.\"\n**Which is the best completion?**",
  "do my homework",
  [("walk my dog", "Köpek gezdirme saat 6'da."), ("have dinner", "Akşam yemeği saat 7'de."), ("come home", "Eve dönüş 4'te.")],
  "Boş kutu metindeki eksik etkinlikle tamamlanır; diğerleri başka saatte.", "4 ev, 5 boş, 6 köpek, 7 yemek.", "Ödev.",
  g=lambda n: serit(n, [(4, 0), (5, 0), (6, 0), (7, 0)], ["mustakil_ev", None, "kopek", "yemek_sofrasi"], bos=[1]),
  cizim="Zeynep'in öğleden sonra şeridi; 5'te boş kutu.", beceri="rutin tamamlama")

# 4
Q("Öncüllü", "orta", "metin",
  "Ali: \"On school days I wake up at 6:30. I have a quick breakfast and catch the bus at 7:15. School finishes at 3:30. In the evening I help my dad in his shop.\"\nI. Ali gets up before seven on school days.\nII. Ali has a long breakfast.\nIII. Ali works with his father in the evening.\n**Which of the statements above are true?**",
  "I and III",
  [("Only I", "III de doğru."), ("I and II", "'quick breakfast'."), ("II and III", "II yanlış.")],
  "Her öncül metinle karşılaştırılır.", "6:30 kalkış, hızlı kahvaltı, akşam dükkânda yardım.", "I ve III.", g=None, beceri="rutin metni")

# 5
Q("Grafikli", "orta", "grafik",
  "The graph shows how many hours Defne spends on four activities on a school day.\n**Which of the following is correct?**",
  "She spends more time at school than sleeping.",
  [("She sleeps for ten hours.", "Uyku 8 saat."), ("She spends the same time on homework and TV.", "Ödev 2, TV 1."), ("TV takes the most time.", "TV en az.")],
  "Çubuk değerleri karşılaştırılır.", "okul 9, uyku 8, ödev 2, TV 1.", "Okul > uyku.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [9, 8, 2, 1], ["okul", "yatak_yan", "kitap_yigini", "televizyon"], 10, 10, adlar=["school", "sleeping", "homework", "TV"]),
  cizim="Günlük saat grafiği.", beceri="günlük süreleri betimleme")

# 6
Q("Panel · karşılaştırma", "zor", "resim",
  "Picture I shows Yusuf on a school day. Picture II shows him on Saturday at the same time.\n**Which sentence describes the pictures correctly?**",
  "He goes to school at eight on weekdays, but he is still sleeping at eight on Saturdays.",
  [("He sleeps until eight every day.", "Hafta içi okula gidiyor."), ("He goes to school on Saturdays too.", "Cumartesi uyuyor."),
   ("On Saturdays he gets up earlier than on weekdays.", "Ters.")],
  "Aynı saatte iki farklı gün.", "I: 8:00 okul yolu; II: 8:00 uyuyor.", "Hafta içi okul, cumartesi uyku.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=2, satir=1, bant=0.12, paneller=[
      dict(bg="ap_okul_bahce", kisiler=[("yusuf", "yan_yuruyen", 0.45, 0.9)], nesneler=[("saat_8", 0.85, 0.3, 0.2, "merkez"), ("okul_cantasi", 0.2, 0.9, 0.15)]),
      dict(bg="ap_yatak_oda", kisiler=[("yusuf", "yan_uyuyan", 0.55, 0.85)], nesneler=[("saat_8", 0.85, 0.3, 0.2, "merkez")])]), 1600, 800,
                    ogeler=[bant(2, 1, 0.12, ["I", "II"])]),
  cizim="I okul yolunda, II yatakta Yusuf; ikisinde 8:00.", beceri="iki günü betimleme", uzun=True)

# 7
Q("Sıralama", "orta", "resim",
  "Ece is describing her evening. Put the sentences in order.\na) After that, I have a shower.\nb) First, I have dinner with my family.\nc) Finally, I read a book and go to sleep.\nd) Then, I watch TV for half an hour.\n**Which is the correct order?**",
  "b – d – a – c",
  [("b – a – d – c", "Görselde TV duştan önce."), ("d – b – a – c", "'First' ilk sırada olmalı."), ("b – d – c – a", "'Finally' en sonda.")],
  "Sıralama sözcükleri ve görsel sıra birlikte.", "Şerit: yemek → TV → duş → kitap.", "b – d – a – c.",
  g=lambda n: serit(n, [(7, 0), (8, 0), (8, 30), (9, 30)], ["corba_kase", "televizyon", "havlu", "kitap_acik"]),
  cizim="Ece'nin akşam şeridi.", beceri="sıralama sözcükleri")

# 8
Q("Mesaj · çıkarım", "orta", "resim",
  "Can writes the first message, and Ali answers it.\n**Which of the following is correct?**",
  "Ali can't meet Can on Tuesday afternoon.",
  [("Ali has piano lessons every day.", "Yalnız salı ve perşembe."), ("Can goes to the swimming pool on Tuesdays.", "Can soru soruyor; havuz bilgisi yok."),
   ("Ali is free on Thursday afternoons.", "Perşembe de piyano var.")],
  "Rutin bilgisinden çıkarım.", "Ali: salı ve perşembe öğleden sonra piyano.", "Salı buluşamaz.",
  g=lambda n: sohbet_genis(n, "can", "ali", [("sol", "Are you free on Tuesday afternoon? Let's play basketball."), ("sag", "Sorry, I have piano lessons on Tuesday and Thursday afternoons."),
                                            ("sag", "What about Wednesday?")]),
  cizim="Can–Ali mesajları.", beceri="rutinden çıkarım")

# 9
Q("Görsel seçenek", "orta", "resim",
  "**Teacher:** What do you usually do after dinner, Elif?\n**Elif:** I usually help my mum. I wash the dishes and then I relax.\n**Which picture shows what Elif does first after dinner?**",
  "A",
  [("B", "Dinlenme sonra."), ("C", "Ödevden söz edilmiyor."), ("D", "Kahvaltı sabah.")],
  "'first' sorusu: ilk eylem bulaşık.", "Bulaşık → dinlenme.", "A.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_mutfak", kisiler=[("elif", "yan_duz", 0.4, 0.9)], nesneler=[("musluk_lavabo_acik", 0.75, 0.75, 0.3)]),
      dict(bg="ap_salon", kisiler=[("elif", "yan_oturan", 0.4, 0.9)], nesneler=[("televizyon", 0.78, 0.7, 0.25)]),
      dict(bg="ap_yatak_oda", kisiler=[("elif", "yan_oturan", 0.4, 0.9)], nesneler=[("kitap_yigini", 0.75, 0.75, 0.2)]),
      dict(bg="ap_mutfak", kisiler=[("elif", "yan_oturan", 0.4, 0.9)], nesneler=[("ekmek", 0.72, 0.7, 0.12), ("sut_bardak", 0.82, 0.7, 0.1)])]), 1800, 700,
                    ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])]),
  cizim="4 panel: bulaşık, TV, ödev, kahvaltı.", beceri="ilk eylemi bulma")

# 10
Q("Yanlış bilgi", "kolay", "resim",
  "Look at Kerem's school-day timetable.\n**Which sentence is NOT correct?**",
  "He has lunch at one o'clock.",
  [("He gets up at half past six.", "6:30; doğru."), ("He plays football at four.", "4:00; doğru."), ("He goes to bed at ten.", "10:00; doğru.")],
  "Saat-ikon eşleşmesi.", "6:30 kalkış, 12:00 öğle yemeği, 4:00 futbol, 10:00 uyku.", "Öğle yemeği 12'de.", kt="olumsuz",
  g=lambda n: serit(n, [(6, 30), (12, 0), (4, 0), (10, 0)], ["yatak_yan", "sandvic", "futbol_topu", "yatak_yan"]),
  cizim="Kerem'in günü şeridi.", beceri="saat ve etkinlik")

# 11
Q("Konuşma balonu", "kolay", "resim",
  "Zeynep spends her Sunday mornings with her grandpa in the village. Look at the picture.\n**Which sentence completes her speech bubble?**",
  "I water the plants in the garden with my grandpa.",
  [("I go to school by bus.", "Pazar; okul yok."), ("I sleep until noon.", "Bahçede, uyanık."), ("I watch cartoons in the living room.", "Bahçede.")],
  "Görsel etkinliği betimler.", "Zeynep ve dedesi bahçede, sulama kabı.", "Bitki suluyor.",
  g=lambda n: sahne(n, dict(bg="ap_koy", kisiler=[("zeynep", "yan_egilmis", 0.35, 0.9), ("dede", "yan_duz", 0.75, 0.9, True)], nesneler=[("sulama_kabi", 0.5, 0.88, 0.12), ("cicek_saksi_sari", 0.6, 0.92, 0.15)], balon=[B2b[0]]),
                    ogeler=[balon(*B2b[0][:4], "?")]),
  cizim="Bahçede çiçek sulayan Zeynep ve dedesi.", beceri="etkinlik betimleme")

# 12
Q("Bağlam · soru", "kolay", "resim",
  "Look at the picture.\n**Which question does the teacher ask Defne?**",
  "What time do you usually get up?",
  [("Where do you live?", "Yanıt saat."), ("How do you go to school?", "Yanıt ulaşım değil."), ("Do you like mornings?", "Yanıt evet/hayır değil.")],
  "Yanıt bir saat bildiriyor.", "Defne: 'At half past six, on weekdays.'", "Saat sorusu.",
  g=lambda n: sahne(n, dict(bg="ap_okul_bahce", kisiler=[("ogrt_k", "yan_gosteren", 0.3, 0.9), ("defne", "yan_duz", 0.7, 0.9, True)], nesneler=[("saat_6_30", 0.5, 0.55, 0.12, "merkez")], balon=B2b),
                    ogeler=[balon(*B2b[0][:4], "?"), balon(*B2b[1][:4], "At half past six, on weekdays.")]),
  cizim="Öğretmen ve Defne; saat 6:30.", beceri="rutin sorusu")

# 13
Q("Uzun şıklı", "zor", "metin",
  "**Which sentence gives a full description of a daily activity with time, place AND company?**",
  "I have lunch at half past twelve in the school canteen with my classmates.",
  [("I have lunch at half past twelve every day.", "Yalnız zaman."), ("I have lunch in the school canteen because it's cheap.", "Yer + neden; kişi yok."),
   ("I have lunch with my classmates, and we chat a lot.", "Kişi var; zaman ve yer yok.")],
  "Üç öğe aranır: zaman, yer, kişi.", "Dört cümle karşılaştırılır.", "Hepsini içeren cümle.", g=None, beceri="ayrıntılı betimleme", uzun=True)

# 14
Q("Boşluk", "kolay", "metin",
  "\"Every morning, my brother ______ up at seven and ______ his face.\"\n**Which pair completes the sentence?**",
  "gets – washes",
  [("get – wash", "3. tekil kişi -s alır."), ("is getting – washing", "Rutin; geniş zaman."), ("got – washed", "Her sabah; geçmiş değil.")],
  "Rutin → geniş zaman, he/she/it + -s.", "'Every morning' + 'my brother'.", "gets – washes.", g=None, beceri="geniş zaman")

# 15
Q("Olumsuz kök", "orta", "metin",
  "Selin: \"I'm a night owl. I usually stay up late and read comics. In the morning, my mum has to wake me up three times!\"\n**Which of the following is NOT true about Selin?**",
  "She goes to bed very early.",
  [("She reads comics at night.", "Doğru."), ("She finds it hard to get up.", "Annesi üç kez uyandırıyor."), ("She stays up late.", "Doğru.")],
  "'night owl' geç yatan kişi.", "Geç yatıyor, zor kalkıyor.", "Erken yatmıyor.", kt="olumsuz", g=None, beceri="deyim + rutin")

# 16
Q("Eşleşme hatası", "orta", "metin",
  "**Which question–answer pair is NOT correct?**",
  "How do you go to school? – At quarter to eight.",
  [("What time does your school start? – At half past eight.", "Uygun."), ("What do you do after school? – I usually play chess.", "Uygun."),
   ("Who cooks dinner at your house? – My dad usually does.", "Uygun.")],
  "'How' ulaşım/biçim sorar; saat değil.", "Dört çift.", "Uyumsuz çift.", kt="olumsuz", g=None, beceri="soru-yanıt uyumu", uzun=True)

# 17
Q("Paragraf", "orta", "metin",
  "\"My dad is a baker. He gets up at four in the morning and goes to the bakery. He makes bread until nine. Then he sells it to the people in our neighbourhood. He comes home at three and has a short nap.\"\n**What does the writer's dad do at nine?**",
  "He starts selling bread.",
  [("He gets up.", "4'te kalkıyor."), ("He has a nap.", "Saat 3'ten sonra."), ("He goes to the bakery.", "Sabah 4'te.")],
  "'until nine… Then…' sıradaki eylemi verir.", "9'a kadar ekmek, sonra satış.", "Satışa başlar.", g=None, beceri="rutin metni")

# 18
Q("Diyalog tamamlama", "zor", "metin",
  "**Kerem:** Do you have a busy day on Mondays, Ece?\n**Ece:** (1) ______\n**Kerem:** What do you do after school?\n**Ece:** (2) ______\n**Which of the following completes the dialogue?**",
  "(1) Yes, very busy. I have seven lessons. (2) I go to the swimming course and then do my homework.",
  [("(1) No, I'm free all day. (2) I go to the swimming course and then do my homework.", "(1) 'free all day' ile (2) çelişir."),
   ("(1) Yes, very busy. I have seven lessons. (2) At four o'clock.", "(2) 'What' sorusuna saat yanıtı."),
   ("(1) Yes, very busy. I have seven lessons. (2) I went swimming last Monday.", "(2) Geçmiş tek olay.")],
  "Her boşluk önceki ve sonraki repliğe uymalı.", "Yoğun gün + okul sonrası etkinlikler.", "(1) yoğun (2) etkinlikler.", g=None, beceri="rutin konuşması", uzun=True)

# 19
Q("Sıklık + rutin", "kolay", "metin",
  "\"Emre ______ goes to bed after midnight. He goes to bed at ten every night.\"\n**Which word completes the sentence?**",
  "never",
  [("always", "Her gece 10'da yatıyor."), ("usually", "Çelişir."), ("often", "Çelişir.")],
  "İkinci cümle her gece saat 10 diyor.", "Gece yarısından sonra hiç yatmıyor.", "never.", g=None, beceri="sıklık + rutin")

# 20
Q("Betimleme seçimi", "zor", "metin",
  "Your pen friend asks: \"What is a typical school day like for you?\"\n**Which answer is the best description?**",
  "I get up at seven and go to school by bus. After school, I do my homework and play with my sister.",
  [("I love my school. My favourite lesson is English.", "Beğeni; rutin değil."), ("Yesterday I went to school and had an exam.", "Tek olay; tipik gün değil."),
   ("My school is big and it has a large garden.", "Okulu betimliyor; günü değil.")],
  "'typical day' → geniş zamanla rutin anlatımı.", "Dört yanıt.", "Rutin anlatan yanıt.", g=None, beceri="günü betimleme", uzun=True)
