# E8.1.W1 · 20 soru (davete özür ve gerekçe mektubu yazma).
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(BURA, "..", "..", "_onarim")); import onar8 as O8   # denetim ing78 onarımı
from PIL import Image as _I, ImageDraw as _D
_TMP = "/tmp/w1b/"; os.makedirs(_TMP, exist_ok=True)


def kart(n, taban, beyaz, ogeler, renk="white"):
    im = _I.open(TABAN + taban + ".png").convert("RGB"); W, H = im.size; d = _D.Draw(im)
    for x, y, w, h in beyaz: d.rectangle([x * W, y * H, (x + w) * W, (y + h) * H], fill=renk)
    yol = _TMP + taban + ".png"; im.save(yol)
    ad = f"{n:02d}.png"; etiketle(yol, os.path.join(GD, ad), ogeler); return ad


def satirlar(x, y, w, h, metinler, maks=34):
    k = h / len(metinler)
    return [kutu(x, y + i * k, w, k, t, maks=maks) for i, t in enumerate(metinler)]


KREM = "#FDFAF3"

# 1
Q("K8 Boşluk doldurma", "kolay", "resim",
  "Can got Elif's invitation and wrote this letter.\n**Which sentence completes the letter?**",
  "Unfortunately, I can't come.",
  [("I'd love to come, and I'll be there.", "Sonraki gerekçe ve iyi dilek ret mektubunu gösterir."),
   ("Please invite me next year.", "Gerekçeden önce ret cümlesi gerekir; bu cümle reddi bildirmez."),
   ("I'm sorry I broke your toy.", "Konuyla ilgisiz bir özür.")],
  "Özür mektubu: teşekkür → ret → gerekçe → iyi dilek.", "Boşluktan sonra gerekçe (büyükanne-dede ziyareti) geliyor.",
  "Boşluğa ret cümlesi gelir.",
  g=lambda n: kart(n, "ING8_E81W_G01", [(0.07, 0.25, 0.2, 0.17)],
                   [kutu(0.07, 0.19, 0.2, 0.06, "Party!", kalin=True, maks=26)] + satirlar(0.07, 0.26, 0.2, 0.15, ["Saturday, 3 p.m.", "Elif's house"], maks=22) +
                   satirlar(0.33, 0.1, 0.43, 0.34, ["Dear Elif,", "Thank you for inviting me", "to your birthday party.", "______"], maks=30) +
                   satirlar(0.25, 0.46, 0.5, 0.42, ["I have to visit my grandparents", "in Bursa this weekend.", "I hope you have a wonderful time!", "Love, Can"], maks=30), renk=KREM),
  cizim="Çizgili mektup kâğıdı; köşede davetiye.", beceri="mektup bölümünü tamamlama")

# 2
Q("Gerekçe · olumsuz kök", "orta", "resim",
  "Four friends can't come to Ece's party. Look at the pictures I–IV.\n**Which reason is NOT shown in the pictures?**",
  "My cousin is getting married on that day.",
  [("I'm flying to another city with my family.", "Resim I (uçak, aile)."), ("My grandma is ill, so I'm visiting her in hospital.", "Resim II (hasta büyükanne, doktor)."),
   ("I have an important exam on Monday, so I must study.", "Resim III (kitaplar, saat).")],
  "Her gerekçe bir panelle doğrulanır; dışarıda kalan bulunur.", "I uçak, II hastane, III ders, IV futbol turnuvası.",
  "Düğün gerekçesi resimlerde yok.", kt="olumsuz",
  g=lambda n: gorsel(n, "ING8_E81W_G02", [bant(2, 2, 0.1, ["I", "II", "III", "IV"])]), cizim="4 panel gerekçe.", beceri="gerekçe-resim", uzun=True)

# 3
Q("Uygunsuz cümle", "kolay", "resim",
  "Emre is writing a reply to his friend's party invitation. Look at his thought bubble.\n**Which sentence should NOT be in Emre's letter?**",
  "I'm really happy to come to your party!",
  [("I'm sorry I can't come to your party.", "Balondaki çarpıyla uyumlu."), ("I hope you have a great day.", "İyi dilek; uygun."),
   ("Happy birthday in advance!", "Önceden kutlama; uygun.")],
  "Balonda pasta + çarpı + üzgün yüz: partiye gidemiyor.", "Düşünce balonu.", "Kabul cümlesi mektupla çelişir.", kt="olumsuz",
  g=lambda n: gorsel(n, "ING8_E81W_G03"), cizim="Masada mektup yazan Emre; balonda pasta ve çarpı.", beceri="mektuba uygun cümle")

