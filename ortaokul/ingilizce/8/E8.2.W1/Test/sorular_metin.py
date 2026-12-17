# E8.2.W1 · 20 soru (gençlerin düzenli etkinlikleri hakkında kısa paragraf yazma).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())


def serit(n, saatler, ikonlar, bos=None, W=1800, H=650):
    yol = os.path.join(GD, f"{n:02d}"); s = K.Sahne(W, H); s.ekle(K.rutin_seridi(W, H, saatler, ikonlar, bos)); s.kaydet(yol)
    if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
    return f"{n:02d}.png"


def ilan(n, sp, kx, metin, renk="#FFF7D6"):
    yol = os.path.join(GD, f"{n:02d}"); K.ciz(sp, yol, 1600, 1000)
    if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
    im = _I.open(yol + ".png").convert("RGB"); W, H = im.size; d = _D.Draw(im)
    x, y, w, h = kx; d.rounded_rectangle([x * W, y * H, (x + w) * W, (y + h) * H], radius=18, fill=renk, outline="#333333", width=5)
    im.save(yol + ".png"); etiketle(yol + ".png", yol + ".png", [kutu(x, y, w, h, metin, maks=40)])
    return f"{n:02d}.png"

B2b = [(0.03, 0.04, 0.38, 0.2, 0.3, 0.33), (0.59, 0.04, 0.38, 0.2, 0.7, 0.33)]

# 1
Q("Şerit → cümle", "kolay", "resim",
  "Gül wants to write about her mornings. Look at the timeline.\n**Which sentence should she write?**",
  "I get up at seven, have breakfast and leave home at eight.",
  [("I get up at eight and have breakfast at seven.", "Saatler ters."), ("I leave home at seven and get up at eight.", "Sıra ters."), ("I have lunch at seven and go to bed at eight.", "Etkinlikler yanlış.")],
  "Şeritteki saat ve ikonlar cümleye aktarılır.", "7:00 kalkış, 7:30 kahvaltı, 8:00 çıkış.", "Doğru cümle.",
  g=lambda n: serit(n, [(7, 0), (7, 30), (8, 0)], ["yatak_yan", "yumurta", "kapi_on"], W=1500),
  cizim="Gül'ün sabah şeridi.", beceri="görselden cümle yazma")

# 2
Q("Konu cümlesi", "orta", "metin",
  "Read the paragraph. The first sentence is missing.\n\"______ On weekdays, I go to school and come home at four. Then I do my homework and help my mum. At weekends, I visit my grandparents or go to the cinema with my friends.\"\n**Which is the best topic sentence?**",
  "My week is busy, but I always find time for fun.",
  [("I like pizza very much.", "Konuyla ilgisiz."), ("My grandparents live in Konya.", "Ayrıntı; konu değil."), ("Last summer I went to Antalya.", "Geçmiş olay; rutin değil.")],
  "Konu cümlesi tüm paragrafı kapsar.", "Hafta içi + hafta sonu rutini.", "Genel cümle.", g=None, beceri="konu cümlesi")

# 3
Q("Takvim → paragraf", "orta", "resim",
  "Look at Doruk's planner. He is writing about his week.\n**Which sentence is correct for his paragraph?**",
  "I play table tennis twice a week, on Mondays and Thursdays.",
  [("I play table tennis every day.", "İki gün."), ("I play table tennis three times a week.", "İki gün."), ("I play table tennis only at weekends.", "Pazartesi ve perşembe.")],
  "Simgeler sayılır, günler eşlenir.", "Pzt ve Prş tenis; Cmt sinema.", "Haftada iki.",
  g=lambda n: sahne(n, dict(takvim=(0.25, 0.25, 0.72, 0.45, 7, 1, {(0, 0): "masa_tenisi_raket", (3, 0): "masa_tenisi_raket", (5, 0): "bilet_bos"}),
                            kisiler=[("kerem", "on_gosteren", 0.12, 0.8)], bant=[(0.25, 0.25, 0.72, 0.07)]), ogeler=gunler(0.25, 0.25, 0.72, 0.07)),
  cizim="Doruk'un planlayıcısı.", beceri="çizelgeden yazma")

# 4
Q("Hata bulma", "orta", "metin",
  "Read Aslı's paragraph.\n(I) My sister and I have different routines. (II) She get up very early and goes jogging. (III) I prefer sleeping until eight. (IV) In the evenings, we both watch our favourite series.\n**Which sentence has a grammar mistake?**",
  "II",
  [("I", "Doğru."), ("III", "Doğru."), ("IV", "Doğru.")],
  "3. tekil kişi -s.", "'She get' → 'She gets'.", "II.", g=None, beceri="dilbilgisi denetimi")

