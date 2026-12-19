# E8.4.SI1 · 2. aşama
from kart8 import *
from faz2 import sec, govde

T = {
 1: dict(kok="On Saturday, Kerem calls Elif's house, but Elif is at her grandmother's. Elif's mother answers the phone, and her speech bubble is empty.\n\n**Which sentence completes the phone call in the pictures?**"),
 2: dict(kok="Defne calls Mr. Ak's office, but he is in a meeting. The secretary's answer is in the second picture, and Defne's question is missing.\n\n**Which question completes the phone call in the pictures?**"),
 3: dict(kok="Emre wants to go swimming early in the morning, so he phones the sports centre:\n<i>Emre:</i> Hello, is that Sports Centre?\n<i>Receptionist:</i> Yes. How can I help you?\n<i>Emre:</i> ______\n<i>Receptionist:</i> At 9 a.m. on weekdays.\n\n**Which question completes the conversation?**"),
 4: dict(kok="Ali is calling Zeynep from a noisy street next to a bus, and Zeynep can't hear him well. Ali's answer is missing in the pictures.\n\n**Which sentence should Ali say next?**"),
 5: dict(kok="Elif's phone shows how long she talked to her friends last week. On Friday, Can asks her: \"How long did you talk on the phone on Wednesday?\"\n\n**Which answer is correct according to the graph?**",
         g=lambda GD, n: cubuk(GD, n, "Elif's phone time last week", ["Mon", "Tue", "Wed", "Thu"], [30, 15, 45, 60], 70, 10, y_adi="Minutes", ikonlar=["i:akilli_telefon"] * 4, renk="mor"),
         cizim="Başlıklı grafik (dk): Mon 30, Tue 15, Wed 45, Thu 60.", uyaran="grafik"),
 6: dict(kok="Before calling a bookshop, Kerem writes some sentences on a piece of paper:\nI. What time do you close today?\nII. Do you have the new Harry Potter book?\nIII. Hold on, please.\nIV. How much is it?\n\n**Which of the sentences can Kerem ASK the shop assistant?**"),
 7: dict(kok="To ask about a film, Defne calls the cinema, and the cinema worker's answer is missing in the pictures.\n\n**Which answer of the cinema worker completes the phone call?**"),
 8: dict(kok="While Can was ordering a pizza by phone, his little brother wrote the call on a card, but one line is missing.\n\n**What does Can say in step 3 on the card?**",
         g=lambda GD, n: ekran(GD, n, "Can's call to Pizza Planet", [("1 · Can", "Hello. Is that Pizza Planet?"), ("2 · Waiter", "Yes. How can I help you?"), ("3 · Can", "______"), ("4 · Waiter", "Sure. What's your address?")],
                               tur="tahta", ikon_ad="pizza", renk="#B5562B", W=1100, H=760),
         cizim="Pizza siparişi kartı: 1 Can, 2 garson, 3 Can (boş), 4 garson 'adresiniz?'.", uyaran="belge"),
 9: dict(kok="Students in 8/B wrote question–answer cards for a phone role-play, but one card is wrong.\n\n**Which question and answer DON'T match?**"),
 10: dict(kok="On a Sunday morning, Can calls his grandfather in the village. Grandpa's answer is missing in the pictures.\n\n**What is Grandpa's best answer in the phone call?**"),
 11: dict(kok="On Monday at 10 a.m., Kerem wants to order a pizza. He looks at the information on the pizza shop's board and calls the number.\n\n**What will Kerem probably hear on the phone?**",
          g=lambda GD, n: afis(GD, n, "PIZZA PLANET", [(None, "Phone: 0216 444 55 66"), (None, "Open every day"), (None, "11 a.m. – 11 p.m.")], renk="koyu_turuncu", ikonlar=["pizza"], alt="Free delivery near the park!", W=1100, H=700),
          cizim="Pizza dükkânı panosu: her gün 11.00–23.00 açık.", uyaran="belge"),
 12: dict(kok="Elif is planning a party. She calls her friends and writes their answers in a table (✓ = can bring, ✗ = can't bring). Then she calls Can again:\n<i>Elif:</i> Can, can you bring a present and a cake?\n\n**What does Can answer, according to the table?**",
          g=lambda GD, n: tablo(GD, n, "Party plan · who can bring what?", ["", "a present", "a cake", "pizza"], [["Can", "OK", "X", "OK"], ["Emre", "X", "OK", "OK"], ["Defne", "OK", "OK", "X"]], avatarlar=["can", "emre", "defne"], renk="kirmizi"),
          cizim="Adlı parti tablosu: Can hediye+pizza; Emre kek+pizza; Defne hediye+kek.", uyaran="tablo"),
 13: dict(kok="Mrs. Ay wrote down a phone call at a clinic for an English lesson, but the lines got mixed up:\nI. Sure. Is 4 p.m. OK?\nII. Hello, Dr. Ay's clinic.\nIII. Yes, that's fine. Thank you.\nIV. Hi, I'd like to make an appointment for tomorrow.\n\n**Which is the correct order of the lines?**"),
 14: dict(kok="From the park, Ali calls Defne, who is studying in the library. Ali's question is missing in the pictures.\n\n**Which question completes the phone call?**"),
 15: dict(kok="Emre's class made a pie chart of why they make phone calls (boy = friends, book = homework, woman = family). His teacher calls him and asks: \"Why do most students in your class make phone calls?\"\n\n**Which answer is correct according to the chart?**"),
 16: dict(kok="Looking for a book, Zeynep phones the library, and the librarian's answer is missing in the pictures.\n\n**Which answer completes the phone call?**"),
 17: dict(kok="Ece calls Mr. Ateş's office because she wants to talk to him about a school project.\n\n**Which is the most polite way to ask?**"),
 18: dict(kok="Mrs. Arslan makes a phone call in the morning:\n\"Hello. I'd like to make an appointment with the doctor for my son. He has a terrible toothache.\"\n\n**Which of the places A–D is she calling?**"),
 19: dict(kok="Kerem has a piano lesson tomorrow, but Yusuf calls him with an invitation: \"Can you come to my house tomorrow? We can play computer games.\"\n\n**Which is the best answer for Kerem?**"),
 20: dict(kok="Emre and Can are talking on the phone, but Emre has to end the call. Can's answer is missing in the pictures.\n\n**Which sentence completes the phone call?**"),
}

