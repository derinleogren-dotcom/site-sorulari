# E8.4.L1 · 2. aşama
from kart8 import *
from faz2 import sec, govde

G = lambda no: govde("E8.4.L1", "Test", no)
son = lambda no: G(no).split("\n")[-1]

T = {
 1: dict(kok="In the evening, Emre calls Zeynep's house, and her sister answers the phone. The two pictures show their conversation.\n\n**What does \"Hold on, please.\" mean in this phone call?**"),
 2: dict(kok="Hungry after school, Can calls a number from a pizza leaflet. The two pictures show the phone call.\n\n**What is the problem in Can's phone call?**"),
 3: dict(kok="In a lesson about phone language, Ms. Demir explains a new phrase:\n" + G(3) + "\n\n**Which word completes Ms. Demir's explanation?**"),
 4: dict(kok="After school, Ali calls Elif's house, and Elif's mother answers. The two pictures show the phone call.\n\n**What does Elif's mother offer to do in the phone call?**"),
 5: dict(kok="Four friends recorded how long they talk on the phone every day for a class survey. In a short recording, one of them says:\n" + son(5) + "\n\n**According to the graph, who is speaking?**",
         g=lambda GD, n: cubuk(GD, n, "How long do we talk on the phone every day?", ["Can", "Elif", "Emre", "Defne"], [10, 45, 30, 20], 50, 5, y_adi="Minutes", ikonlar=["can", "elif", "emre", "defne"], renk="mavi"),
         cizim="Başlıklı grafik (dk): Can 10, Elif 45, Emre 30, Defne 20.", uyaran="grafik"),
 6: dict(kok="A poster in the English classroom lists some useful phone phrases:\nI. Talk to you later.\nII. Hold the line, please.\nIII. Bye for now.\nIV. Who's calling, please?\n\n**Which of the phrases on the poster are used to END a phone call?**"),
 7: dict(kok="Defne is talking to her friend on the phone, but she has to stop quickly:\n" + G(7) + "\n\n**Which of the pictures A–D shows Defne's problem?**"),
 8: dict(kok="In the afternoon, Defne finally reaches Ali on the phone. The two pictures show the start of their call.\n\n**Why couldn't Defne reach Ali in the morning, according to the call?**"),
 9: dict(kok="While Mrs. Kaya was out, the phone rang, and Kerem's father wrote a message for her on a note.\n\n**Which of the following is TRUE according to the note?**",
         g=lambda GD, n: sayfa(GD, n, "PHONE MESSAGE", "To: Mrs. Kaya\nFrom: Ms. Arslan\nMessage: Please call me back before 5 p.m.\nNumber: 0532 456 78 90", tarih="Monday, 2:15 p.m.", tur="not", W=1000, kenar_ikon="akilli_telefon"),
         cizim="Telefon mesajı notu: Ms. Arslan'dan Mrs. Kaya'ya, 17.00'den önce geri ara.", uyaran="belge"),
 10: dict(kok="A phone call between Can and his grandfather in the village is about to end. The two pictures show what they say.\n\n**What does Can want in the phone call?**"),
 11: dict(kok="Mr. Yarar calls a company, and the secretary answers:\n" + G(11) + "\n\n**What does the secretary want to learn?**"),
 12: dict(kok="Ece's mum calls her while she is out, and Ece answers:\n" + G(12) + "\n\n**Which of the pictures A–D shows where Ece is?**"),
 13: dict(kok="Yusuf meets his friend at school and says:\n" + G(13) + "\n\n**What did Yusuf do yesterday?**"),
 14: dict(kok="In a podcast about families, Kerem talks about his grandma:\n" + G(14) + "\n\n**Which of the pictures I–IV shows how Kerem contacts his grandma?**"),
 15: dict(kok="Elif made a pie chart of how she contacts her friends, and she explains it in a class presentation:\n" + G(15) + "\n\n**Which slice of Elif's chart is for TEXT MESSAGES?**"),
 16: dict(kok="Defne calls Yusuf, but Emre answers Yusuf's phone in the library. The two pictures show their conversation.\nI. Defne wants to talk to Emre.\nII. Yusuf isn't available now.\nIII. Emre is going to take a message.\n\n**Which of the statements are correct according to the phone call?**"),
 17: dict(kok="On Saturday morning, Elif calls Can:\n" + G(17) + "\n\n**What will happen next?**"),
 18: dict(kok="Three friends recorded how they contacted others yesterday (✓ = yes, ✗ = no). In a short recording, one of them says:\n" + son(18) + "\n\n**According to the table, who is speaking?**",
          g=lambda GD, n: tablo(GD, n, "How did we contact people yesterday?", ["", "phone call", "text message", "e-mail"], [["Can", "OK", "OK", "OK"], ["Elif", "OK", "OK", "X"], ["Emre", "X", "OK", "OK"]], avatarlar=["can", "elif", "emre"], renk="mor"),
          cizim="Adlı tablo: Can üçü de; Elif arama+mesaj; Emre mesaj+e-posta.", uyaran="tablo"),
 19: dict(kok="When Ece calls her friend Zeynep's house, Zeynep's mother answers the phone.\n\n**What should Ece say first?**"),
 20: dict(kok="Zeynep is at the beach and calls Can at home. The two pictures show their call.\n\n**What is the problem in this phone call?**"),
}

O = {
 1: dict(kok="Can calls Elif's house, and Elif's mother answers. The two pictures show their conversation."),
 2: dict(kok="Defne finds a note from her mum on her desk when she comes home.",
         g=lambda GD, n: sayfa(GD, n, "PHONE MESSAGE", "To: Defne\nFrom: Mr. Toprak (basketball coach)\nMessage: Please call me back before 6 p.m. The match time has changed.", tarih="Wednesday, 3:40 p.m.", tur="not", W=1000, kenar_ikon="akilli_telefon"),
         cizim="Telefon mesajı notu: Mr. Toprak'tan Defne'ye, 18.00'den önce geri ara; maç saati değişti.", uyaran="belge"),
 3: dict(kok="Four friends counted their phone calls last week and made a graph, but one number is missing. In a short recording, Zeynep says:\n\"I made more calls than Ali but fewer calls than Defne.\"",
         g=lambda GD, n: cubuk(GD, n, "Our phone calls last week", ["Ali", "Zeynep", "Defne", "Emre"], [5, 8, 12, 15], 16, 2, y_adi="Calls", ikonlar=["ali", "zeynep", "defne", "emre"], renk="yesil"),
         cizim="Başlıklı grafik: Ali 5, Zeynep 8, Defne 12, Emre 15 (Zeynep çubuğu sayı yazmıyor).", uyaran="grafik"),
 4: dict(kok="Here is the situation: \"You call your friend Yusuf, but his sister answers. Yusuf is at football practice. You want him to bring your book to school tomorrow.\""),
 5: dict(kok="The pictures I–III are clues to three problems during a phone call: a low battery, a noisy place, or a wrong number (you wanted the pizza shop, but a house answers).",
         g=lambda GD, n: ikon_panel(GD, n, [(None, "pil", None, None), (None, "sepet", None, None), (None, "pizza", None, None)], etiketler=["I", "II", "III"]),
         cizim="I pil, II alışveriş sepeti (market), III pizza.", uyaran="şema"),
}