# 5
Q("Grafik → cümle", "orta", "grafik",
  "Bora asked 25 classmates how they go to school and wants to write a paragraph about the results.\n**Which sentence should he write?**",
  "Walking is the most popular way to get to school.",
  [("Nobody goes to school by bike.", "Bisiklet 4."), ("More students go by car than on foot.", "Araba 6, yürüyerek 11."), ("The bus is the most popular way.", "Otobüs 4.")],
  "Grafikle tutarlı cümle seçilir.", "yürüyerek 11, araba 6, otobüs 4, bisiklet 4.", "En çok yürüyerek.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [11, 6, 4, 4], ["spor_ayakkabi", "araba_kirmizi", "otobus", "bisiklet"], 12, 12, adlar=["on foot", "by car", "by bus", "by bike"]),
  cizim="Okula ulaşım grafiği.", beceri="grafikten yazma")

# 6
Q("Bağlaç", "kolay", "resim",
  "Look at the two pictures. Sena writes: \"I love reading, ______ I don't like watching TV.\"\n**Which word completes the sentence?**",
  "but",
  [("and", "Zıtlık var."), ("so", "Sonuç değil."), ("because", "Neden değil.")],
  "Zıt fikirler 'but' ile bağlanır.", "I kitap ✓, II TV ✗.", "but.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=2, satir=1, bant=0.12, paneller=[
      dict(bg="ap_kutuphane", kisiler=[("zeynep", "yan_yerde_kitap", 0.5, 0.9)]),
      dict(bg="ap_salon", kisiler=[("zeynep", "yan_oturan", 0.35, 0.9)], nesneler=[("televizyon", 0.75, 0.7, 0.25)])]), 1600, 800,
                    ogeler=[bant(2, 1, 0.12, ["likes", "dislikes"])]),
  cizim="I kitap okuyan, II TV karşısında Sena.", beceri="bağlaç seçimi")

# 7
Q("Sıralama", "orta", "metin",
  "Put the sentences in order to make a paragraph.\na) After school, I go to the gym with my brother.\nb) I'm Deniz, and I'm a very active teenager.\nc) Finally, I go to bed early because I'm always tired!\nd) Every morning, I jog for half an hour before breakfast.\n**Which is the correct order?**",
  "b – d – a – c",
  [("d – b – a – c", "Tanıtım cümlesi önce."), ("b – a – d – c", "Sabah okuldan önce."), ("b – d – c – a", "'Finally' sonda.")],
  "Tanıtım → sabah → okul sonrası → gece.", "Zaman sırası.", "b – d – a – c.", g=None, beceri="paragraf düzeni")

# 8
Q("Uygun olmayan cümle", "orta", "resim",
  "Mert is writing a paragraph about his weekend routine. Look at the picture.\n(I) On Sundays, I go to the village with my parents. (II) I help my grandpa in the garden. (III) My school starts at half past eight. (IV) In the evening, we have dinner under the trees.\n**Which sentence does NOT belong in the paragraph?**",
  "III",
  [("I", "Uygun."), ("II", "Uygun."), ("IV", "Uygun.")],
  "Paragraf birliği: hafta sonu rutini.", "III okul saati.", "III.", kt="olumsuz",
  g=lambda n: sahne(n, dict(bg="ap_koy", kisiler=[("emre", "yan_duz", 0.35, 0.9), ("dede", "yan_gosteren", 0.7, 0.9, True)], nesneler=[("sulama_kabi", 0.5, 0.9, 0.1)])),
  cizim="Köyde Mert ve dedesi.", beceri="paragraf birliği")

# 9
Q("Noktalama", "kolay", "metin",
  "Look at the picture. Taylan writes about his weekends.\n**Which sentence is written correctly?**",
  "On Saturdays, I usually play chess with my dad.",
  [("on saturdays i usually play chess with my dad.", "Büyük harf yok."), ("On Saturdays I usually play chess with my dad", "Nokta yok."), ("On saturdays, I usualy play chess with my dad.", "Gün küçük; yazım hatası.")],
  "Büyük harf, yazım, noktalama.", "Gün adları büyük harfle.", "Doğru yazım.",
  g=lambda n: sahne(n, dict(bg="ap_salon", kisiler=[("ali", "yan_oturan", 0.3, 0.9), ("baba", "yan_oturan", 0.75, 0.9, True)], nesneler=[("satranc", 0.52, 0.75, 0.15)])), cizim="Salonda babasıyla satranç oynayan genç.", beceri="yazım kuralları")