O = {
 1: dict(kok="In the pictures, Defne calls Ali's house, and Ali's father answers. Ali is at the swimming pool."),
 2: dict(kok="You see a notice about a swimming course at the beach café. You want to join it, so you are going to call the sports centre.",
         g=lambda GD, n: afis(GD, n, "SWIMMING COURSE", [(None, "Starts: 5 July"), (None, "Days: Monday and Wednesday, 10 a.m."), (None, "Price: 500 liras"), (None, "Bring: swimsuit and towel")],
                              renk="lacivert", alt="Call: 0212 333 44 55", ikonlar=["havlu"], W=1100, H=820),
         cizim="Yüzme kursu duyurusu: 5 Temmuz, pzt-çrş 10.00, 500 TL, mayo-havlu, telefon.", uyaran="belge"),
 3: dict(kok="Your friend calls you and asks about your class survey. The graph shows how many students in your class like each kind of film.",
         g=lambda GD, n: cubuk(GD, n, "Our favourite kind of film", ["comedy", "animal", "drama", "sci-fi"], [12, 8, 6, 4], 14, 2, ikonlar=["i:kek", "i:aslan", "i:kitap_acik", "i:teleskop"], renk="turuncu"),
         cizim="Başlıklı grafik: comedy 12, animal 8, drama 6, sci-fi 4.", uyaran="grafik"),
 4: dict(kok="Your family wants to eat out on Saturday, and you are going to call a restaurant. Here is the information:\n- Day: Saturday\n- Time: 8 p.m.\n- People: 5\n- The restaurant is full at 8, but has a table at 9."),
 5: dict(kok="Elif calls Kerem from the park in the pictures, but he can't talk now because he is in the library."),
}