# 4
Q("Zarf okuma", "kolay", "resim",
  "Look at the envelope.\n**Which of the following is correct?**",
  "Can is sending the letter from Ankara to İzmir.",
  [("Elif is sending the letter to Can.", "Gönderen (sol üst) Can."), ("Can lives on Lale Street.", "Lale Sokak Elif'in adresi."),
   ("The letter is going to Ankara.", "Alıcı adresi İzmir.")],
  "Sol üst = gönderen, sağ alt = alıcı.", "From: Can Yılmaz, Ankara; To: Elif Kaya, 12 Lale Street, İzmir.", "Ankara'dan İzmir'e.",
  g=lambda n: kart(n, "ING8_E81W_G04", [(0.15, 0.16, 0.26, 0.15), (0.43, 0.55, 0.4, 0.24)],
                   satirlar(0.155, 0.16, 0.25, 0.14, ["From: Can Yılmaz", "8 Gül Street, Ankara"], maks=28) +
                   satirlar(0.44, 0.56, 0.38, 0.22, ["To: Elif Kaya", "12 Lale Street", "İzmir"], maks=34), renk="#FBF1DA"),
  cizim="Zarf: gönderen ve alıcı.", beceri="zarf düzeni")

# 5
Q("Mektup yapısı", "orta", "resim",
  "The diagram shows the parts of an apology letter. Look at the icons.\n**Which sentence goes in box 3?**",
  "My family is going on holiday by plane that day.",
  [("Dear Defne,", "Selamlama = kutu 1 (gülen yüz)."), ("I'm so sorry I can't come.", "Özür = kutu 2 (üzgün yüz)."),
   ("Have a great party! Here's a small present.", "Kapanış/iyi dilek = kutu 4 (hediye).")],
  "Kutu sırası: selamlama → özür → gerekçe → iyi dilek; kutu 3'teki uçak gerekçeyi gösterir.", "Kutu 3: uçak simgesi.", "Gerekçe cümlesi.",
  g=lambda n: kart(n, "ING8_E81W_G05", [(0.34, 0.075, 0.42, 0.12), (0.34, 0.315, 0.42, 0.12), (0.34, 0.555, 0.42, 0.12), (0.34, 0.795, 0.42, 0.12)],
                   [kutu(0.34, 0.075, 0.42, 0.12, "1", kalin=True, maks=44), kutu(0.34, 0.315, 0.42, 0.12, "2", kalin=True, maks=44),
                    kutu(0.34, 0.555, 0.42, 0.12, "3", kalin=True, maks=44), kutu(0.34, 0.795, 0.42, 0.12, "4", kalin=True, maks=44)], renk="#F4F4F4"),
  cizim="Mektup bölümleri şeması (4 kutu, ikonlu).", beceri="mektup yapısı")

# 6
Q("K1 Öncüllü · e-posta", "orta", "resim",
  "Read Defne's invitation (left) and Emre's reply (right).\nI. Emre thanks Defne for the invitation.\nII. Emre gives a reason for not coming.\nIII. Emre suggests another day to meet.\n**Which of the statements above are correct?**",
  "I and II",
  [("I only", "II: 'My cousin is getting married' gerekçedir."), ("II and III", "Başka gün önerisi yok; I doğru."), ("I, II and III", "III yanlış.")],
  "Yanıttaki her öğe (teşekkür, özür, gerekçe, öneri) aranır.", "Emre: 'Thanks… I'm sorry, but I can't come. My cousin is getting married…'", "I ve II.",
  g=lambda n: kart(n, "ING8_E81W_G06", [(0.03, 0.39, 0.45, 0.5), (0.52, 0.39, 0.45, 0.5), (0.1, 0.14, 0.38, 0.2), (0.59, 0.14, 0.38, 0.2)],
                   satirlar(0.1, 0.14, 0.38, 0.19, ["From: Defne", "To: Emre", "Subject: Pizza party!"], maks=24) +
                   satirlar(0.59, 0.14, 0.38, 0.19, ["From: Emre", "To: Defne", "Subject: Re: Pizza party!"], maks=24) +
                   satirlar(0.04, 0.4, 0.43, 0.48, ["Hi Emre,", "I'm having a pizza party", "on Friday at 6 p.m.", "Can you come?", "Defne"], maks=26) +
                   satirlar(0.53, 0.4, 0.43, 0.48, ["Hi Defne,", "Thanks for the invitation. I'm sorry,", "but I can't come. My cousin is", "getting married on Friday evening.",
                                                   "I hope you enjoy the party!", "Emre"], maks=24)),
  cizim="İki e-posta: davet ve özürlü yanıt.", beceri="yanıt mektubunu çözümleme")

