# E8.1.SI1 · 2. aşama
from kart8 import *
from faz2 import sec
import os


def iki_sohbet(GD, n):
    t = "/tmp/i8_si1o2"; os.makedirs(t, exist_ok=True)
    a = telefon(t, "a.png", "Can", [("sag", "Can, would you like to come to my house to study?", "15:10"), ("sol", "Sorry, I can't. I'm visiting my uncle today.", "15:12"), ("sag", "No problem. Maybe next time!", "15:13")], avatar_ad="can", gen=0.94, W=800)
    b = telefon(t, "b.png", "Elif", [("sag", "Elif, would you like to come to my house to study?", "15:10"), ("sol", "Sure! What time?", "15:11"), ("sag", "At 4 p.m. Is that OK?", "15:11"), ("sol", "Yes, see you then!", "15:12")], avatar_ad="elif", gen=0.94, W=800)
    return birlestir(GD, n, [os.path.join(t, a), os.path.join(t, b)], sutun=2, etiketler=["Defne's chat with Can", "Defne's chat with Elif"])


T = {
 1: dict(kok="Defne meets Emre in the street on her way home. She has something in her hand, and Emre answers her happily.\n\n**Which of the following completes Defne's sentence in the speech bubble?**"),
 2: dict(kok="At Elif's house, Can has just had dinner and he is full, but he is a little thirsty. Elif's mother offers him something.\n\n**What is the best reply for Can in the empty speech bubble?**"),
 3: dict(kok="The pictures I–IV show four short moments from Can's week. In picture III, Can is late for class.\na) Excuse me, where can I find books about animals?\nb) Thanks, I'd love to come!\nc) No, thanks. I don't eat pizza.\nd) I'm sorry I'm late, sir.\n\n**Which matching of the pictures and the sentences is correct?**"),
 4: dict(kok="On Friday evening, Can messages Elif about the weekend. The first and the last messages are on the screen. The lines a–d are mixed up.\na) Yes, I am. Why?\nb) How about 10 a.m.?\nc) I'd love to! What time?\nd) Would you like to go to the science museum with me?\n\n**Which order of the lines completes the chat?**"),
 5: dict(kok="For his birthday party on Friday evening, Emre invites Can and Defne. Both of them refuse, and their thought bubbles show why.\n\n**Which of the following shows their excuses correctly?**"),
 6: dict(kok="At the grocery shop, Emre can't see what he needs. The shop assistant answers his question.\n\n**According to the shop assistant's answer, which question does Emre ask?**"),
 7: dict(kok="During break, Defne has spilled her juice on Elif's notebook, and she apologizes.\n\n**Which of the following can <u>NOT</u> be Elif's reply?**"),
 8: dict(kok="The pictures I, II and III show how Ali invited Can to play basketball yesterday.\na) Sorry, Can. I'd love to, but I have an exam tomorrow.\nb) Would you like to play basketball this afternoon?\nc) Hmm... my maths exam is tomorrow.\n\n**Which order of the sentences matches pictures I, II and III?**"),
 9: dict(kok="There is a new film at the cinema, and Can and Defne want to see it this week. The planner shows Can's (top) and Defne's (bottom) plans for the week; an empty box means the person is free that day.\n<i>Defne:</i> Would you like to go to the cinema with me this week?\n<i>Can:</i> I'd love to. ______\n\n**According to the planner, which of the following completes Can's answer?**"),
 10: dict(kok="Emre and Elif are walking in the park on a hot afternoon.\nI. Emre offers Elif something.\nII. Elif refuses the offer.\nIII. They are in a park.\n\n**Which of the following shows True (T) and False (F) for the sentences according to the picture?**"),
 11: dict(kok="In the classroom, Ms. Aydın asks for help, and three students answer her.\n\n**According to the speech bubbles, which students refuse politely and give a reason?**",
          g=lambda GD, n: sahne(GD, n, bg="ap_sinif", kisiler=[("ogrt_k", "on_duz", 0.13, 0.98, 0.7), ("can", "on_duz", 0.42, 0.98, 0.56), ("defne", "on_duz", 0.65, 0.98, 0.56), ("emre", "on_duz", 0.88, 0.98, 0.56)],
                                balonlar=[(0.01, 0.01, 0.3, 0.24, 0.12, 0.3, "Who would like to help me with the class board after school?"), (0.31, 0.27, 0.22, 0.17, 0.42, 0.45, "Sorry, I can't. I have a dentist appointment."),
                                          (0.4, 0.01, 0.3, 0.22, 0.64, 0.45, "I'd love to, but my mum is waiting for me."), (0.72, 0.23, 0.27, 0.17, 0.88, 0.45, "Sure! I'll be happy to help.")],
                                etiketler=[(0.36, 0.91, 0.12, 0.07, "Can", True), (0.59, 0.91, 0.12, 0.07, "Defne", True), (0.82, 0.91, 0.12, 0.07, "Emre", True)]),
          cizim="Sınıfta Ms. Aydın ve adlı üç öğrenci; okunur balonlarda iki gerekçeli ret, bir kabul.", uyaran="resim"),
 12: dict(kok="Elif and Emre are planning to meet at the weekend.\n<i>Elif:</i> Would you like to meet this weekend?\n<i>Emre:</i> Sure! Let's play football. I'll bring my ball.\n<i>Elif:</i> Hmm, I'm not good at football. Besides, I need to study for my exam. How about a quiet place with lots of books?\n<i>Emre:</i> OK, good idea!\n\n**Which of the places in the pictures will they meet at?**"),
 13: dict(kok="Emre invites Can to a football match on Sunday. But Can's grandma is visiting them that day, and Can is thinking about the match.\n\n**Which of the following can <u>NOT</u> be Can's reply to Emre?**"),
 14: dict(kok="In front of the school, Elif has bumped into Emre, and his books have fallen on the ground.\n\n**What does Elif most likely say in the empty speech bubble?**"),
 15: dict(kok="Defne sent the same message to Can and Elif. Her chat with Can went like this:\n<i>Defne:</i> Can, would you like to come to my house to study?\n<i>Can:</i> Sorry, I can't. I'm visiting my uncle today.\n<i>Defne:</i> No problem. Maybe next time.\nHer chat with Elif is on the screen.\nI. Defne invited both friends to the same activity.\nII. Can accepted the invitation.\nIII. Elif asked about the time.\n\n**Which of the statements are correct according to the two chats?**"),
 16: dict(kok="Each of four friends got 10 invitations last month. They made a graph of how many invitations each of them accepted.\n\n**According to the graph, which of the following is correct?**",
          g=lambda GD, n: cubuk(GD, n, "How many invitations did we accept? (10 each)", ["Can", "Elif", "Emre", "Defne"], [7, 4, 9, 5], 10, 1, y_adi="Accepted invitations", ikonlar=["can", "elif", "emre", "defne"]),
          cizim="Başlıklı, eksen adlı sütun grafiği (portre + ad): Can 7, Elif 4, Emre 9, Defne 5.", uyaran="grafik"),
 17: dict(kok="On Monday, Can gets this message from Emre:\n\"Hi Can! Our class is planning a trip to the aquarium on Saturday. Would you like to join us? Please let me know by Thursday.\"\nCan really wants to go, but he must ask his parents first.\n\n**Which is the best reply for Can to send?**"),
 18: dict(kok="Ms. Aydın wrote four short question–answer pairs on the board for a speaking activity. One of them has a mistake.\n\n**Which of the question–answer pairs on the board is <u>NOT</u> correct?**"),
 19: dict(kok="The day after Elif's birthday party, Defne calls her.\n<i>Defne:</i> Elif, I'm really sorry I missed your party yesterday.\n<i>Elif:</i> (1) ______ What happened?\n<i>Defne:</i> (2) ______\n<i>Elif:</i> Oh! I hope she is better now.\n<i>Defne:</i> (3) ______ Here's a small gift for you.\n\n**Which of the following completes the phone conversation?**"),
 20: dict(kok="Mert is at the information desk of the city library at 4 p.m. He says:\n\"Excuse me, could you tell me when the library closes today?\"\n\n**Why does Mert say this to the officer?**"),
}

