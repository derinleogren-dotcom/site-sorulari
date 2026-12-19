# E8.1.R2 · 20 soru (davetiye, kart, e-posta okuma).
from PIL import Image as _I, ImageDraw as _D
_TMP = "/tmp/r2b/"; os.makedirs(_TMP, exist_ok=True)


def kart(n, taban, beyaz, ogeler):
    """Taban PNG'deki gri satır yerlerini beyazla örtüp metin bindirir."""
    im = _I.open(TABAN + taban + ".png").convert("RGB"); W, H = im.size; d = _D.Draw(im)
    for x, y, w, h in beyaz: d.rectangle([x * W, y * H, (x + w) * W, (y + h) * H], fill="white")
    yol = _TMP + taban + ".png"; im.save(yol)
    ad = f"{n:02d}.png"; etiketle(yol, os.path.join(GD, ad), ogeler); return ad


def satirlar(x, y, w, h, metinler, maks=34, kalin0=False):
    k = h / len(metinler)
    return [kutu(x, y + i * k, w, k, t, maks=maks, kalin=(kalin0 and i == 0)) for i, t in enumerate(metinler)]


# 1
Q("Davetiye okuma", "kolay", "resim",
  "Read Elif's birthday invitation.\n**When must the guests answer the invitation?**",
  "by Thursday",
  [("on Saturday", "Parti günü; yanıt günü değil."), ("at 3 p.m.", "Partinin başlama saati."), ("on 13 March", "Parti tarihi.")],
  "RSVP satırı yanıtın son gününü verir.", "'RSVP: Call Elif by Thursday.'", "Son yanıt günü perşembe.",
  g=lambda n: kart(n, "ING8_E81RR_G01", [(0.26, 0.47, 0.48, 0.41)],
                   [kutu(0.27, 0.35, 0.46, 0.09, "COME TO MY BIRTHDAY PARTY!", kalin=True, maks=40)] +
                   satirlar(0.27, 0.48, 0.46, 0.38, ["Elif is turning 14!", "When: Saturday, 13 March, 3–6 p.m.", "Where: 12 Gül Street", "Bring: your dancing shoes!", "RSVP: Call Elif by Thursday."])),
  cizim="Doğum günü davetiyesi.", beceri="davetiyeden ayrıntı")

# 2
Q("Davetiye · koşul", "orta", "resim",
  "Read the picnic invitation.\n**What will happen if it rains on Sunday?**",
  "They will meet at Can's house.",
  [("They will cancel the picnic.", "İptal yok; yer değişiyor."), ("They will have the picnic next Sunday.", "Erteleme yok."),
   ("They will fly kites at school.", "Okul geçmiyor.")],
  "'If it rains…' cümlesi koşulu ve sonucu verir.", "'If it rains, we will meet at Can's house.'", "Yağmurda Can'ın evinde buluşacaklar.",
  g=lambda n: kart(n, "ING8_E81RR_G02", [(0.09, 0.47, 0.49, 0.41)],
                   [kutu(0.11, 0.35, 0.42, 0.09, "SPRING PICNIC", kalin=True, maks=44)] +
                   satirlar(0.1, 0.48, 0.47, 0.38, ["Join us in Maçka Park!", "Sunday, 22 April, 11 a.m.", "We'll bring sandwiches and fruit.", "Bring a kite or a ball!", "If it rains, we will meet at Can's house."], maks=30)),
  cizim="Piknik davetiyesi; yanda park.", beceri="koşullu bilgi")

