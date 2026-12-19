# E8.1.SP1 · 2. aşama
from kart8 import *
from faz2 import sec

T = {
 1: dict(kok="On Saturday, Elif asks Defne: \"Why didn't you go to the park?\" Pictures I and II show Defne's Saturday.\n\n**According to the pictures, what does Defne say?**"),
 2: dict(kok="Four students were late for school this morning, and each of them gave Mr. Demir an explanation. The pictures I–IV show what happened to them.\na) The traffic lights were red for a long time, so I waited.\nb) I'm sorry. I overslept because my alarm didn't ring.\nc) I missed the bus, so I walked to school.\nd) I had to help my grandma with her shopping.\n\n**Which matching of the pictures and the explanations is correct?**"),
 3: dict(kok="In the classroom, the teacher asks Emre: \"Why didn't you do your homework, Emre?\" Emre's thought bubble shows what happened yesterday.\n\n**What is Emre's best answer?**"),
 4: dict(kok="Some classmates couldn't come to Elif's party. Elif asked them why and made a graph of their reasons.\nI. Fifteen students couldn't come to the party.\nII. The most common reason was studying for an exam.\nIII. More students had a football match than visited their families.\n\n**Which of the statements are correct according to the graph?**",
         g=lambda GD, n: cubuk(GD, n, "Why couldn't you come to Elif's party?", ["studying for an exam", "visiting family", "a football match", "being ill"], [6, 4, 3, 2], 7, 1, ikonlar=["i:kitap_yigini", "i:nine_on_duz", "i:futbol_topu", "i:termometre"]),
         cizim="Başlıklı sütun grafiği, yazılı kategoriler: exam 6, family 4, match 3, ill 2.", uyaran="grafik"),
 5: dict(kok="Can and Defne joined the school talent show last week. The pictures I–IV tell their story.\na) Thank you, everyone!\nb) Defne, would you like to join the talent show with me?\nc) Look! There's a talent show at school next week.\nd) Hello, everyone! We are Can and Defne, and we are going to sing a song.\n\n**Which order of the sentences matches pictures I, II, III and IV?**"),
 6: dict(kok="In the evening, Elif and Emre are messaging. One of Emre's messages is missing. Emre's note for tonight is next to the phone.\n\n**Which of the following completes Emre's missing message?**",
         g=lambda GD, n: telefon(GD, n, "Elif", [("sol", "Are you coming to the cinema tonight?", "18:01"), ("sag", "I'm afraid not.", "18:03"), ("sol", "Why? What happened?", "18:03"), ("sag", "______", "18:05"), ("sol", "Oh no! I hope he gets well soon.", "18:06")], avatar_ad="elif", saat="18:06",
                                 not_=("Tonight", "7 p.m.: visit Grandpa at the hospital with Mum and Dad\nTake him his favourite book")),
         cizim="Elif–Emre sohbeti (boş mesaj) ve Emre'nin 'Tonight' notu: hastanede dede ziyareti.", uyaran="belge"),
 7: dict(kok="Emre asks Defne: \"Can you come to the cinema with me on Tuesday?\" Defne checks her plan for next week.\n\n**According to Defne's plan, which is the best answer for her?**",
         g=lambda GD, n: tablo(GD, n, "Defne's plan · next week", ["Day", "After school"], [["Monday", "guitar lesson"], ["Tuesday", "photography club"], ["Wednesday", "—"], ["Thursday", "reading club"], ["Friday", "pizza night with family"], ["Sunday", "visit Grandma"]], ilk_gen=0.32, renk="kirmizi"),
         cizim="Defne'nin haftalık planı (gün + etkinlik); çarşamba boş.", uyaran="tablo"),
 8: dict(kok="Elif goes to Can's house to study together. Can's mother opens the door and answers Elif's question.\n\n**According to Can's mother's answer, what does Elif ask?**"),
 9: dict(kok="Emre (left) and Can (right) can't come to Defne's picnic on Saturday. Their thought bubbles show why. Four classmates comment on the picture.\n<i>Elif:</i> Emre has a football match.\n<i>Ali:</i> Can is going to the football match with Emre.\n<i>Kerem:</i> Can has to study for an exam.\n<i>Ece:</i> Both boys are visiting their families.\n\n**Whose comments about the picture are correct?**"),
 10: dict(kok="Yesterday Can shouted at Elif and Emre. Today he says to them: \"I'm sorry I shouted at you. I was angry because I failed my maths test.\" Pictures I and II show the two days.\nI. In picture I, Can is alone and sad.\nII. Can explains why he was angry.\nIII. In picture II, his friends don't accept his apology.\n\n**Which of the following shows True (T) and False (F) for the sentences in order?**"),
 11: dict(kok="Elif calls Defne: \"Would you like to go shopping with me now?\" The picture shows what Defne is doing at that moment.\n\n**According to the picture, what explanation does Defne give?**"),
 12: dict(kok="Emre asks Can about yesterday.\n<i>Emre:</i> Why weren't you at school yesterday, Can?\n<i>Can:</i> I felt very ill and had a high fever, so my mum took me to see someone. Now I feel better.\n\n**Which of the people A–D did Can see?**"),
 13: dict(kok="Elif is giving a short talk at school assembly. Her slide is on the screen behind her.\n\n**Which sentence on Elif's slide does <u>NOT</u> fit her talk?**",
          g=lambda GD, n: ekran(GD, n, "Why I love our school library", [("(I)", "Today I want to tell you why I love our school library."), ("(II)", "First, it is very quiet, so I can study there."), ("(III)", "My brother plays football every weekend."), ("(IV)", "Also, it has a lot of interesting books because our teachers buy new ones every month.")], tur="tahta", ikon_ad="kitap_yigini", renk="#4E8A45"),
          cizim="Akıllı tahtada Elif'in sunum slaytı: (I)–(IV) cümleleri.", uyaran="belge"),
 14: dict(kok="Ece invited her friends to the science fair on Saturday. She wrote their answers and notes in a table.\nI. Two friends accepted Ece's invitation.\nII. Emre refused because he is visiting his grandma.\nIII. Can is going to bring a present to the fair.\n\n**Which of the statements are correct according to the table?**",
          g=lambda GD, n: tablo(GD, n, "Science fair on Saturday · Who is coming?", ["Name", "Note", "Answer"], [["Can", "I have to study for my exam.", "X"], ["Elif", "I'll bring my camera!", "OK"], ["Emre", "I'm visiting my grandma.", "X"], ["Defne", "I'll bring a small present for you.", "OK"]], avatarlar=["can", "elif", "emre", "defne"], ilk_gen=0.26, boy=36),
          cizim="Tablo: ad (portre), yazılı not, kabul/ret rozeti.", uyaran="tablo"),
 15: dict(kok="Defne and Emre are talking about Emre's future job at break.\n<i>Defne:</i> ______\n<i>Emre:</i> Because I want to be a vet in the future.\n\n**Which question does Defne ask?**"),
 16: dict(kok="Emre wants to join the swimming course at the sports centre. Before he signs up, he wants to learn the days of the course and its price.\n\n**Which questions should he ask at the sports centre?**"),
 17: dict(kok="Can tells his teacher why he missed school yesterday:\n\"I didn't go to school yesterday (1) ______ I had a fever, (2) ______ I stayed in bed all day.\"\n\n**Which of the following completes Can's explanation?**"),
 18: dict(kok="Ece invited Can to a camping trip at the weekend, and Can answered her by e-mail.\n\n**Which of the following is <u>NOT</u> one of the reasons in Can's e-mail?**",
          g=lambda GD, n: eposta(GD, n, "Can Yılmaz", "Ece Demir", "Re: Camping trip", "Hi Ece,\nThanks for inviting me to your camping trip. I'm really sorry, but I can't come. First, my cousins are visiting us this weekend. Also, I have a big science project, and I need to finish it by Monday. My parents also think the weather will be too cold for camping. I hope you have a great time!\nCan", tarih="Thu, 9 Oct", avatar_ad="can"),
          cizim="Can'ın Ece'ye e-postası: üç gerekçe (kuzenler, proje, soğuk hava).", uyaran="belge"),
 19: dict(kok="In an English lesson, Ms. Aydın writes four sentences on the board and asks the students to find the explanation.\n\n**Which of the sentences on the board gives an explanation?**"),
 20: dict(kok="On Thursday evening, Elif talks to her mum about a party.\n<i>Elif:</i> Mum, can I go to Defne's party tonight?\n<i>Mum:</i> But you have an English exam tomorrow.\n<i>Elif:</i> I know, but I studied all week.\n<i>Mum:</i> OK, but come home before 9 p.m., please.\n<i>Elif:</i> Actually, I'll stay at home. I want to sleep early before the exam.\n\n**Why does Elif decide not to go to the party?**"),
}

O = {
 1: dict(kok="Elif is late for the English club. Her teacher sends her a message, and two of Elif's answers are missing on the screen."),
 2: dict(kok="Elif's class answered a survey: \"Why do you sometimes say no to invitations?\" Elif made a graph of the answers.",
         g=lambda GD, n: cubuk(GD, n, "Why do you sometimes say no to invitations?", ["homework", "visiting family", "sports practice", "illness"], [9, 3, 5, 2], 10, 1, ikonlar=["i:kitap_acik", "i:nine_on_duz", "i:top", "i:termometre"]),
         cizim="Başlıklı sütun grafiği: homework 9, family 3, sports 5, illness 2.", uyaran="grafik"),
 3: dict(kok="You didn't go on the school trip yesterday. Today your friend asks you: \"Why weren't you at the school trip yesterday?\""),
 4: dict(kok="Can wants to join the school chess club, and he is messaging the club leader, Defne. Some of Can's questions are missing."),
 5: dict(kok="Emre missed the football training on Tuesday, and he writes a note to his teacher:\n\"Dear Mr. Demir, I couldn't come to the football training on Tuesday. ______ I will be there next week. Emre\""),
}