# 10
Q("Mesaj → paragraf", "orta", "resim",
  "Nil asked her friend Ece about her routine. Then she wrote: \"Ece ______ to the music course ______.\"\n**Which completes Nil's sentence correctly?**",
  "goes – twice a week",
  [("go – twice a week", "3. tekil -s."), ("goes – every day", "Salı ve cuma."), ("went – twice a week", "Rutin; geçmiş değil.")],
  "Mesajdaki bilgi 3. tekil cümleye aktarılır.", "Ece: 'Tuesdays and Fridays.'", "goes – twice a week.",
  g=lambda n: sohbet_genis(n, "elif", "ece", [("sol", "How often do you go to the music course?"), ("sag", "On Tuesdays and Fridays, after school.")]),
  cizim="Nil–Ece mesajı.", beceri="3. tekil yazma")

# 11
Q("Sahne → cümle", "kolay", "resim",
  "Look at the picture. Yusuf writes about his evenings.\n**Which sentence matches the picture?**",
  "I usually help my mum in the kitchen after dinner.",
  [("I usually play football in the park after dinner.", "Mutfakta."), ("I usually sleep on the sofa after dinner.", "Ayakta, mutfakta."), ("I usually go shopping with my dad after dinner.", "Babası yok.")],
  "Görseldeki yer ve kişi.", "Mutfakta Yusuf ve annesi.", "Mutfakta yardım.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("yusuf", "yan_duz", 0.35, 0.9), ("anne", "yan_duz", 0.7, 0.9, True)])),
  cizim="Mutfakta Yusuf ve annesi.", beceri="görselden yazma")

# 12
Q("Sıklık zarfı yeri", "orta", "metin",
  "Look at the picture. Sinan's brother always arrives at school before 8:00.\n**Which sentence uses the frequency adverb correctly?**",
  "My brother is never late for school.",
  [("My brother never is late for school.", "'be' fiilinden sonra gelir."), ("Never my brother is late for school.", "Yer yanlış."), ("My brother is late never for school.", "Yer yanlış.")],
  "Sıklık zarfı 'be'den sonra, diğer fiillerden önce.", "'is never'.", "Doğru dizim.",
  g=lambda n: sahne(n, dict(bg="ap_okul_bahce", kisiler=[("can", "yan_yuruyen", 0.4, 0.9)], nesneler=[("saat_7_30", 0.85, 0.25, 0.15, "merkez")])), cizim="Okula vaktinde giden genç; 8:00.", beceri="zarf yeri")

# 13
Q("Uzun şıklı · özet", "zor", "resim",
  "Look at the table about Kaan (row 1) and write ONE summary sentence.\n**Which sentence summarises Kaan's free time best?**",
  "Kaan reads books and plays the guitar, but he doesn't do any sports.",
  [("Kaan plays football and basketball, and he reads books.", "Spor ✗."), ("Kaan doesn't like reading or music; he loves sports.", "Ters."),
   ("Kaan plays the guitar and goes swimming every day.", "Yüzme ✗; sıklık yok.")],
  "Tablodaki ✓/✗ eksiksiz özetlenir.", "Kaan: kitap ✓, gitar ✓, futbol ✗, yüzme ✗.", "Doğru özet.",
  g=lambda n: tablo(n, ["ali", "elif", "ayse"], ["kitap_acik", "gitar", "futbol_topu", "mayo"], [["tik", "tik", "carpi", "carpi"], ["carpi", "tik", "tik", "tik"], ["tik", "carpi", "tik", "carpi"]]),
  cizim="3 kişi × 4 etkinlik tablosu; 1. satır Kaan.", beceri="özet cümle", uzun=True)

# 14
Q("Kapanış cümlesi", "orta", "metin",
  "\"I'm a member of the school basketball team. We train three times a week after school. On Saturdays we sometimes have matches. ______\"\n**Which is the best concluding sentence?**",
  "Basketball is an important part of my life.",
  [("My mother is a teacher.", "İlgisiz."), ("Then we train after school.", "Tekrar; sonuç değil."), ("Do you play basketball?", "Paragraf sonu için soru uygun değil.")],
  "Kapanış cümlesi konuyu toparlar.", "Basketbol rutini.", "Toparlayıcı cümle.", g=None, beceri="kapanış cümlesi")

# 15
Q("İlan → e-posta", "zor", "resim",
  "Read the notice. Efe wants to join and writes an e-mail.\n**Which sentence should he write?**",
  "I'd like to join the drama club because I love acting.",
  [("I'd like to join the drama club on Sundays.", "Kulüp çarşamba toplanıyor."), ("I can't come because I hate acting.", "Katılmak istiyor."), ("The drama club meets every Monday.", "Çarşamba.")],
  "Duyuru bilgisiyle tutarlı istek.", "Drama kulübü çarşamba 4'te.", "Katılma isteği + neden.",
  g=lambda n: ilan(n, dict(bg="ap_sahne", nesneler=[]), (0.25, 0.1, 0.5, 0.42), "DRAMA CLUB. Do you love acting? Join us every Wednesday at 4 p.m. in the school hall!"),
  cizim="Sahnede drama kulübü duyurusu.", beceri="duyuruya yanıt yazma")

