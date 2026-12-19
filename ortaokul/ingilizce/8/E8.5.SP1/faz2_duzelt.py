# E8.5.SP1 · 2. aşama
from kart8 import *
from faz2 import sec, govde
B = "______"

def iki(GD, n, bg, k1, k2, b1, b2, nesneler=()):
    return sahne(GD, n, bg=bg, W=1100, H=800, kisiler=[(k1, "on_duz", 0.12, 0.99, 0.5), (k2, "on_duz", 0.88, 0.99, 0.5)], nesneler=nesneler,
                 balonlar=[(0.02, 0.02, 0.6, 0.16, 0.12, 0.42, b1), (0.38, 0.22, 0.6, 0.16, 0.88, 0.42, b2)])

T = {
 1: dict(kok="It is the night before a big exam, and Can sends Elif a message. Elif's answer is missing on her phone.\n\n**Which line completes the chat, according to Can's last message?**",
        g=lambda GD, n: telefon(GD, n, "Can", [("sol", "Do you want to play an online game with me tonight?", "20:30"), ("sag", B, "20:31"), ("sol", "Oh, good luck with your exam!", "20:32")], avatar_ad="can", gen=0.94, W=850),
        cizim="Elif'in telefonunda Can'ın oyun daveti; Elif'in cevabı boş, Can 'sınavında bol şans'.", uyaran="ekran"),
 2: dict(kok="After school, Ali calls Defne to invite her to the cinema. Defne is free on Sunday, and she loves films. Her answer is missing in the pictures.\n\n**Which is Defne's answer in the phone call?**"),
 3: dict(kok="In an English lesson about invitations, the teacher writes four answers on the board and asks the students to find the excuse.\n\n**Which sentence is an EXCUSE?**"),
 4: dict(kok="Emre is at the computer when his mother calls him for dinner. Their words are in the speech bubbles.\n\n**What is Emre doing with his answer?**",
        g=lambda GD, n: iki(GD, n, "ap_salon", "anne", "emre", "Mum: Dinner is ready!", "Emre: Just a minute, Mum! I'm sending my homework to my teacher.", [("bilgisayar", 0.6, 0.97, 0.22)]),
        cizim="Salonda anne ve Emre, bilgisayar; anne 'yemek hazır', Emre 'bir dakika, ödevi gönderiyorum'.", uyaran="resim"),
 5: dict(kok="Zeynep keeps a graph of her free hours on her phone. Ali calls her:\n<i>Ali:</i> Do you want to go cycling on Monday?\n\n**Which is the best answer for Zeynep, according to the graph?**",
        g=lambda GD, n: cubuk(GD, n, "Zeynep's free hours this week", ["Mon", "Wed", "Fri", "Sat"], [0, 1, 3, 5], 6, 1, y_adi="Free hours", ikonlar=["i:bisiklet"] * 4, sayilar=True, renk="yesil"),
        cizim="Başlıklı grafik (boş saat): Pzt 0, Çrş 1, Cum 3, Cmt 5.", uyaran="grafik"),
 6: dict(kok="For younger students, Defne writes a guide called 'How to Say No Nicely' with four phrases:\nI. I'd love to, but I can't.\nII. No way!\nIII. Sorry, I'm busy that day.\nIV. That sounds great!\n\n**Which of them are POLITE ways to refuse an offer?**"),
 7: dict(kok="Kerem offers to help Ece with her school project by message, but Ece wants to do it herself. Her answer is missing.\n\n**Which line completes the chat between Kerem and Ece?**"),
 8: dict(kok="Elif finds this invitation in her school bag. She is visiting her grandmother in İzmir that weekend.\n\n**Which is the best reply to the invitation?**",
        g=lambda GD, n: davetiye(GD, n, "You're Invited!", ["Defne's Birthday Party", "When: Saturday, 7 p.m.", "Where: Defne's house", "Please reply by Thursday."], renk="turuncu", ikon_ad="hediye_kutusu"),
        cizim="Doğum günü davetiyesi: Defne, cumartesi 19.00, Defne'nin evi, perşembeye kadar cevap.", uyaran="belge"),
 9: dict(kok="Kerem's friends are planning a picnic, and he wants to say yes.\n\n**Which sentence ACCEPTS an offer?**"),
 10: dict(kok="Kerem is ordering pizza at home, and he calls Elif to ask if she wants some. Their phone call is in the pictures.\n\n**What does Elif do in the phone call?**"),
 11: dict(kok="At the start of the term, Yusuf invites his classmates to a club:\n<i>Yusuf:</i> Would you like to join our online chess club?\n\n**Which response is RUDE?**"),
 12: dict(kok="Three friends wrote their Saturday plans in a table. Defne doesn't know about it, so she asks:\n<i>Defne:</i> Elif, can you come to the park on Saturday?\n\n**Which is Elif's excuse, according to the table?**",
          g=lambda GD, n: tablo(GD, n, "Our plans for Saturday", ["", "football practice", "guitar lesson", "study for an exam"], [["Can", "OK", "X", "X"], ["Elif", "X", "OK", "X"], ["Emre", "X", "X", "OK"]], avatarlar=["can", "elif", "emre"], renk="kirmizi"),
          cizim="Adlı cumartesi planı tablosu: Can futbol, Elif gitar dersi, Emre sınav çalışması (L1/R2 tekrarından ayrıştı).", uyaran="tablo"),
 13: dict(kok="Two friends are planning a trip, but the lines of their conversation got mixed up:\nI. Oh, that's a pity. Maybe next weekend?\nII. Do you want to go to the zoo on Saturday?\nIII. Yes, next weekend is perfect!\nIV. I'd love to, but I'm going to my cousin's wedding.\n\n**Which is the correct order of the conversation?**"),
 14: dict(kok="Can loves chess. One evening, this message appears on his computer screen, and he wants to join.\n\n**Which reply to the message is best?**",
          g=lambda GD, n: sahne(GD, n, bg="ap_salon", W=1100, H=800, kisiler=[("can", "on_duz", 0.15, 0.99, 0.5)], nesneler=[("bilgisayar", 0.5, 0.97, 0.22)],
                                etiketler=[(0.3, 0.05, 0.66, 0.3, "Hi Can! Would you like to join our online chess club? We play every Friday at 6 p.m.", True)]),
          cizim="Salonda Can ve bilgisayar; ekran kutusunda satranç kulübü daveti.", uyaran="ekran"),
 15: dict(kok="Ali's class answered the question 'What do you do when you can't accept an invitation?', and the results are on a chart.\n\n**Which sentence is correct, according to the chart?**",
          g=lambda GD, n: pasta(GD, n, "When I can't accept an invitation, I …", ["make an excuse", "say 'No, thanks.'", "don't answer"], [60, 30, 10]),
          cizim="Başlıklı pasta: bahane %60, 'hayır teşekkürler' %30, cevap vermemek %10.", uyaran="grafik"),
 16: dict(kok="Ece invites Yusuf to her house, but he has other plans:\n<i>Ece:</i> Do you want to come to my house on Sunday?\n<i>Yusuf:</i> Thanks, but I can't. I have a football match.\n\n**Which of pictures A–D shows Yusuf's excuse?**"),
 17: dict(kok="Kerem has to get up early tomorrow for a school trip, but his friend Ali has another idea:\n<i>Ali:</i> Let's play video games until midnight tonight!\n\n**Which is the best answer for Kerem?**"),
 18: dict(kok="On a rainy morning, Emre gets a message from his grandfather. The chat is on Emre's phone.\n\n**What does Emre do in the chat?**",
          g=lambda GD, n: telefon(GD, n, "Grandpa", [("sol", "It's raining, Emre. Shall I drive you to school?", "07:20"), ("sag", "That's very kind of you, Grandpa! Thank you.", "07:21")], avatar_ad="dede", gen=0.94, W=850),
          cizim="Emre'nin telefonunda dede: 'okula bırakayım mı?' – Emre teşekkürle kabul ediyor (E8.4.SP1 tekrarından ayrıştı).", uyaran="ekran"),
 19: dict(kok="In a message to her friend, Ece wants to say she can't come to a party. She tries four sentences.\n\n**Which sentence makes a correct excuse?**"),
 20: dict(kok="Zeynep has a sore throat today, and Ali sends her a message. Her answer is missing on her phone.\n\n**Which line completes Zeynep's chat, according to Ali's last message?**",
          g=lambda GD, n: telefon(GD, n, "Ali", [("sol", "Would you like some ice cream?", "13:10"), ("sag", B, "13:11"), ("sol", "Oh, I hope you get better soon.", "13:12")], avatar_ad="ali", gen=0.94, W=850),
          cizim="Zeynep'in telefonunda Ali'nin dondurma teklifi; cevap boş, Ali 'geçmiş olsun' (#7 tekrarından ayrıştı).", uyaran="ekran"),
}