# 3
Q("K1 Öncüllü · e-posta", "zor", "resim",
  "Read Defne's e-mail.\nI. The movie night will be at Defne's house.\nII. Defne's parents will be at home on Friday night.\nIII. Elif doesn't need to find a way to go home.\n**Which of the statements above are correct?**",
  "I and III",
  [("I only", "III: 'My dad will drive everyone home' — eve dönüş sorunu yok."),
   ("II and III", "'My parents are going out' II'yi yanlışlar."), ("I, II and III", "II metinle çelişir.")],
  "E-postadaki her cümle bir öncülü doğrular ya da yanlışlar.", "'having a movie night at home', 'parents are going out', 'my dad will drive everyone home'.",
  "I ve III doğru.",
  g=lambda n: kart(n, "ING8_E81RR_G03", [(0.1, 0.37, 0.8, 0.53), (0.22, 0.13, 0.68, 0.18)],
                   [kutu(0.11, 0.14, 0.1, 0.05, "From:", maks=26), kutu(0.23, 0.14, 0.6, 0.05, "Defne", maks=26, ic=0.0),
                    kutu(0.11, 0.2, 0.1, 0.05, "To:", maks=26), kutu(0.23, 0.2, 0.6, 0.05, "Elif", maks=26, ic=0.0),
                    kutu(0.11, 0.26, 0.1, 0.05, "Subject:", maks=26), kutu(0.23, 0.26, 0.6, 0.05, "Movie night!", maks=26, ic=0.0)] +
                   satirlar(0.11, 0.38, 0.78, 0.5, ["Hi Elif,", "My parents are going out on Friday night, so I'm having", "a movie night at home with some friends. We'll watch a comedy",
                                                    "and eat popcorn. It starts at 7 p.m. My dad will drive", "everyone home at 10 p.m. Can you come? Let me know by Wednesday.", "Love, Defne"], maks=28)),
  cizim="E-posta penceresi; gönderen Defne.", beceri="e-postadan doğru-yanlış")

# 4
Q("İki davetiye", "orta", "resim",
  "Read the two invitations.\n**Which of the following is correct?**",
  "Guests should bring a song to the goodbye party.",
  [("The birthday party is at school.", "Doğum günü Can'ın evinde."), ("Mr. Demir is having a birthday party.", "Mr. Demir için veda partisi."),
   ("Both parties are on Friday.", "Veda partisi perşembe.")],
  "İki metin karşılaştırılırken bilgi doğru davetiyeye bağlanmalı.", "Sol: Can 14, cuma, Can'ın evi; sağ: Mr. Demir, perşembe, okul bahçesi, şarkı getir.",
  "Veda partisine şarkı getirilecek.",
  g=lambda n: kart(n, "ING8_E81RR_G04", [(0.06, 0.47, 0.4, 0.41), (0.55, 0.47, 0.4, 0.41)],
                   [kutu(0.08, 0.35, 0.36, 0.09, "BIRTHDAY PARTY", kalin=True, maks=40), kutu(0.57, 0.35, 0.36, 0.09, "GOODBYE PARTY", kalin=True, maks=40)] +
                   satirlar(0.07, 0.48, 0.38, 0.38, ["Can is turning 14!", "Friday, 5 p.m.", "At Can's house", "No presents, please!"], maks=30) +
                   satirlar(0.56, 0.48, 0.38, 0.38, ["Mr. Demir is leaving our school.", "Thursday, 3 p.m.", "School garden", "Please bring a song for him!"], maks=30)),
  cizim="Doğum günü ve veda partisi davetiyeleri.", beceri="iki metni karşılaştırma", uzun=True)

# 5
Q("Davet türü", "orta", "resim",
  "Elif opened an envelope and found this card:\n\"Dear Elif, we have just moved into a new flat on Lale Street! Come and see our new home on Saturday at 4 p.m. We'll have tea and cake together. – The Yılmaz family\"\n**What kind of event is this?**",
  "a party for a new home",
  [("a birthday party", "Yaş ya da doğum günü geçmiyor."), ("a wedding", "Evlilik geçmiyor."), ("a goodbye party", "Taşınıp gidiyorlar değil, yeni eve geldiler.")],
  "Davetin türü, metindeki anahtar bilgiden (new flat, new home) çıkarılır.", "'just moved into a new flat… see our new home'", "Yeni ev partisi.",
  g=lambda n: gorsel(n, "ING8_E81RR_G05"), cizim="Masada açılmış zarf, davetiye, hediye.", beceri="davet türünü belirleme")