# 16
Q("Bağlantı sözcükleri", "orta", "metin",
  "\"______, I wake up at six. ______, I take a shower and have breakfast. ______, I go to school by bus.\"\n**Which words complete the paragraph?**",
  "First – Then – After that",
  [("Finally – First – Then", "'Finally' başta olmaz."), ("Then – First – Finally", "Sıra yanlış."), ("After that – Finally – First", "Sıra yanlış.")],
  "Sıralama sözcükleri zaman düzenine uyar.", "Kalkış → duş → okul.", "First – Then – After that.", g=None, beceri="bağlantı sözcükleri")

# 17
Q("Panel → paragraf", "zor", "resim",
  "Pictures I and II show Bade on weekdays and at weekends at 9 a.m.\n**Which sentence describes the pictures best?**",
  "On weekdays I'm at school at nine, but at weekends I'm still in bed.",
  [("I'm at school at nine every day.", "Hafta sonu yatakta."), ("At weekends I go to school at nine.", "Ters."), ("I always sleep until nine.", "Hafta içi okulda.")],
  "İki panel karşılaştırılır.", "I sınıfta 9:00, II yatakta 9:00.", "Karşılaştırmalı cümle.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=2, satir=1, bant=0.12, paneller=[
      dict(bg="ap_sinif", kisiler=[("ayse", "yan_oturan", 0.4, 0.9)], nesneler=[("saat_9", 0.85, 0.25, 0.18, "merkez")]),
      dict(bg="ap_yatak_oda", kisiler=[("ayse", "yan_uyuyan", 0.55, 0.85)], nesneler=[("saat_9", 0.85, 0.25, 0.18, "merkez")])]), 1600, 800,
                    ogeler=[bant(2, 1, 0.12, ["weekdays", "weekends"])]),
  cizim="I sınıfta, II yatakta Bade; ikisinde 9:00.", beceri="karşılaştırmalı yazma", uzun=True)

# 18
Q("Birleştirme", "orta", "metin",
  "\"I like swimming. I go to the pool every Sunday.\"\n**Which is the best way to join the two sentences?**",
  "I like swimming, so I go to the pool every Sunday.",
  [("I like swimming, but I go to the pool every Sunday.", "Zıtlık yok."), ("I like swimming because I go to the pool every Sunday.", "Neden-sonuç ters."), ("I like swimming or I go to the pool every Sunday.", "Anlamsız.")],
  "Sonuç bağlacı 'so'.", "Sevdiği için gidiyor.", "so.", g=None, beceri="cümle birleştirme")

# 19
Q("Fotoğraf → cümle", "kolay", "resim",
  "Selim is writing about his weekend hobby. Look at the picture.\n**Which sentence fits?**",
  "Every Saturday, I go cycling with my friends in the park.",
  [("Every Saturday, I go swimming in the sea.", "Park, bisiklet."), ("Every Saturday, I play computer games at home.", "Dışarıda."), ("Every Saturday, I go to the library.", "Kütüphane değil.")],
  "Görseldeki etkinlik.", "Parkta bisikletli gençler.", "Bisiklet.",
  g=lambda n: sahne(n, dict(bg="ap_park", kisiler=[("yusuf", "yan_bisiklette", 0.35, 0.9), ("ayse", "yan_bisiklette", 0.72, 0.9)])),
  cizim="Parkta bisiklet süren iki genç.", beceri="görselden yazma")

# 20
Q("En iyi paragraf", "zor", "metin",
  "**Which is the best short paragraph about a teenager's regular activities?**",
  "Tuna is fourteen. He gets up at seven and goes to school. After school, he usually plays basketball. In the evenings, he does his homework and reads comics.",
  [("Tuna is fourteen. Yesterday he went to the zoo. He saw lions. It was fun.", "Geçmiş tek olay."),
   ("Tuna is fourteen. He get up at seven. He play basketball. He read comics.", "-s ekleri eksik."),
   ("Tuna likes basketball. Basketball is a team sport. It was invented in 1891.", "Rutin değil; konu kayıyor.")],
  "Geniş zaman, doğru dilbilgisi, rutin içerik.", "Dört paragraf.", "Doğru paragraf.", g=None, beceri="paragraf değerlendirme", uzun=True)
