# E8.4.L2 · 2. aşama
from kart8 import *
from faz2 import sec, govde

G = lambda no: govde("E8.4.L2", "Test", no)
GO = lambda no: govde("E8.4.L2", "OYSS", no)
dia = lambda s: "\n".join(x for x in s.split("\n") if x.startswith("<i>") or x.startswith("**") or x.startswith('"'))

T = {
 1: dict(kok="On Thursday evening, Elif calls Can from home. The two pictures show the beginning of their phone call.\n\n**Why is Elif calling Can?**"),
 2: dict(kok="Elif and Can continue their phone call about the film:\n" + G(2) + "\n\n**Which of the clocks A–D shows the time they will see the film?**"),
 3: dict(kok="Kerem phones his friend's house after dinner:\n" + G(3) + "\n\n**Who answered the phone?**"),
 4: dict(kok="Ali isn't feeling well, so he calls a clinic. The pictures show the call:\n" + G(4) + "\n\n**When will Ali see the doctor?**"),
 5: dict(kok="Emre's phone records how long he talked each day last week. At dinner, Emre and his mum talk about it:\n" + dia(G(5)) + "\n\n**According to the graph, on which day did Emre talk for the SHORTEST time?**",
         g=lambda GD, n: cubuk(GD, n, "Emre's phone time last week", ["Mon", "Tue", "Wed", "Thu"], [60, 20, 40, 30], 70, 10, y_adi="Minutes", ikonlar=["i:akilli_telefon"] * 4, renk="mavi"),
         cizim="Başlıklı grafik (dk): Mon 60, Tue 20, Wed 40, Thu 30.", uyaran="grafik"),
 6: dict(kok="The night before a school trip, Defne calls Zeynep:\n" + G(6) + "\n\n**Which of the statements are correct according to the phone call?**"),
 7: dict(kok="In the evening, Zeynep calls Defne because she has a problem with her homework. The two pictures show their call.\n\n**What will Defne do tomorrow?**"),
 8: dict(kok="Can wrote down a phone call for his English homework, but the lines got mixed up:\nI. Great! See you at four then.\nII. Hello, Can speaking.\nIII. Hi Can, it's Emre. Do you want to play football this afternoon?\nIV. Sure. What time?\n\n**Which is the correct order of the lines?**"),
 9: dict(kok="Kerem and Ali are making plans for the afternoon on the phone:\n" + G(9) + "\n\n**Which of the pictures A–D shows where they will meet?**"),
 10: dict(kok="Late at night, Emre calls Can's house, and Can's father answers. The two pictures show the call.\n\n**Why will Emre call again tomorrow?**"),
 11: dict(kok="A few days before her birthday, Elif calls her grandma:\n" + G(11) + "\n\n**Which sentence summarises the call best?**"),
 12: dict(kok="Can, Elif and Emre plan a picnic on the phone, and Can writes what each of them will bring in a table, but he makes a mistake.\n" + "\n".join(G(12).split("\n")[1:]) + "\n\n**Whose row in Can's table is WRONG?**",
          g=lambda GD, n: tablo(GD, n, "Picnic plan · who brings what?", ["", "football", "sandwiches", "fruit juice"], [["Can", "OK", "OK", "X"], ["Elif", "X", "OK", "OK"], ["Emre", "X", "OK", "OK"]], avatarlar=["can", "elif", "emre"], renk="yesil"),
          cizim="Adlı piknik tablosu: Elif satırında fazladan sandviç (hatalı).", uyaran="tablo"),
 13: dict(kok="The day after his birthday, Emre sends a voice message to his grandma, and the phone shows it as text. His birthday card from Grandma is next to the phone.\n\n**What did Grandma give Emre?**",
          g=lambda GD, n: telefon(GD, n, "Grandma", [("sag", "Thank you for the present, Grandma! The bike is great. I rode it to school today!", "08:15"), ("sol", "Happy birthday, Emre! I'm glad you like it. Be careful on the road!", "08:40")],
                                  avatar_ad="nine", not_=("Birthday card", "Dear Emre, happy 14th birthday! Love, Grandma"), W=1100),
          cizim="Emre–nine sesli mesaj yazısı: hediye bisiklet; yanında doğum günü kartı.", uyaran="ekran"),
 14: dict(kok="To speak to a manager, Defne phones an office:\n" + G(14) + "\n\n**What does the secretary mean?**"),
 15: dict(kok="Defne calls her friend to talk about tomorrow, and she shows her plan on a card:\n" + G(15) + "\n\n**What will Defne do SECOND?**",
          g=lambda GD, n: ikon_panel(GD, n, [(None, "dis", None, None), (None, "sepet", None, None), (None, "akilli_telefon", None, None)], etiketler=["1", "2", "3"]),
          cizim="Defne'nin yarınki planı: 1 diş, 2 sepet (alışveriş), 3 telefon.", uyaran="şema"),
 16: dict(kok="Coach Demir calls Kerem's house, and Kerem's brother writes a note for Kerem:\n" + G(16) + "\n\n**What is WRONG in the brother's note?**",
          g=lambda GD, n: sayfa(GD, n, "MESSAGE for Kerem", "From: Coach Demir\nMatch: Saturday, 10 a.m.\nBring: blue shirt", tarih="written by Barış", tur="not", W=1000, kenar_ikon="futbol_topu"),
          cizim="Kerem'e not: Coach Demir, maç cumartesi 10.00 (gün hatalı), mavi forma.", uyaran="belge"),
 17: dict(kok="Ece calls Yusuf right after school:\n" + G(17) + "\n\n**How does Ece feel?**"),
 18: dict(kok="On the morning of a big football match, Can and Emre talk on the phone:\n" + G(18) + "\n\n**Which of the pictures A–D shows how they will go to the stadium?**"),
 19: dict(kok="On Friday afternoon, Kerem calls Elif:\n" + G(19) + "\n\n**Why can't Elif go to the party?**"),
 20: dict(kok="Defne called her classmates and asked where they want to go on the class trip, and she made a pie chart of the results. Then she talks to the teacher:\n" + dia(G(20)) + "\n\n**According to the chart and the conversation, where will the class most probably go?**"),
}