# 6
Q("Afiş okuma", "orta", "resim",
  "Emre plays the guitar and Elif paints. They want to join the event on the poster.\n**What must they do first?**",
  "Sign up with Ms. Kaya by Monday.",
  [("Go to the school hall on Monday.", "Okul salonu gösterinin yeri; pazartesi kayıt son günü."),
   ("Bring their paintings by Friday.", "Afişte resim getirme tarihi yok."), ("Call Ms. Kaya on Friday.", "Cuma gösteri günü.")],
  "Katılmak için ilk adım afişteki kayıt bilgisidir.", "'Sign up with Ms. Kaya by Monday.'", "Pazartesiye kadar kayıt.",
  g=lambda n: kart(n, "ING8_E81RR_G06", [(0.36, 0.5, 0.28, 0.32)],
                   [kutu(0.37, 0.38, 0.26, 0.07, "TALENT SHOW", kalin=True, maks=34)] +
                   satirlar(0.365, 0.51, 0.27, 0.3, ["Sing, dance, play or paint!", "Friday, 20 May, 2 p.m.", "School hall", "Sign up with Ms. Kaya by Monday."], maks=24)),
  cizim="Okul panosunda yetenek gösterisi afişi; Emre ve Elif bakıyor.", beceri="afişten talimat")

# 7
Q("Takvim + davet", "orta", "resim",
  "Look at Can's calendar for March and read Defne's message.\n\"Hi Can! I'm having a picnic on Sunday the 14th. Would you like to come?\"\n(cake = party, ball = football match, book = book club)\n**Why can't Can accept the invitation?**",
  "He has a football match on that day.",
  [("He has a birthday party on that day.", "Parti 13 Mart cumartesi."), ("He has a book club on that day.", "Kitap kulübü 24 Mart çarşamba."),
   ("The picnic is on a school day.", "14 Mart pazar.")],
  "Davet tarihi takvimde bulunup o güne yazılı plan okunur.", "14 Mart pazar: top simgesi.", "O gün futbol maçı var.",
  g=lambda n: gorsel(n, "ING8_E81RR_G07", [kutu(0.05, 0.0, 0.9, 0.1, "MARCH 2027", kalin=True, maks=44)] +
                     [kutu(0.05 + i * 0.1286, 0.15, 0.1286, 0.07, g, kalin=True, maks=28) for i, g in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])] +
                     [kutu(0.055 + c * 0.1286, 0.225 + r * 0.148, 0.05, 0.05, str(r * 7 + c + 1), maks=26) for r in range(5) for c in range(7) if r * 7 + c + 1 <= 31]),
  cizim="Mart takvimi; 13 parti, 14 maç, 24 kitap.", beceri="takvim + davet")

# 8
Q("Mesaj · çıkarım", "zor", "resim",
  "Look at Can's messages and his thought bubble.\n**Why does Ali say \"Good luck!\"?**",
  "Can probably has an exam to study for.",
  [("Can is going to the science museum.", "Can daveti reddetti."), ("Ali is going to a football match.", "Mesajlarda maç yok."),
   ("Can is going to buy a new phone.", "İlgisiz.")],
  "Ret mesajı + düşünce balonundaki kitaplar + 'Good luck' → sınav.", "Ali: müzeye davet; Can: 'Sorry, I can't. I have to study.'; Ali: 'Oh, OK. Good luck!'",
  "Can ders çalışacak; Ali sınavı için iyi dilekte bulunuyor.",
  g=lambda n: kart(n, "ING8_E81RR_G08", [], [kutu(0.39, 0.19, 0.185, 0.27, "Hi Can! We're going to the science museum on Saturday. Do you want to come?", maks=26),
                                            kutu(0.425, 0.5, 0.19, 0.15, "Sorry, I can't. I have to study.", maks=26),
                                            kutu(0.39, 0.69, 0.185, 0.15, "Oh, OK. Good luck!", maks=26)]),
  cizim="Can'ın telefonu; balonda kitaplar.", beceri="mesajdan çıkarım", uzun=True)

