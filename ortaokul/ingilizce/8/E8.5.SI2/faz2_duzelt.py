# E8.5.SI2 · 2. aşama
from kart8 import *
from faz2 import sec, govde
B = "______"

T = {
 1: dict(kok="Can has just opened his first social media account, and he asks Defne for advice. The chat is on Defne's phone, and her answer is missing.\n\n**Which line completes the chat, according to Can's reply?**",
        g=lambda GD, n: telefon(GD, n, "Can", [("sol", "What's the best way to stay safe online?", "19:10"), ("sag", B, "19:11"), ("sol", "Good advice! Thanks.", "19:12")], avatar_ad="can", gen=0.94, W=850),
        cizim="Defne'nin telefonunda Can sohbeti; Defne'nin tavsiyesi boş.", uyaran="ekran"),
 2: dict(kok="Defne's little brother wants to download a game, so she calls Ali, who knows a lot about computers. Ali's answer is missing in the pictures.\n\n**Which is the best answer for Ali?**"),
 3: dict(kok="For a class debate, Elif and Kerem make a list of the good and bad sides of the Internet.\n\n**Which sentence on their list is about a DISADVANTAGE of the Internet?**"),
 4: dict(kok="The school counsellor made a graph of students with a social media account in each grade. In the meeting, the teacher asks:\n<i>Teacher:</i> How many 8th graders have an account?\n\n**Which answer is correct, according to the graph?**",
        g=lambda GD, n: cubuk(GD, n, "Students with a social media account (%)", ["5th grade", "6th grade", "7th grade", "8th grade"], [20, 35, 50, 70], 80, 10, y_adi="Students (%)", ikonlar=["i:akilli_telefon"] * 4, renk="mavi"),
        cizim="Başlıklı grafik (%): 5. sınıf 20, 6. 35, 7. 50, 8. 70.", uyaran="grafik"),
 5: dict(kok="Three friends wrote the devices they use to go online in a table (phone, computer, e-reader). Rows from top: Can, Elif, Emre.\n<i>Can:</i> Which devices does Elif use to go online?\n\n**Which answer is correct, according to the table?**"),
 6: dict(kok="When his little brother gets his first tablet, Yusuf gives him some tips about online safety:\nI. Use strong passwords with letters and numbers.\nII. Click on every link that a stranger sends you.\nIII. Tell an adult if a stranger sends you messages.\n\n**Which of Yusuf's tips are good?**"),
 7: dict(kok="During a library club meeting, Ece shares a fact she found on the computer.\n\n**What information does Ece give in the picture?**"),
 8: dict(kok="The IT teacher hangs a poster with some facts about the Internet on the classroom wall.\n\n**Which sentence is TRUE according to the poster?**",
        g=lambda GD, n: afis(GD, n, "INTERNET FACTS", [(None, "Users: more than 5 billion"), (None, "Average time online: 6 hours a day"), (None, "Most popular activity: watching videos"), (None, "Most people go online with: a phone")], renk="mor", ikonlar=["akilli_telefon"], kenar="pano", W=1100, H=800),
        cizim="BT sınıfı afişi: 5 milyardan fazla kullanıcı, günde 6 saat, en popüler video izlemek, çoğu telefonla.", uyaran="belge"),
 9: dict(kok="In an English speaking club, the students discuss online friendships:\n<i>Kerem:</i> I think online friends are as good as real friends.\n\n**Which response disagrees politely with Kerem?**"),
 10: dict(kok="Emre tells Zeynep about a new website by message. Zeynep's question is missing on her phone.\n\n**Which question should Zeynep ask, according to Emre's next message?**",
          g=lambda GD, n: telefon(GD, n, "Emre", [("sol", "I found a great website called 'Space Kids'.", "17:20"), ("sag", B, "17:21"), ("sol", "It's a science website. You can watch videos about planets.", "17:22")], avatar_ad="emre", gen=0.94, W=850),
          cizim="Zeynep'in telefonunda Emre sohbeti; Zeynep'in sorusu boş, Emre site türünü açıklıyor.", uyaran="ekran"),
 11: dict(kok="Ali writes to the advice page of a teen magazine:\n<i>Ali:</i> I always feel tired because I play online games until late at night. What should I do?\n\n**Which is the best advice for Ali?**"),
 12: dict(kok="Defne's class made a chart of the devices they use to go online (phone, computer, e-reader). In the lesson, the teacher asks:\n<i>Teacher:</i> Which device do most students use?\n\n**Which is Defne's answer, according to the chart?**"),
 13: dict(kok="Kerem is preparing a speech about the Internet, and he wants to start with his own opinion.\n\n**Which sentence gives an OPINION about the Internet?**"),
 14: dict(kok="At the school gate, Kerem hears some news, and he calls Elif, who is at home. Elif's answer is missing in the pictures.\n\n**Which is the best response from Elif?**"),
 15: dict(kok="In a class discussion about technology, Emre says:\n\"One great thing about the Internet is that you can talk to people in other countries, and it's free!\"\n\n**Which of pictures I–IV shows the advantage Emre talks about?**"),
 16: dict(kok="There is no Wi-Fi at home today, and Ali needs the Internet for his homework:\n<i>Ali:</i> Where can we use free Wi-Fi in our town?\n<i>Defne:</i> At the library. You just need your library card.\n\n**Which of pictures A–D shows where the free Wi-Fi is?**"),
 17: dict(kok="During lunch, Zeynep tells her friends about her new hobby:\n<i>Zeynep:</i> I use a free app to learn Spanish.\n\n**Which follow-up question asks for MORE information?**"),
 18: dict(kok="With her English exam next month, Zeynep asks her cousin for help while she is sitting at her computer.\n\n**What is Zeynep asking for in the picture?**"),
 19: dict(kok="Can and Elif are preparing a presentation about homework and the Internet:\n<i>Can:</i> Do you think we should use the Internet for homework?\n<i>Elif:</i> Yes, it helps us find information fast.\n<i>Can:</i> But some websites have wrong information.\n<i>Elif:</i> That's true. We should check more than one website.\n\n**Which sentence summarises the conversation?**"),
 20: dict(kok="Kerem read something strange online, and he sends it to Defne. The chat is on Defne's phone, and her reply is missing.\n\n**Which is the best reply from Defne?**",
          g=lambda GD, n: telefon(GD, n, "Kerem", [("sol", "I read on a website that eating chocolate every day makes you a genius!", "21:05"), ("sag", B, "21:06")], avatar_ad="kerem", gen=0.94, W=850),
          cizim="Defne'nin telefonunda Kerem'in şüpheli haberi; Defne'nin cevabı boş.", uyaran="ekran"),
}