O = {
 1: dict(kok="Defne is messaging Can about a trip to the zoo. Some of Can's messages are missing on the screen."),
 2: dict(kok="Defne sent the same invitation to Can and Elif. Both chats are on Defne's phone.",
         g=iki_sohbet, cizim="Yan yana iki sohbet ekranı: Defne–Can (ret, amca ziyareti), Defne–Elif (kabul, saat 4).", uyaran="belge"),
 3: dict(kok="Here are three everyday situations at school and with friends."),
 4: dict(kok="Four friends wrote down how many invitations they got this month and how many of them they accepted.",
         parts=[dict(beklenen="Elif. She refused 6 (10 − 4)."), dict(beklenen="Emre accepted more invitations than Defne. / Emre refused 3 invitations, but Defne refused only 1."), {}],
         g=lambda GD, n: tablo(GD, n, "Our invitations this month", ["", "Invitations we got", "Invitations we accepted"], [["Can", "8", "6"], ["Elif", "10", "4"], ["Emre", "12", "9"], ["Defne", "6", "5"]], avatarlar=["can", "elif", "emre", "defne"], ilk_gen=0.3, renk="yesil"),
         cizim="Tablo: alınan ve kabul edilen davet sayıları (Can 8/6, Elif 10/4, Emre 12/9, Defne 6/5).", uyaran="tablo"),
 5: dict(kok="Emre gives his classmates an invitation card for his birthday party."),
}