# 9
Q("Davetiye · ayrıntı", "kolay", "resim",
  "Can is reading this invitation:\n\"Dear Can, I'm having a surprise party for my sister's 10th birthday on Sunday at 2 p.m. Please don't tell her! – Emre\"\n**Which of the following is correct?**",
  "Emre's sister doesn't know about the party.",
  [("It is Emre's birthday on Sunday.", "Doğum günü kız kardeşinin."), ("Can doesn't want to go to the party.", "Balonda gülen yüz ve pasta var."),
   ("The party is on Saturday.", "Parti pazar.")],
  "'surprise' ve 'don't tell her' sürprizi gösterir.", "Sürpriz parti, pazar 14.00.", "Kız kardeşi partiyi bilmiyor.",
  g=lambda n: gorsel(n, "ING8_E81RR_G09"), cizim="Can davetiye okuyor; balonda pasta ve gülen yüz.", beceri="ayrıntı")

# 10
Q("Görsel seçenek", "kolay", "resim",
  "Kerem's e-mail: \"Come to my event on Saturday! Don't forget to bring your board and pieces. We'll play in pairs, and the winner will get a medal!\"\n**Which invitation is Kerem writing about?**",
  "D",
  [("A", "Doğum günü; tahta ve taş yok."), ("B", "Piknik; takım oyunu ve tahta yok."), ("C", "Konser; müzik dinlenir.")],
  "'board and pieces' satranç tahtası ve taşlarıdır.", "D davetiyesinde satranç simgesi.", "Satranç turnuvası (D).",
  g=lambda n: gorsel(n, "ING8_E81RR_G10", [bant(4, 1, 0.13, ["A", "B", "C", "D"])]), cizim="4 küçük davetiye.", beceri="metin-davetiye eşleme")

# 11
Q("Yer bulma", "kolay", "resim",
  "Look at the pictures and read the invitation.\n\"Our class party will be outside this year. We'll play a football match on a real pitch with goals, and then we'll eat pizza there. See you!\"\n**Where will the party be?**",
  "III",
  [("I", "Balonlu salon içeride."), ("II", "Parkta kale ve saha yok."), ("I and III", "Parti dışarıda; salon olamaz.")],
  "'outside' + 'play football' → spor sahası.", "Dışarıda, futbol, çimen.", "III.",
  g=lambda n: gorsel(n, "ING8_E81RR_G11", [bant(3, 1, 0.13, ["I", "II", "III"])]), cizim="3 parti yeri.", beceri="davetiyeden yer çıkarma")

# 12
Q("Koparmalı davetiye", "orta", "resim",
  "Read Zeynep's invitation.\n**What should the guests do with the bottom part of the card?**",
  "Fill it in and give it back by Wednesday.",
  [("Bring it to the pool on Saturday.", "Alt bölüm çarşambaya kadar geri verilir."), ("Keep it and throw away the top part.", "Üst kısım parti bilgisi."),
   ("Write their phone number on the top part.", "Ad yazılacak yer alt bölümde.")],
  "Kesik çizginin altı LCV (yanıt) bölümüdür.", "'Return this part by Wednesday.'", "Doldurup çarşambaya kadar geri vermek.",
  g=lambda n: kart(n, "ING8_E81RR_G12", [(0.2, 0.35, 0.6, 0.22), (0.15, 0.77, 0.47, 0.14)],
                   [kutu(0.21, 0.24, 0.58, 0.07, "POOL PARTY!", kalin=True, maks=40)] +
                   satirlar(0.21, 0.36, 0.58, 0.2, ["Come and swim with Zeynep!", "Saturday, 1 p.m. – Aqua Club", "Bring a towel and a swimsuit."], maks=30) +
                   satirlar(0.16, 0.775, 0.46, 0.13, ["Name: ......................", "Return this part by Wednesday."], maks=26)),
  cizim="Koparmalı havuz partisi davetiyesi.", beceri="davetiye bölümleri", uzun=True)

