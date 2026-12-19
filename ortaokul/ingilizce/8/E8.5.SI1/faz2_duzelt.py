# E8.5.SI1 · 2. aşama
from kart8 import *
from faz2 import sec, govde
B = "______"

def konus(GD, n, bg, kisi, metin, nesneler, h=0.2):
    return sahne(GD, n, bg=bg, W=1100, H=800, kisiler=[(kisi, "on_duz", 0.2, 0.99, 0.5)], nesneler=nesneler,
                 balonlar=[(0.02, 0.02, 0.96, h, 0.22, h + 0.16, metin)])

T = {
 1: dict(kok="Surprised that Elif is always online, Can sends her a question. The chat is on Elif's phone, and her answer is missing.\n\n**Which line completes the chat, according to Can's reaction?**",
        g=lambda GD, n: telefon(GD, n, "Can", [("sol", "How often do you go online, Elif?", "16:00"), ("sag", B, "16:01"), ("sol", "Wow, that's a lot!", "16:02")], avatar_ad="can", gen=0.94, W=850),
        cizim="Elif'in telefonunda Can sohbeti; Elif'in cevabı boş, Can 'Vay, çok fazla!' diyor.", uyaran="ekran"),
 2: dict(kok="Emre is writing an article about his classmates' online habits for the school newspaper, so he sends Defne a question. His question is missing on his phone.\n\n**Which question should Emre ask Defne?**",
        g=lambda GD, n: telefon(GD, n, "Defne", [("sag", B, "18:30"), ("sol", "I usually watch cooking videos. I love making cakes!", "18:33")], avatar_ad="defne", gen=0.94, W=850),
        cizim="Emre'nin telefonunda Defne sohbeti; Emre'nin sorusu boş, Defne yemek videoları izliyor.", uyaran="ekran"),
 3: dict(kok="During a class survey, Ali asks his friends a question:\n<i>Ali:</i> How long do you spend online every day?\n\n**Which answer is NOT suitable for Ali's question?**"),
 4: dict(kok="Kerem keeps a diary of his time online for a science project. His friend looks at the graph and asks:\n<i>Friend:</i> When do you spend the most time online?\n\n**Which is Kerem's answer, according to the graph?**",
        g=lambda GD, n: cubuk(GD, n, "Kerem's online diary", ["Monday", "Wednesday", "Friday", "Saturday"], [1, 2, 3, 4], 5, 1, y_adi="Hours", ikonlar=["i:saat_duvar"] * 4, renk="turuncu"),
        cizim="Başlıklı günlük grafiği (saat): Pzt 1, Çrş 2, Cum 3, Cmt 4 (W1 tekrarından ayrıştı).", uyaran="grafik"),
 5: dict(kok="The IT teacher made a table of three students' Internet habits. In the lesson, she asks:\n<i>Teacher:</i> Elif, do you play online games?\n\n**What does Elif say, according to the table?**",
        g=lambda GD, n: tablo(GD, n, "Our Internet habits", ["", "online games", "video calls", "e-books"], [["Can", "OK", "OK", "X"], ["Elif", "X", "X", "OK"], ["Emre", "OK", "X", "OK"]], avatarlar=["can", "elif", "emre"], renk="mavi"),
        cizim="Adlı tablo: Can oyun+görüntülü; Elif yalnız e-kitap; Emre oyun+e-kitap (R1/W1 tekrarından ayrıştı).", uyaran="tablo"),
 6: dict(kok="For her English project, Zeynep prepares a survey about Internet habits and writes some questions:\nI. How often do you go online?\nII. What do you usually do on the Internet?\nIII. What's your favourite colour?\nIV. How long do you spend online at weekends?\n\n**Which questions should Zeynep use in her survey?**"),
 7: dict(kok="A student from another class interviews Ali for a survey. Ali has already filled in a survey card.\n<i>Interviewer:</i> Do you shop online?\n\n**What does Ali answer, according to his survey card?**",
        g=lambda GD, n: sayfa(GD, n, "INTERNET HABITS SURVEY", "Name: Ali\nHours online a day: 2\nFavourite activity: video calls\nOnline shopping: never", tur="not", W=1000, kenar_ikon="kalem"),
        cizim="Ali'nin anket kartı: günde 2 saat, görüntülü arama, alışveriş asla.", uyaran="belge"),
 8: dict(kok="Zeynep's tablet shows a chart of what she does online. Can sees it and asks:\n<i>Can:</i> What do you mostly do online, Zeynep?\n\n**Which is Zeynep's answer, according to the chart?**",
        g=lambda GD, n: pasta(GD, n, "Zeynep's time online", ["reading e-books", "playing games", "chatting"], [60, 25, 15]),
        cizim="Başlıklı pasta: e-kitap %60, oyun %25, sohbet %15.", uyaran="grafik"),
 9: dict(kok="In a grammar lesson, the teacher writes four sentences about online habits on the board, but only one has the correct word order.\n\n**Which sentence is correct?**"),
 10: dict(kok="Defne is walking in the park when she calls Emre. Emre doesn't have any social media accounts.\n\n**Which answer fits Emre in the phone call in the pictures?**"),
 11: dict(kok="In a class discussion about screen time, the teacher asks Kerem a question:\n<i>Teacher:</i> Do you think you spend too much time online, Kerem?\n\n**Which answer gives an opinion AND a reason?**"),
 12: dict(kok="Elif and Can recorded their daily time online for a week, and the teacher shows their averages on a graph:\n<i>Teacher:</i> Who spends more time online?\n\n**Which is Can's correct answer, according to the graph?**",
          g=lambda GD, n: cubuk(GD, n, "Time online every day", ["Elif", "Can"], [4, 2], 5, 1, y_adi="Hours", ikonlar=["elif", "can"], renk="yesil"),
          cizim="Başlıklı grafik: Elif 4 saat, Can 2 saat.", uyaran="grafik"),
 13: dict(kok="Two students prepared a short interview about Internet habits, but the lines got mixed up:\nI. About an hour. I play games with my cousin.\nII. Do you go online every day?\nIII. Yes, I do. Every evening.\nIV. How long do you stay online?\n\n**Which is the correct order of the conversation?**"),
 14: dict(kok="For a project on older people and technology, a student visits Grandpa Hasan at home, and he talks about his Internet use.\n\n**How often does Grandpa Hasan use the Internet?**",
          g=lambda GD, n: konus(GD, n, "ap_salon", "dede", "Grandpa Hasan: I don't use the Internet much. I only check my e-mails on Sundays, once a week.", [("bilgisayar", 0.55, 0.97, 0.24)]),
          cizim="Salonda dede ve bilgisayar; balonda haftada bir e-posta.", uyaran="resim"),
 15: dict(kok="Yusuf drew his evening online routine for a class project. A friend asks him:\n<i>Friend:</i> What do you do online at 6 p.m.?\n\n**Which is Yusuf's answer, according to the routine chart?**",
          g=lambda GD, n: akis(GD, n, ["5 p.m. · homework", "6 p.m. · ?", "7 p.m. · chatting"], baslik="Yusuf's evening online", ikonlar=["kitap_acik", "kamera", "akilli_telefon"], renk="mavi", boy=34, W=1100),
          cizim="Akşam rutini akışı: 17.00 ödev, 18.00 ? (kamera), 19.00 sohbet.", uyaran="şema"),
 16: dict(kok="In the school's 'My Online Hobby' video, Ece says:\n\"I use the Internet to learn how to cook. I watch recipes and cook soup for my family at the weekend.\"\n\n**Which of pictures A–D shows Ece's online habit?**"),
 17: dict(kok="A journalist from a children's magazine interviews students at the school gate:\n<i>Interviewer:</i> Can you tell me about your Internet habits?\n\n**Which is the best answer to the journalist?**"),
 18: dict(kok="Ali asks Elif about her online habits by message. Her answer is missing on Elif's phone.\n\n**Which line completes the chat, according to Ali's last message?**",
          g=lambda GD, n: telefon(GD, n, "Ali", [("sol", "When do you usually go online?", "15:40"), ("sag", B, "15:41"), ("sol", "That's a good habit!", "15:42")], avatar_ad="ali", gen=0.94, W=850),
          cizim="Elif'in telefonunda Ali sohbeti; Elif'in cevabı boş, Ali 'iyi bir alışkanlık' diyor.", uyaran="ekran"),
 19: dict(kok="Kerem talks about his morning routine in an English speaking exam, but he makes a mistake:\n\"I am never go online before breakfast.\"\n\n**How should Kerem correct his sentence?**"),
 20: dict(kok="Can went online at 3 p.m. and stopped at 6 p.m. His mother calls him from the kitchen to ask about it.\n\n**What does Can answer in the pictures?**"),
}