O = {
 1: dict(kok="On Friday, Ali calls Defne. The two pictures show the start of their call:\n" + GO(1)),
 2: dict(kok="Kerem's music teacher calls his house, and Kerem's sister writes a note:\n" + GO(2),
         g=lambda GD, n: sayfa(GD, n, "MESSAGE for Kerem", "From: Mr. Arı (music teacher)\nLesson: tomorrow at 3 p.m.\nBring: football and notebook", tarih="written by Elif", tur="not", W=1000, kenar_ikon="gitar"),
         cizim="Hatalı not: ders 15.00 (14.00 olmalı), futbol topu (gitar olmalı).", uyaran="belge"),
 3: dict(kok="Zeynep called four friends to ask how many hours they study at the weekend and drew a graph, but one bar is wrong. Then she says:\n\"Can studies the most. Elif studies two hours less than Can. Emre and Defne study the same.\"",
         g=lambda GD, n: cubuk(GD, n, "Weekend study time", ["Can", "Elif", "Emre", "Defne"], [6, 4, 3, 5], 7, 1, y_adi="Hours", ikonlar=["can", "elif", "emre", "defne"], renk="mor"),
         cizim="Başlıklı grafik (saat): Can 6, Elif 4, Emre 3, Defne 5 (hatalı; 3 olmalı).", uyaran="grafik"),
 4: dict(kok="Mrs. Kaya calls a restaurant to book a table:\n" + GO(4)),
 5: dict(kok="In the picture, Emre is calling his friend Can, and Can's father answers. Can is at the swimming pool."),
}