# 13
Q("Tablo · davet", "zor", "resim",
  "Ece invited three friends to four events. The table shows their answers. (columns from left: Can, Elif, Emre; rows: party, football match, concert, picnic)\n**Who accepted only two invitations?**",
  "Emre",
  [("Can", "Can 3 daveti kabul etti."), ("Elif", "Elif 3 daveti kabul etti."), ("All of them", "Yalnız Emre 2.")],
  "Her sütundaki tikler sayılır.", "Can: ✓✗✓✓ = 3; Elif: ✓✓✗✓ = 3; Emre: ✗✓✗✓ = 2.", "Emre.",
  g=lambda n: gorsel(n, "ING8_E81RR_G13"), cizim="4 davet × 3 arkadaş tik/çarpı tablosu.", beceri="tablodan sayma")

# 14
Q("Gelen kutusu", "zor", "resim",
  "This is Ali's inbox. The blue rows are e-mails Ali hasn't read yet.\n**Which of the following is correct?**",
  "Ali hasn't opened the two invitation e-mails yet.",
  [("Defne is inviting Ali to a party.", "Defne teşekkür ediyor."), ("Can's e-mail is about a football match.", "Can'ınki proje hakkında."),
   ("Ali read Elif's e-mail on Monday.", "Elif'in e-postası okunmamış (mavi).")],
  "Konu satırı içeriği, renk okunma durumunu gösterir.", "Elif (pizza partisi) ve Emre (maç daveti) mavi = okunmamış.", "İki davet e-postası açılmamış.",
  g=lambda n: kart(n, "ING8_E81RR_G14", [(0.2, 0.17, 0.52, 0.16), (0.2, 0.36, 0.52, 0.17), (0.2, 0.57, 0.52, 0.16), (0.2, 0.77, 0.52, 0.16)],
                   sum([[kutu(0.2, y, 0.52, 0.07, a, kalin=True, maks=30), kutu(0.2, y + 0.07, 0.52, 0.07, b, maks=28), kutu(0.76, y + 0.02, 0.13, 0.06, t, maks=24)]
                        for y, a, b, t in [(0.18, "Elif", "Pizza party on Friday!", "Mon"), (0.37, "Emre", "Football match – join us?", "Tue"),
                                           (0.58, "Can", "Re: Science project", "Wed"), (0.78, "Defne", "Thanks for coming to my party!", "Thu")]], [])),
  cizim="4 iletili gelen kutusu.", beceri="e-posta kutusunu okuma", uzun=True)

# 15
Q("Grafikli", "orta", "grafik",
  "Ece's class got four invitations last month. The graph shows how many students said yes.\n(cake = birthday party, ball = football match, guitar = concert, chess = chess tournament)\n**Which of the following is correct?**",
  "More students accepted the chess tournament than the football match.",
  [("The concert was the most popular invitation.", "Konser en az kabul edilen (4)."), ("Nine students went to the football match.", "Maç 6."),
   ("Fewer students accepted the party than the chess tournament.", "Parti 9 > satranç 7.")],
  "Çubuklar karşılaştırılır.", "Parti 9, maç 6, konser 4, satranç 7.", "7 > 6.",
  g=lambda n: gorsel(n, "ING8_E81RR_G15", [kutu(x, y - 0.09, 0.11, 0.08, v, kalin=True, maks=44) for x, y, v in [(0.2, 0.15, "9"), (0.38, 0.35, "6"), (0.56, 0.48, "4"), (0.74, 0.28, "7")]]),
  cizim="Davetlere evet diyenler sütun grafiği.", beceri="grafik yorumlama", uzun=True)