# 7
Q("Plan + mektup", "zor", "resim",
  "Defne invites Can to her party on Saturday. Look at Can's plan for next week.\n(guitar = guitar lesson, book = book club, cake = Defne's party, plane = family trip, ball = football match)\n**Which is the best sentence for Can's apology letter?**",
  "I'm afraid I can't come because I'm flying to another city with my family on Saturday.",
  [("I'm afraid I can't come because I have a guitar lesson on Saturday.", "Gitar dersi salı."),
   ("I'm afraid I can't come because I have a football match on Saturday.", "Maç pazar."),
   ("I'm happy to tell you that I'm free on Saturday.", "Cumartesi uçak (aile gezisi) de var; boş değil.")],
  "Parti günü planda ikinci etkinliği (uçak) bulup gerekçe yapmak.", "Cumartesi: pasta + uçak.", "Aile uçak yolculuğu gerekçedir.",
  g=lambda n: gorsel(n, "ING8_E81W_G07", [kutu(0.04 + i * 0.1314, 0.25, 0.1314, 0.08, g, kalin=True, maks=28) for i, g in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])]),
  cizim="Haftalık plan; cumartesi pasta + uçak.", beceri="plandan gerekçe seçme", uzun=True)

# 8
Q("Özür cümlesi", "orta", "resim",
  "Can couldn't come to Elif's party, so there is an empty chair at the table. Later, Can wrote Elif a letter.\n**Which sentence from his letter is an apology?**",
  "I'm really sorry I missed your party.",
  [("Your party was on Saturday afternoon.", "Bilgi veriyor; özür değil."), ("I was at my aunt's house in Bursa.", "Gerekçe; özür değil."),
   ("See you at school on Monday.", "Kapanış; özür değil.")],
  "Özür cümlesi 'sorry' ile pişmanlık bildirir.", "Boş sandalye: Can partiye gelmedi.", "Özür cümlesi seçilir.",
  g=lambda n: gorsel(n, "ING8_E81W_G08"), cizim="Partide boş sandalye.", beceri="mektup cümlelerinin işlevi")

# 9
Q("Mesaj · olumsuz kök", "orta", "resim",
  "Read Can's message to Elif.\n**Which of the following is NOT in Can's message?**",
  "He suggests meeting at the weekend.",
  [("He apologizes for not coming.", "'I'm so sorry' var."), ("He explains why he can't come.", "Ateş ve doktor gerekçesi var."),
   ("He says when he will give her present.", "'at school on Monday' var.")],
  "Mesajdaki öğeler tek tek kontrol edilir.", "Mesaj: özür + ateş + hediye okulda.", "Hafta sonu buluşma önerisi yok.", kt="olumsuz",
  g=lambda n: kart(n, "ING8_E81W_G09", [], [kutu(0.425, 0.19, 0.185, 0.43, "Hi Elif! I'm so sorry, but I can't come to your party tomorrow. I have a high fever and the doctor says I must stay in bed. I'll give you your present at school on Monday. Have fun!", maks=24),
                                           kutu(0.39, 0.67, 0.185, 0.16, "Oh no! Get well soon, Can!", maks=26)]),
  cizim="Can'ın özür mesajı; yanında hediye.", beceri="mesaj öğeleri")

# 10
Q("Panel · mektup", "kolay", "resim",
  "Look at the pictures. In picture III, Can is writing a letter to Elif.\n**Which sentence should Can write?**",
  "I'm sorry I can't come because I'll be on holiday with my family.",
  [("I can come because I'm free that day.", "Resim II tatili gösteriyor."), ("I'm sorry I lost your invitation.", "Resim I'de davetiyeyi alıyor."),
   ("Would you like to come to the beach with me?", "Davet değil, yanıt yazıyor.")],
  "Panel sırası: davetiye → tatil → yanıt mektubu.", "II: ailece sahil.", "Tatil gerekçeli özür.",
  g=lambda n: gorsel(n, "ING8_E81W_G10", [bant(3, 1, 0.13, ["I", "II", "III"])]), cizim="3 panel.", beceri="gerekçeli özür", uzun=True)