O = {
 1: dict(kok="Defne filled in a survey card about her Internet habits. Imagine you are Defne. Answer the interviewer's questions.",
         g=lambda GD, n: sayfa(GD, n, "INTERNET HABITS SURVEY", "Name: Defne\nHow often: every day\nHours a day: 3\nFavourite activity: video calls\nOnline shopping: sometimes", tur="not", W=1000, kenar_ikon="kalem"),
         cizim="Defne'nin anket kartı: her gün, 3 saat, görüntülü arama, bazen alışveriş.", uyaran="belge"),
 2: dict(kok="Your school is making a report about students' Internet habits. Write answers about YOUR Internet habits."),
 3: dict(kok="Emre recorded his time online on different days and made a graph.",
         g=lambda GD, n: cubuk(GD, n, "Emre's time online", ["Mon", "Wed", "Fri", "Sat–Sun"], [1, 2, 1, 5], 6, 1, y_adi="Hours", ikonlar=["i:bilgisayar"] * 4, renk="mavi"),
         cizim="Başlıklı grafik (saat): Pzt 1, Çrş 2, Cum 1, Hafta sonu 5.", uyaran="grafik"),
 4: dict(kok="Kerem asks Elif three questions about her Internet habits by message. Elif's answers are missing on her phone.",
         g=lambda GD, n: telefon(GD, n, "Kerem", [("sol", "How often do you go online?", "20:00"), ("sag", B, "20:01"), ("sol", "How long do you stay online?", "20:02"), ("sag", B, "20:03"), ("sol", "What do you usually do?", "20:04"), ("sag", B, "20:05")], avatar_ad="kerem", gen=0.94, W=850),
         cizim="Elif'in telefonunda Kerem'in üç sorusu; cevaplar boş.", uyaran="ekran"),
 5: dict(kok="Grandpa Hasan has just started using the Internet, and he is sitting at his new computer in the living room."),
}