# 16
Q("E-posta · neden", "orta", "metin",
  "\"Hi everyone! Ayşe's surprise party is on Friday at 8 p.m. Please arrive at 7:30 because Ayşe will come home at 8. Wear something blue – it's her favourite colour! – Zeynep\"\n**Why should the guests arrive at 7:30?**",
  "Because they must be there before Ayşe comes home.",
  [("Because the party finishes at 8.", "Parti 8'de başlıyor."), ("Because they need to buy something blue.", "Mavi giymek ayrı bir istek."),
   ("Because Ayşe wants to see them early.", "Ayşe partiyi bilmiyor (sürpriz).")],
  "Sürpriz partide konuklar evin sahibinden önce gelir.", "'arrive at 7:30 because Ayşe will come home at 8'", "Ayşe'den önce orada olmak için.", g=None, beceri="neden bulma", uzun=True)

# 17
Q("Davet türü", "kolay", "metin",
  "\"Dear Mr. and Mrs. Kaya, We are happy to invite you to the wedding of our daughter Selin and Burak on 5 June at 7 p.m. at Lale Garden.\"\n**What is this text?**",
  "a wedding invitation",
  [("a birthday card", "Doğum günü geçmiyor."), ("a thank-you note", "Teşekkür değil, davet."), ("a school announcement", "Okul değil, aile daveti.")],
  "Metin türü, amacından ve anahtar sözcüğünden (wedding, invite) anlaşılır.", "'invite you to the wedding'", "Düğün davetiyesi.", g=None, beceri="metin türü")

# 18
Q("Sözcük · RSVP", "kolay", "metin",
  "At the bottom of a party invitation: \"Please RSVP by 10 May.\"\n**What should the guests do?**",
  "Tell the host if they can come by 10 May.",
  [("Come to the party on 10 May.", "10 Mayıs yanıt son günü, parti günü değil."), ("Bring a present on 10 May.", "Hediye istenmiyor."),
   ("Send an invitation to the host.", "Davet eden ev sahibi.")],
  "RSVP = davete yanıt verme ricası.", "'RSVP by 10 May'", "10 Mayıs'a kadar gelip gelmeyeceğini bildirmek.", g=None, beceri="davetiye kalıbı")

# 19
Q("Okuma · olumsuz kök", "orta", "metin",
  "\"Our class trip to the zoo is on Friday. The bus leaves at 8 a.m. sharp. Students must bring a permission form signed by their parents. Lunch is not included, so bring your own food. Students must also pay 50 TL for the trip.\"\n**Which of the following do students NOT have to bring?**",
  "a camera",
  [("a signed permission form", "Zorunlu."), ("their own food", "Öğle yemeği dahil değil; getirilmeli."), ("50 TL", "Gezi ücreti.")],
  "Metinde açıkça istenenler ile istenmeyen ayırt edilir.", "İstenenler: izin formu, yiyecek, 50 TL.", "Fotoğraf makinesi istenmiyor.", kt="olumsuz", g=None, beceri="ayrıntı")

# 20
Q("İki davet · çıkarım", "zor", "metin",
  "Zeynep got two invitations for Friday.\nInvitation A: \"Movie night at Can's house. Starts at 8 p.m. Bring some snacks!\"\nInvitation B: \"Board game evening at Elif's house. 5–7 p.m.\"\n**Can Zeynep go to both events?**",
  "Yes, because the board games finish before the movie night starts.",
  [("No, because both events start at the same time.", "Biri 5'te, diğeri 8'de başlıyor."),
   ("No, because they are on different days.", "İkisi de cuma."), ("Yes, because both events are at Elif's house.", "Film gecesi Can'ın evinde.")],
  "İki davetin saat ve yerleri karşılaştırılır.", "B 5–7, A 8'de başlıyor.", "İkisine de gidebilir.", g=None, beceri="iki metni karşılaştırma", uzun=True)
