# E8.1.SI1 · 20 soru metni (uret.py içinden exec edilir). Karakterler: Can (mor kapüşonlu, gözlüklü), Elif (sarı kazak), Defne (kırmızı ceket), Emre (çizgili tişört).
B4 = [(0.0, 0.02, 0.25, 0.17), (0.28, 0.2, 0.2, 0.17), (0.52, 0.02, 0.2, 0.17), (0.76, 0.2, 0.22, 0.17)]   # G11 balonları
GUN5 = [kutu(0.20 + i * 0.152, 0.075, 0.152, 0.1, g, kalin=True, maks=40) for i, g in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri"])]

# 1
Q("K8 Boşluk doldurma", "kolay", "resim",
  "Defne meets Emre in the street. Look at the picture.\n**Which of the following completes Defne's sentence?**",
  "Would you like to come with me?",
  [("Did you watch it last week?", "Geçmişe dönük soru; Emre'nin 'Sure, why not?' yanıtı bir davete verilir."),
   ("Can you buy me a ticket?", "Defne'nin elinde zaten iki bilet var; resimle çelişir."),
   ("Where did you buy them?", "Bilgi sorusu; 'Sure, why not?' bu soruya yanıt olamaz.")],
  "Davet cümlesine kabul yanıtı gelir; boşluk davetin kendisidir.", "Defne: 'I've got two tickets for the new film tonight. ______' Emre: 'Sure, why not? What time does it start?'",
  "Boşluğa davet kalıbı 'Would you like to come with me?' uyar.",
  g=lambda n: gorsel(n, "ING8_E81SI_G01", [balon(*B2[0], "I've got two tickets for the new film tonight. ______"), balon(*B2[1], "Sure, why not? What time does it start?")]),
  cizim="Sokakta iki bilet gösteren Defne ve Emre; iki balon.", beceri="davet cümlesini tamamlama")

# 2
Q("K2 En uygun yanıt", "orta", "resim",
  "Can is at Elif's house. He has just had dinner and he is full, but he is a little thirsty. Look at the picture.\n**What is the best reply for Can?**",
  "No, thank you. I'm full, but I'd love some juice.",
  [("Yes, please. It looks delicious.", "Kabul ediyor; Can'ın tok olduğu bilgisiyle çelişir."),
   ("Sorry, I can't come to your party.", "Davete ret kalıbı; ikram durumuna uymaz."),
   ("No, I don't. I'm not hungry.", "'Would you like…?' sorusuna 'No, I don't' ile yanıt verilmez (yapı hatası).")],
  "İkramı kibarca reddederken teşekkür edilir; susadığı için meyve suyunu kabul etmesi bağlama uyar.", "Annenin balonu: 'Would you like a piece of cake, Can?'; Can tok ama susamış.",
  "Hem pastayı kibarca reddeden hem meyve suyunu isteyen yanıt doğrudur.",
  g=lambda n: gorsel(n, "ING8_E81SI_G03", [balon(*B2[0], "Would you like a piece of cake, Can?"), balon(*B2[1], "?")]),
  cizim="Salonda Elif'in annesi Can'a pasta ikram ediyor.", beceri="ikramı uygun biçimde yanıtlama", uzun=True)

# 3
Q("K6 Eşleştirme", "kolay", "resim",
  "Look at the pictures I–IV and read the sentences. (In picture III, Can is late for class.)\na) Excuse me, where can I find books about animals?\nb) Thanks, I'd love to come!\nc) No, thanks. I don't eat pizza.\nd) I'm sorry I'm late, sir.\n**Which of the following matches the pictures and the sentences correctly?**",
  "I–b, II–c, III–d, IV–a",
  [("I–c, II–b, III–d, IV–a", "Tik (kabul) ile çarpı (ret) işaretlerini karıştırma."),
   ("I–b, II–c, III–a, IV–d", "Öğretmenle konuşan Can'ı bilgi soran, kütüphanedeki Elif'i özür dileyen sanma."),
   ("I–a, II–b, III–c, IV–d", "Cümleleri sırasıyla eşleme; resimdeki işaretlere bakmama.")],
  "Tik kabulü, çarpı reddi, öğretmen önündeki öğrenci özrü, kütüphanede gösterme bilgi istemeyi işaret eder.", "I: tik + mutlu yüz; II: çarpı + pizza; III: Can öğretmenin karşısında; IV: Elif kütüphanede rafları gösteriyor.",
  "Doğru eşleştirme: I–b, II–c, III–d, IV–a.",
  g=lambda n: gorsel(n, "ING8_E81SI_G04", [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]),
  cizim="4 panel: kabul, ikramı ret, özür, bilgi isteme.", beceri="ifadeyi işleviyle eşleme")

# 4
Q("K7 Sıralama", "orta", "resim",
  "Can and Elif are messaging. The first and the last messages are given. Put the lines a–d in the correct order.\na) Yes, I am. Why?\nb) How about 10 a.m.?\nc) I'd love to! What time?\nd) Would you like to go to the science museum with me?\n**Which of the following is the correct order?**",
  "a – d – c – b",
  [("d – a – b – c", "Önce davet edip sonra boş olup olmadığını sorma; 'Why?' yanıtı açıkta kalır."),
   ("a – c – d – b", "Davetten önce kabul; 'I'd love to' neyi kabul ettiği belli değil."),
   ("a – d – b – c", "Saat önerisi 'What time?' sorusundan önce geliyor.")],
  "Sohbet: uygunluk sorusu → yanıt → davet → kabul ve soru → saat önerisi → onay.", "İlk mesaj: 'Hi Elif! Are you free on Saturday?' Son mesaj: 'Perfect. See you then!'",
  "Doğru sıra a – d – c – b.",
  g=lambda n: sohbet_genis(n, "can", "elif", [("sol", "Hi Elif! Are you free on Saturday?"), ("sag", "......"), ("sol", "......"), ("sag", "......"), ("sol", "......"), ("sag", "Perfect. See you then!")]),
  cizim="Can–Elif mesaj ekranı; ilk ve son mesaj dolu, ortadaki dört boş.", beceri="davet diyaloğunu sıralama")

# 5
Q("K5 Çok sütunlu", "orta", "resim",
  "Emre is inviting Can and Defne to his birthday party on Friday evening. Both of them refuse. Look at their thought bubbles.\n**Which of the following shows their excuses correctly?**",
  "Can: \"I have a guitar lesson.\" / Defne: \"I have to finish my book.\"",
  [("Can: \"I have to finish my book.\" / Defne: \"I have a guitar lesson.\"", "Düşünce balonlarını karıştırma (gitar Can'ın, kitap Defne'nin)."),
   ("Can: \"I have a guitar lesson.\" / Defne: \"I'm going to the cinema.\"", "Defne'nin balonunda sinema değil kitap var."),
   ("Can: \"I have a football match.\" / Defne: \"I have to finish my book.\"", "Can'ın balonunda top değil gitar var.")],
  "Ret gerekçesi her kişinin düşünce balonundaki plandır.", "Can'ın balonunda gitar, Defne'ninkinde kitap var.",
  "Can gitar dersini, Defne kitabını bitirmeyi gerekçe gösterir.",
  g=lambda n: gorsel(n, "ING8_E81SI_G05"), cizim="Ortada davetiyeli Emre; Can (gitar) ve Defne (kitap) düşünce balonlu.", beceri="ret gerekçesini resimden çıkarma", uzun=True)

# 6
Q("K2 En uygun soru", "kolay", "resim",
  "Emre is at the grocery shop. Look at the picture.\n**Which question does Emre ask?**",
  "Excuse me, where can I find the biscuits?",
  [("How much are the biscuits?", "Satıcı fiyat değil yer söylüyor."),
   ("Would you like some biscuits?", "Bu bir ikram; müşteri satıcıya ikram etmez ve yanıt yer bildirir."),
   ("Do you like biscuits?", "Beğeni sorusu; yanıt 'Yes/No' olmalıydı.")],
  "Soru, yanıttaki bilgi türüne (yer) göre seçilir.", "Satıcının balonu: 'They're on the top shelf, next to the cereal.'",
  "Yer bildiren yanıta 'Where can I find…?' sorusu uyar.",
  g=lambda n: gorsel(n, "ING8_E81SI_G06", [balon(*B2[0], "?"), balon(*B2[1], "They're on the top shelf, next to the cereal.")]),
  cizim="Markette Emre rafı gösteriyor, satıcı tezgâhta.", beceri="basit bilgi sorma")

# 7
Q("K10 Uygunsuz yanıt", "kolay", "resim",
  "Defne has spilled her juice on Elif's notebook. Look at the picture.\n**Which of the following can NOT be Elif's reply?**",
  "Yes, please. I'd love some juice.",
  [("Don't worry. It was an accident.", "Özrü kabul eden uygun yanıt."),
   ("That's OK. I can dry it.", "Özrü kabul eden uygun yanıt."),
   ("Never mind. It's only a notebook.", "Özrü kabul eden uygun yanıt.")],
  "Özre verilen yanıt özrü kabul eder ya da durumu yumuşatır; ikram kabulü bu işleve uymaz.", "Defne: 'Oh no! I'm so sorry, Elif. I spilled my juice on your notebook.'",
  "'Yes, please. I'd love some juice.' bir ikramı kabul etme kalıbıdır, özre yanıt olamaz.", kt="olumsuz",
  g=lambda n: gorsel(n, "ING8_E81SI_G07", [balon(*B2[0], "Oh no! I'm so sorry, Elif. I spilled my juice on your notebook."), balon(*B2[1], "?")]),
  cizim="Sınıfta devrilmiş meyve suyu, ıslak defter; üzgün Elif.", beceri="özre uygun yanıt")

# 8
Q("K7 Panel sıralama", "kolay", "resim",
  "Look at the pictures I, II and III and read the sentences.\na) Sorry, Can. I'd love to, but I have an exam tomorrow.\nb) Would you like to play basketball this afternoon?\nc) Hmm... my maths exam is tomorrow.\n**Which sentences go with pictures I, II and III in order?**",
  "b – c – a",
  [("a – c – b", "Ret yanıtını davetten önceye koyma."),
   ("b – a – c", "Elif'in düşünmesi (II) ile yanıtı (III) yer değiştirmiş."),
   ("c – b – a", "Düşünce balonunu Can'ın mesajı sanma.")],
  "Panel I davet (telefon), II düşünme (kitaplar), III ret (çarpı).", "I: Can mesaj yazıyor; II: Elif'in balonunda sınav kitapları; III: Elif ve çarpı işareti.",
  "Doğru sıra b – c – a.",
  g=lambda n: gorsel(n, "ING8_E81SI_G08", [bant(3, 1, 0.13, ["I", "II", "III"])]),
  cizim="3 panel: davet mesajı → düşünme → ret.", beceri="olay sırasını diyalogla eşleme")

# 9
Q("Tip3k Karar", "zor", "resim",
  "The table shows Can's (top) and Defne's (bottom) plans for next week. An empty box means the person is free that day.\n**Defne:** Would you like to go to the cinema with me this week?\n**Can:** I'd love to. ______\n**Which of the following completes Can's answer?**",
  "How about Wednesday? We are both free then.",
  [("How about Tuesday? I'm free then.", "Salı Defne boş ama Can'ın futbolu var."),
   ("How about Friday? We are both free then.", "Cuma ikisinin de planı var."),
   ("How about Thursday? I can come after my lesson.", "Perşembe ikisi de dolu.")],
  "Ortak boş gün, iki satırda da boş olan sütundur.", "Pzt: gitar/resim; Salı: futbol/boş; Çarş: boş/boş; Perş: kitap/doğum günü; Cuma: pizza/fotoğraf.",
  "İkisinin de boş olduğu tek gün çarşamba.",
  g=lambda n: gorsel(n, "ING8_E81SI_G09", GUN5), cizim="Can ve Defne'nin 5 günlük ikonlu planı; yalnız çarşamba ikisi için boş.", beceri="tablodan uygun gün önerme", uzun=True)

# 10
Q("K9 Doğru/Yanlış dizisi", "kolay", "resim",
  "Look at the picture. Then read the sentences and decide if they are True (T) or False (F).\nI. Emre offers Elif something.\nII. Elif refuses the offer.\nIII. They are in a park.\n**Which of the following is correct?**",
  "T – F – T",
  [("T – T – T", "Tik işaretini ret sanma."),
   ("F – F – T", "Emre'nin teklif ettiğini gözden kaçırma."),
   ("T – F – F", "Bank, ağaçlar ve yolun parkı gösterdiğini görmeme.")],
  "Tik işareti kabulü gösterir; arka plan parktır.", "Emre: 'Would you like an ice cream, Elif?'; Elif'in yanında tik.",
  "I doğru, II yanlış (kabul etti), III doğru.",
  g=lambda n: gorsel(n, "ING8_E81SI_G10", [balon(*B2[0], "Would you like an ice cream, Elif?")]),
  cizim="Parkta Emre dondurma teklif ediyor; Elif tik ile kabul.", beceri="resim + teklif yanıtı yorumlama")

# 11
Q("K13 Görüş değerlendirme", "orta", "resim",
  "Look at the teacher's question and the answers of Can (glasses), Defne (red jacket) and Emre (striped T-shirt).\n**Which students refuse politely and give a reason?**",
  "Can and Defne",
  [("Only Emre", "Emre kabul ediyor, reddetmiyor."),
   ("Can and Emre", "Emre'nin 'Sure!' yanıtını ret sanma."),
   ("All of them", "Üç yanıtın işlevini ayırt etmeme.")],
  "Kibar ret: 'Sorry, I can't / I'd love to, but…' + gerekçe.", "Öğretmen yardım istiyor; Can (dişçi), Defne (annesi bekliyor) reddediyor, Emre kabul ediyor.",
  "Gerekçeli ret yapanlar Can ve Defne.",
  g=lambda n: gorsel(n, "ING8_E81SI_G11", [balon(*B4[0], "Who would like to help me with the class board after school?"),
                                         balon(*B4[1], "Sorry, I can't. I have a dentist appointment."),
                                         balon(*B4[2], "I'd love to, but my mum is waiting for me."), balon(*B4[3], "Sure! I'll be happy to help.")]),
  cizim="Sınıfta öğretmen ve üç öğrenci; dört balon.", beceri="yanıtların işlevini ayırt etme")

# 12
Q("Görsel seçenek", "orta", "resim",
  "**Elif:** Would you like to meet this weekend?\n**Emre:** Sure! Let's play football. I'll bring my ball.\n**Elif:** Hmm, I'm not good at football. Besides, I need to study for my exam. How about a quiet place with lots of books?\n**Emre:** OK, good idea!\n**Where will they meet?**",
  "the library",
  [("the beach", "Diyalogda deniz/sahil geçmiyor."),
   ("the park", "Sessiz ve kitaplı yer istendi."),
   ("the football pitch", "Emre'nin ilk önerisi; Elif reddetti.")],
  "Son karar, reddedilen öneri değil kabul edilen karşı öneridir.", "Elif futbolu reddedip 'a quiet place with lots of books' öneriyor; Emre kabul ediyor.",
  "Buluşma yeri kütüphane (D).",
  g=lambda n: gorsel(n, "ING8_E81SI_G12", [bant(4, 1, 0.13, ["A", "B", "C", "D"])]),
  cizim="4 panel: sahil, park, futbol sahası, kütüphane.", beceri="öneri-ret-karşı öneri izleme")

# 13
Q("K3 Olumsuz kök", "orta", "resim",
  "Emre invites Can to a football match on Sunday. But Can's grandma is visiting them that day. Look at the picture.\n**Which of the following can NOT be Can's reply to Emre?**",
  "Of course! I'll be at the stadium at 3 p.m.",
  [("Sorry, I can't. My grandma is visiting us.", "Gerekçeli ret; uygun."),
   ("I wish I could, but I have to stay with my grandma.", "Kibar ret; uygun."),
   ("Thanks for asking, but I'm with my family on Sunday.", "Teşekkür + ret; uygun.")],
  "Resimdeki üzgün yüz ve büyükanne, Can'ın maça gidemeyeceğini gösterir.", "Düşünce balonu: futbol topu + üzgün yüz; Can büyükannesiyle.",
  "Daveti kabul eden yanıt durumla çelişir.", kt="olumsuz",
  g=lambda n: gorsel(n, "ING8_E81SI_G13"), cizim="Can büyükannesiyle salonda; balonda top ve üzgün yüz.", beceri="duruma uygun ret")

# 14
Q("K2 En uygun özür", "kolay", "resim",
  "Elif has bumped into Emre and his books have fallen. Look at the picture.\n**What does Elif say?**",
  "I'm so sorry! Let me help you pick them up.",
  [("No problem. It wasn't my fault.", "Özür yerine sorumluluğu reddetme; 'No problem' özre verilen yanıttır."),
   ("Would you like to borrow my books?", "Teklif; özür işlevi yok."),
   ("Thanks a lot. You're very kind.", "Teşekkür; durumla ilgisiz.")],
  "Kazaya yol açan kişi özür diler ve yardım önerir.", "Emre: 'Hey! My books!'; yere düşen kitaplar, eğilen Elif.",
  "Özür + yardım teklifi doğru yanıttır.",
  g=lambda n: gorsel(n, "ING8_E81SI_G14", [balon(*B2[0], "?"), balon(*B2[1], "Hey! My books!")]), cizim="Okul önünde yere düşen kitaplar, eğilen Elif.", beceri="özür dileme")

# 15
Q("K1 Öncüllü", "zor", "resim",
  "Defne sent the same message to Can and Elif. Read her chat with Can and look at her chat with Elif in the picture.\n**Defne:** Can, would you like to come to my house to study?\n**Can:** Sorry, I can't. I'm visiting my uncle today.\n**Defne:** No problem. Maybe next time.\n\nI. Defne invited both friends to the same activity.\nII. Can accepted the invitation.\nIII. Elif asked about the time.\n**Which of the statements above are correct?**",
  "I and III",
  [("I only", "Elif'in 'What time?' sorusunu gözden kaçırma."),
   ("II and III", "Can'ın 'Sorry, I can't' yanıtını kabul sanma."),
   ("I, II and III", "Can'ın reddini görmeme.")],
  "İki sohbet karşılaştırılır: aynı davet, farklı yanıtlar.", "Can reddediyor (amcası); Elif 'Sure! What time?' diye soruyor.",
  "I ve III doğru, II yanlış.",
  g=lambda n: sohbet_genis(n, "defne", "elif", [("sol", "Elif, would you like to come to my house to study?"), ("sag", "Sure! What time?"), ("sol", "At 4 p.m. Is that OK?"), ("sag", "Yes, see you then!")]),
  cizim="Defne–Elif mesaj ekranı (4 mesaj).", beceri="iki sohbeti karşılaştırma")

# 16
Q("Grafikli", "orta", "grafik",
  "The graph shows how many of 10 invitations each friend accepted last month.\n**According to the graph, which of the following is correct?**",
  "Elif refused more invitations than she accepted.",
  [("Can accepted fewer invitations than Defne.", "Can 7, Defne 5; tersi doğru."),
   ("Emre refused three invitations.", "Emre 9 kabul etti, yalnız 1 reddetti."),
   ("Both Defne and Can refused half of the invitations.", "Defne 5 reddetti ama Can 3 reddetti.")],
  "Reddedilen = 10 − kabul edilen.", "Can 7, Elif 4, Emre 9, Defne 5 kabul.",
  "Elif 4 kabul, 6 ret: reddettiği daha fazla.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [7, 4, 9, 5], ["can_on_duz", "elif_on_duz", "emre_on_duz", "defne_on_duz"], 10, 10, adlar=["Can", "Elif", "Emre", "Defne"]),
  cizim="Dört arkadaşın kabul ettiği davet sayısı (0–10).", beceri="grafikten kabul/ret çıkarımı")

# 17
Q("Bağlam · uzun şıklı", "zor", "metin",
  "Can gets this message from Emre:\n\"Hi Can! Our class is planning a trip to the aquarium on Saturday. Would you like to join us? Please let me know by Thursday.\"\nCan really wants to go, but he must ask his parents first.\n**Which is the best reply for Can?**",
  "Thanks for asking! I'd love to come, but I need to ask my parents first. I'll tell you on Wednesday.",
  [("Thanks for asking! I'd love to come, but I need to ask my parents. I'll tell you on Friday.", "Cuma, perşembe olan son günden sonra."),
   ("Sorry, I can't come. My parents are very busy on Saturday.", "Can gitmek istiyor; kesin ret durumla çelişir."),
   ("Sure! I went to the aquarium with my parents last Saturday.", "Geçmiş olay anlatıyor; davete yanıt vermiyor.")],
  "Yanıt; isteği, koşulu (ebeveyn izni) ve son tarihi birlikte karşılamalı.", "Son gün perşembe; Can istekli ama izin almalı.",
  "Çarşamba haber veren ve izin şartını belirten yanıt doğrudur.", uzun=True, bag=True, g=None, beceri="koşullu kabul")

# 18
Q("K10 Eşleşme hatası", "orta", "metin",
  "**Which of the following question–answer pairs is NOT correct?**",
  "How about going skating? – Yes, I do. I love skating.",
  [("Would you like some tea? – No, thanks. I'm not thirsty.", "İkrama uygun ret."),
   ("Are you free tonight? – Yes, I am. Why?", "Yes/No sorusuna uygun yanıt."),
   ("Can I borrow your bike? – Sure, here you are.", "İzin isteğine uygun yanıt.")],
  "'How about…?' önerisine 'Yes, I do' ile değil 'That's a good idea / Sorry, I can't' ile yanıt verilir.", "Dört soru-yanıt çifti.",
  "Öneriye 'Yes, I do' yanıtı yapıca uymaz.", kt="olumsuz", g=None, beceri="soru-yanıt uyumu", uzun=True)

# 19
Q("Bağlam · çoklu boşluk", "zor", "metin",
  "**Defne:** Elif, I'm really sorry I missed your party yesterday.\n**Elif:** (1) ______ What happened?\n**Defne:** (2) ______\n**Elif:** Oh! I hope she is better now.\n**Defne:** (3) ______ Here's a small gift for you.\n**Which of the following completes the dialogue?**",
  "(1) That's OK. (2) My little sister was ill, so I stayed at home. (3) Yes, she is fine now.",
  [("(1) That's OK. (2) I went to the cinema with my friends. (3) Yes, she is fine now.", "(2) 'she' kimdir? Hasta biri olmalı; sinema gerekçesi sonraki satırla çelişir."),
   ("(1) Yes, please. (2) My little sister was ill, so I stayed at home. (3) Yes, she is fine now.", "(1) 'Yes, please' ikram kabulüdür, özre yanıt değil."),
   ("(1) That's OK. (2) My little sister was ill, so I stayed at home. (3) Sorry, I can't come.", "(3) Ret kalıbı; 'I hope she is better' dileğine yanıt değil.")],
  "Özür → kabul; gerekçe → iyi dilek; dileğe teşekkür/bilgi ile yanıt.", "Elif 'she' diyor: gerekçede bir kadın/kız hasta olmalı.",
  "Üç boşluk birlikte tutarlı olan seçenek doğrudur.", g=None, beceri="özür-gerekçe diyaloğu", uzun=True)

# 20
Q("Amaç bulma", "kolay", "metin",
  "**Mert:** Excuse me, could you tell me when the library closes today?\n**Why does Mert say this?**",
  "to ask for information",
  [("to accept an offer", "Kabul ifadesi yok."),
   ("to apologize for being late", "'Excuse me' burada dikkat çekme; özür değil."),
   ("to refuse an invitation", "Davet yok.")],
  "'Could you tell me…?' kibar bilgi isteme kalıbıdır.", "Kapanış saatini soruyor.",
  "Amaç bilgi istemek.", g=None, beceri="konuşmanın işlevini bulma")