O = {
 1: dict(kok="Your English teacher shows some Internet facts on the classroom screen. Your friend asks you questions about them.",
         g=lambda GD, n: ekran(GD, n, "INTERNET FACTS", [("Users", "more than 5 billion"), ("Time online", "6 hours a day"), ("Top activity", "watching videos")], tur="tahta", ikon_ad="bilgisayar", renk="#2F6B4F", W=1100, H=700),
         cizim="Sınıf tahtasında internet bilgileri: 5 milyardan fazla kullanıcı, günde 6 saat, en çok video.", uyaran="ekran"),
 2: dict(kok="Your class is preparing a wall poster called 'The Internet: Good or Bad?'. Write TWO advantages and TWO disadvantages of the Internet."),
 3: dict(kok="The school made a graph of how many hours students in four classes spend online every day. You are telling your teacher about it.",
         g=lambda GD, n: cubuk(GD, n, "Hours online every day", ["8A", "8B", "8C", "8D"], [4, 3, 1, 2], 5, 1, y_adi="Hours", ikonlar=["i:bilgisayar"] * 4, renk="turuncu"),
         cizim="Başlıklı grafik (saat): 8A 4, 8B 3, 8C 1, 8D 2.", uyaran="grafik"),
 4: dict(kok="Ali asks Zeynep about a popular website by message. Zeynep's answers are missing on her phone.",
         g=lambda GD, n: telefon(GD, n, "Ali", [("sol", "What's 'Math Planet'? Everyone is talking about it.", "16:30"), ("sag", B, "16:31"), ("sol", "Sounds great! Is it free?", "16:32"), ("sag", B, "16:33")], avatar_ad="ali", gen=0.94, W=850),
         cizim="Zeynep'in telefonunda Ali sohbeti; Zeynep'in iki cevabı boş.", uyaran="ekran"),
 5: dict(kok="Elif is doing her homework at the computer when her little brother comes in. He wants to start using the Internet, and Elif gives him information and advice."),
}
