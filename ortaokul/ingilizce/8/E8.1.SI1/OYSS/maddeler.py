# E8.1.SI1 · 5 OYSS maddesi. Her alt maddede TAM / KISMİ / SIFIR puan ölçütü.
G15K = [(0.19, 0.19, 0.19, 0.17), (0.145, 0.40, 0.2, 0.16), (0.19, 0.62, 0.19, 0.2),
        (0.65, 0.19, 0.2, 0.13), (0.61, 0.37, 0.2, 0.12), (0.65, 0.54, 0.2, 0.12), (0.61, 0.71, 0.2, 0.12)]

O("kolay", "resim", "Defne is messaging Can. Some of Can's messages are missing. Look at the chat.",
  [p("a", "Write message (1). Refuse the invitation politely.", "Sorry, I can't. / I'd love to, but I can't.", 2,
     "Kibar ret kalıbı (Sorry, I can't / I'd love to, but…) doğru: 2 puan.", "Ret anlaşılır ama kibarlık ifadesi yok (No. / I can't.): 1 puan.", "Kabul eder ya da ret anlaşılmaz: 0 puan."),
   p("b", "Write message (2). Give a reason for not coming.", "I have to visit my grandparents. / I have a lot of homework.", 3,
     "Anlamlı gerekçe, doğru cümle yapısı: 3 puan.", "Gerekçe anlaşılır, dil bilgisi hatası var: 2 puan; tek sözcük (homework): 1 puan.", "Gerekçe yok ya da ilgisiz: 0 puan."),
   p("c", "Write message (3). Suggest another day.", "How about Sunday? / Can we go next Saturday?", 2,
     "Başka gün öneren doğru kalıp: 2 puan.", "Gün var, kalıp eksik (Sunday?): 1 puan.", "Öneri yok: 0 puan.")],
  "Kibar ret = özür kalıbı + gerekçe + alternatif öneri.",
  g=lambda n: U.sohbet_genis(n, "defne", "can", [("sol", "Hi Can! Would you like to go to the zoo with me on Saturday?"), ("sag", "(1) ......"), ("sol", "Oh, why not?"),
                                                 ("sag", "(2) ......"), ("sol", "That's a pity."), ("sag", "(3) ......")]),
  cizim="Defne–Can mesaj ekranı; Can'ın üç mesajı boş.", beceri="ret + gerekçe + öneri yazma")

O("orta", "resim", "Look at Defne's two chats. Defne sent the same invitation to Can (left) and Elif (right).",
  [p("a", "Who accepted the invitation? Write the name and the words that show it.", "Elif. \"Sure! What time?\"", 2,
     "Doğru ad + kanıt ifade: 2 puan.", "Yalnız doğru ad: 1 puan.", "Yanlış ad: 0 puan."),
   p("b", "Why did Can refuse? Write one sentence.", "Because he is visiting his uncle.", 2,
     "Doğru gerekçe tam cümleyle: 2 puan.", "Gerekçe doğru, cümle eksik (uncle): 1 puan.", "Gerekçe yanlış: 0 puan."),
   p("c", "Imagine you are Elif. Write one more question to Defne about the invitation.", "Where is your house? / Should I bring my books? / What will we study?", 2,
     "Davetle ilgili, doğru kurulmuş soru: 2 puan.", "İlgili ama yapı hatalı soru: 1 puan.", "Soru değil ya da ilgisiz: 0 puan.")],
  "İki sohbetin karşılaştırılması: kabul/ret ifadesi ve basit bilgi sorusu.",
  g=lambda n: U.gorsel(n, "ING8_E81SI_G15", [kutu(*G15K[0], "Come to study at my house?", maks=34), kutu(*G15K[1], "Sorry! I'm visiting my uncle.", maks=34),
                                            kutu(*G15K[2], "OK, next time!", maks=34), kutu(*G15K[3], "Come to study at my house?", maks=30),
                                            kutu(*G15K[4], "Sure! What time?", maks=30), kutu(*G15K[5], "At 4 p.m.", maks=30), kutu(*G15K[6], "Great!", maks=30)]),
  cizim="İki telefon: Defne–Can (3 mesaj), Defne–Elif (4 mesaj).", beceri="sohbetten bilgi + soru yazma")