# 11
Q("İki mektup karşılaştırma", "zor", "resim",
  "Zeynep (A) and Selin (B) wrote these letters to reply to Ece's invitation.\n**Which of the following is correct?**",
  "Letter A doesn't give a reason, but letter B does.",
  [("Both letters give a reason.", "A'da gerekçe yok."), ("Letter B doesn't have a good wish.", "B 'I hope you have a great party' diyor."),
   ("Letter A accepts the invitation.", "A da reddediyor.")],
  "Mektup ölçütleri: selamlama, teşekkür, özür, gerekçe, iyi dilek, imza.", "A: teşekkür + ret; B: + gerekçe + dilek + hediye.", "A'da gerekçe eksik.",
  g=lambda n: kart(n, "ING8_E81W_G11", [(0.05, 0.1, 0.42, 0.85), (0.53, 0.1, 0.42, 0.85)],
                   [kutu(0.02, 0.02, 0.06, 0.07, "A", kalin=True, maks=40), kutu(0.5, 0.02, 0.06, 0.07, "B", kalin=True, maks=40)] +
                   satirlar(0.06, 0.12, 0.4, 0.5, ["Dear Ece,", "Thanks for the invitation.", "I'm sorry, but I can't come", "to your party.", "Love, Zeynep"], maks=26) +
                   satirlar(0.54, 0.12, 0.4, 0.82, ["Dear Ece,", "Thank you for inviting me.", "I'm really sorry, but I can't come", "because my family is moving", "to a new house that day.",
                                                   "I hope you have a great party.", "I'll bring your present", "to school on Monday.", "Love, Selin"], maks=24), renk=KREM),
  cizim="İki mektup: kısa ve uzun.", beceri="mektupları ölçütle karşılaştırma", uzun=True)

# 12
Q("Görsel seçenek", "orta", "resim",
  "Read part of Defne's letter: \"…I'm sorry, but I can't come to your party. I have to go to the hospital for a check-up on Saturday morning…\"\n**Which picture shows Defne's reason?**",
  "B",
  [("A", "Yolculuk gerekçesi değil."), ("C", "Ders çalışma değil."), ("D", "Maç değil.")],
  "'hospital… check-up' → doktor.", "Gerekçe: hastane kontrolü.", "B (doktor).",
  g=lambda n: O8.gerekce4(GD, n), cizim="4 gerekçe ikonu.", beceri="gerekçe-görsel")

# 13
Q("Kartpostal okuma", "zor", "resim",
  "Read Can's postcard to Elif.\n**Why did Can miss Elif's party?**",
  "His parents had planned a holiday before the party.",
  [("He didn't want to go to the party.", "Özür diliyor ve hediye getirecek; isteksiz değil."), ("He forgot the date of the party.", "Unutmadı; tatil önceden planlanmış."),
   ("He was ill in Antalya.", "Hastalık geçmiyor; denizi anlatıyor.")],
  "'booked this holiday months ago' → tatil önceden planlanmış.", "Kartpostal metni.", "Önceden planlanmış aile tatili.",
  g=lambda n: kart(n, "ING8_E81W_G13", [(0.58, 0.4, 0.34, 0.45)],
                   satirlar(0.58, 0.4, 0.34, 0.44, ["Dear Elif,", "Greetings from Antalya! I'm sorry", "I missed your party. My parents", "booked this holiday months ago.",
                                                   "The sea is amazing! I'll bring", "you a present. Love, Can"], maks=22), renk=KREM),
  cizim="Sahil resimli kartpostal.", beceri="kartpostaldan gerekçe", uzun=True)

# 14
Q("Kontrol listesi", "zor", "resim",
  "Emre checked his apology letter with this list.\n**What should Emre add to his letter?**",
  "an apology and a good wish",
  [("a greeting and a signature", "İkisi işaretli."), ("a reason and a signature", "İkisi de işaretli."), ("only a greeting", "Selamlama işaretli; eksikler başka.")],
  "İşaretsiz kutular eksik öğeleri gösterir.", "İşaretsiz: Apology, Good wish/present.", "Özür ve iyi dilek eklemeli.",
  g=lambda n: kart(n, "ING8_E81W_G14", [(0.27, 0.2, 0.44, 0.72)],
                   [kutu(0.25, 0.05, 0.5, 0.09, "MY LETTER CHECKLIST", kalin=True, maks=40)] +
                   [kutu(0.28, y, 0.43, 0.08, t, maks=34) for y, t in [(0.2, "Greeting (Dear …,)"), (0.35, "Apology (I'm sorry …)"), (0.51, "Reason (because …)"),
                                                                       (0.65, "Good wish / present"), (0.81, "Signature (Love, …)")]]),
  cizim="5 maddelik kontrol listesi; 3'ü işaretli.", beceri="mektubu öz denetleme")