O = {
 1: dict(kok="Kerem gives you this invitation at school. You can't go because you have a piano concert on that day.",
         g=lambda GD, n: davetiye(GD, n, "PIZZA PARTY!", ["When: Saturday, 3 p.m.", "Where: Kerem's house", "Please come!"], renk="kirmizi", ikon_ad="pizza"),
         cizim="Pizza partisi davetiyesi: cumartesi 15.00, Kerem'in evi.", uyaran="belge"),
 2: dict(kok="People offer you different things during the day. Write a reply for each offer.\n1. \"Would you like some cake?\" (You accept.)\n2. \"Shall I carry your bag?\" (You refuse politely.)\n3. \"Do you want to watch a horror film?\" (You refuse with an excuse.)"),
 3: dict(kok="Can wrote how many hours he is busy on each day this week. His friend Elif invites him to the cinema.",
         g=lambda GD, n: cubuk(GD, n, "Can's busy hours this week", ["Mon", "Tue", "Wed", "Thu"], [3, 6, 4, 0], 7, 1, y_adi="Busy hours", ikonlar=["i:kitap_acik"] * 4, sayilar=True, renk="kirmizi"),
         cizim="Başlıklı grafik (meşgul saat): Pzt 3, Sal 6, Çrş 4, Per 0.", uyaran="grafik"),
 4: dict(kok="Defne invites Yusuf to go skating by message. Yusuf's lines are missing on his phone.",
         g=lambda GD, n: telefon(GD, n, "Defne", [("sol", "Do you want to go skating on Saturday?", "12:00"), ("sag", B, "12:02"), ("sol", "What about Sunday then?", "12:03"), ("sag", B, "12:04")], avatar_ad="defne", gen=0.94, W=850),
         cizim="Yusuf'un telefonunda Defne'nin iki teklifi; Yusuf'un satırları boş.", uyaran="ekran"),
 5: dict(kok="Ali is at the computer when his mother asks him to turn it off and help in the kitchen.",
         g=lambda GD, n: iki(GD, n, "ap_salon", "anne", "ali", "Mum: Ali, turn off the computer and help me in the kitchen, please!", "Ali: ______", [("bilgisayar", 0.6, 0.97, 0.22)]),
         cizim="Salonda anne ve Ali, bilgisayar; annenin çağrısı, Ali'nin balonu boş.", uyaran="resim"),
}