O("orta", "metin", "Read the situations.",
  [p("a", "Your friend offers you a sandwich, but you are not hungry. Write what you say.", "No, thank you. I'm not hungry.", 2,
     "Teşekkürlü kibar ret: 2 puan.", "Ret var, teşekkür yok: 1 puan.", "Kabul eder ya da ilgisiz: 0 puan."),
   p("b", "You broke your friend's pencil by mistake. Write an apology.", "I'm so sorry, I broke your pencil. I'll buy you a new one.", 3,
     "Özür + durum/telafi: 3 puan.", "Yalnız 'Sorry': 1 puan; özür + durum, hatalı yapı: 2 puan.", "Özür yok: 0 puan."),
   p("c", "You want to learn the time of the school concert. Write a question to your teacher.", "Excuse me, what time does the concert start?", 2,
     "Doğru wh- sorusu: 2 puan.", "Anlaşılır ama yapı hatalı (What time concert?): 1 puan.", "Soru yok: 0 puan.")],
  "Durumlara uygun işlev: ikramı reddetme, özür, bilgi sorma.", beceri="işleve uygun ifade üretme")

O("zor", "resim", "The graph shows how many invitations four friends accepted this month. Each friend got 10 invitations.",
  [p("a", "Who refused the most invitations? How many?", "Elif. She refused 6 (10 − 4).", 2,
     "Doğru ad + doğru sayı: 2 puan.", "Yalnız ad ya da yalnız sayı doğru: 1 puan.", "İkisi de yanlış: 0 puan."),
   p("b", "Write a sentence comparing Emre and Defne.", "Emre accepted more invitations than Defne. / Defne refused more invitations than Emre.", 2,
     "Grafiğe uygun karşılaştırma cümlesi: 2 puan.", "Doğru bilgi, karşılaştırma yapısı hatalı: 1 puan.", "Grafikle çelişen: 0 puan."),
   p("c", "Elif wants to accept more invitations next month. Write one piece of advice for her.", "You should say yes more often. / You can plan your homework earlier.", 2,
     "Uygun öneri, doğru yapı: 2 puan.", "Öneri anlaşılır, yapı hatalı: 1 puan.", "Öneri yok: 0 puan.")],
  "Reddedilen = 10 − kabul edilen; grafik verisiyle karşılaştırma.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [6, 4, 9, 5], ["can_on_duz", "elif_on_duz", "emre_on_duz", "defne_on_duz"], 10, 10, adlar=["Can", "Elif", "Emre", "Defne"]),
  cizim="Dört arkadaşın kabul ettiği davet sayısı.", beceri="grafikten çıkarım + öneri")

O("zor", "metin", "Read Emre's invitation card.",
  [p("a", "Write a reply to Emre. Accept the invitation and ask ONE question about the party.", "Thanks for the invitation, Emre! I'd love to come. Should I bring anything?", 4,
     "Teşekkür/kabul + davetle ilgili doğru soru: 4 puan.", "Kabul var, soru eksik ya da hatalı: 2 puan; yalnız 'Yes': 1 puan.", "Ret ya da ilgisiz: 0 puan."),
   p("b", "Your friend Can can't go. Write his short note to Emre: apologize and give a reason.", "Dear Emre, I'm sorry I can't come to your party. I'm going to my cousin's wedding that day. Have fun!", 4,
     "Özür + gerekçe + uygun kapanış: 4 puan.", "Özür + gerekçe, kapanış yok ya da dil hataları: 3 puan; yalnız özür: 1 puan.", "Özür ve gerekçe yok: 0 puan.")],
  "Davete yazılı yanıt: kabul + soru; ret + özür + gerekçe.",
  belge=dict(baslik="YOU'RE INVITED!", satirlar=["Come to my 14th birthday party!", "Day: Saturday, 12 October", "Time: 3–6 p.m.",
                                                  "Place: 25 Lale Street", "Please reply by Thursday. – Emre"]), beceri="davete yazılı yanıt")