# 15
Q("Kart yazma", "kolay", "resim",
  "Can couldn't go to Elif's party. Now he is leaving a present and a card at her door.\n**What could Can's card say?**",
  "Sorry I couldn't come to your party. Happy birthday!",
  [("Thanks for coming to my party!", "Partiye gelen Can değil; ev sahibi de değil."), ("Please come to my party next week!", "Davet; durumla ilgisiz."),
   ("I'm sorry I broke your window.", "İlgisiz özür.")],
  "Kart; özür + kutlama içerir.", "Kapıya hediye bırakan Can.", "Özür + kutlama.",
  g=lambda n: gorsel(n, "ING8_E81W_G15"), cizim="Elif'in kapısına hediye bırakan Can.", beceri="kısa kart")

# 16
Q("Sıralama", "orta", "metin",
  "Put the parts of Mert's letter in the correct order.\na) Love, Mert\nb) Dear Ayşe,\nc) I'm sorry, but I can't come to your party on Sunday.\nd) I hope you have a great time!\ne) My grandparents are visiting us from Sivas that day.\n**Which order is correct?**",
  "b – c – e – d – a",
  [("b – e – c – d – a", "Gerekçe özürden önce gelmiş."), ("c – b – e – d – a", "Selamlama başta olmalı."), ("b – c – d – e – a", "İyi dilek gerekçeden önce gelmiş.")],
  "Selamlama → özür → gerekçe → iyi dilek → imza.", "Beş bölüm.", "b – c – e – d – a.", g=None, beceri="mektup sırası")

# 17
Q("Uygunsuz cümle", "kolay", "metin",
  "**Which sentence is NOT suitable for an apology letter to a friend?**",
  "Your parties are always boring anyway.",
  [("I'm really sorry I can't make it.", "Uygun özür."), ("My cousin's wedding is on the same day.", "Uygun gerekçe."), ("I hope you have lots of fun!", "Uygun iyi dilek.")],
  "Özür mektubu kibar olmalı.", "Kaba cümle aranıyor.", "Kırıcı cümle uygun değil.", kt="olumsuz", g=None, beceri="kibar dil")

# 18
Q("Bağlaç", "kolay", "metin",
  "\"I'm sorry I can't come to your party ______ I have a piano exam that day.\"\n**Which word completes the sentence?**",
  "because",
  [("so", "'so' sonuç bildirir; burada neden gerekir."), ("but", "Zıtlık yok."), ("and", "Ekleme; gerekçe bağı kurmaz.")],
  "Gerekçe 'because' ile bağlanır.", "Sınav = neden.", "because.", g=None, beceri="gerekçe bağlacı")

# 19
Q("En iyi mektup", "zor", "metin",
  "Ali invited Kerem to his birthday party on Friday. Kerem can't go because he has a basketball tournament.\n**Which is the best letter for Kerem?**",
  "Dear Ali, thanks for the invitation. I'm sorry, but I can't come because I have a basketball tournament on Friday. Have a great birthday! Kerem",
  [("Dear Ali, I can't come. I have a basketball tournament. Kerem", "Teşekkür, özür ve iyi dilek eksik."),
   ("Dear Ali, thanks for the invitation. I'd love to come! See you on Friday. Kerem", "Kabul ediyor; durumla çelişir."),
   ("Dear Ali, I'm sorry, but I can't come because I don't like birthday parties. Kerem", "Gerçek gerekçe değil ve kırıcı.")],
  "En iyi mektup tüm öğeleri doğru gerekçeyle içerir.", "Gerekçe: basketbol turnuvası.", "Tam ve kibar mektup.", g=None, beceri="mektup değerlendirme", uzun=True)

# 20
Q("Kibar kapanış", "orta", "metin",
  "\"Dear Kerem, I can't come to your football party on Saturday. I have to go to my cousin's wedding. Bye, Ali\"\n**Which sentence can Ali add to make his letter more polite?**",
  "I'm really sorry, and I hope you all have fun!",
  [("Don't call me again.", "Kaba."), ("I don't like football anyway.", "Kırıcı."), ("Can you change the party day for me?", "Ev sahibinden talepte bulunuyor; kibarlığı artırmaz.")],
  "Kibarlık: özür + iyi dilek.", "Mektupta özür ve dilek yok.", "Özür + iyi dilek eklenir.", g=None, beceri="mektubu geliştirme")
