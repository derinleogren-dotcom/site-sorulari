"""E7.1.SI1 · faz2"""
from f2kit import *


def _pn(poz, nes=(), zemin=P["ahsap"]):
    def fn(x, y, w, h):
        o = [rect(x, y + h * 0.8, w, h * 0.2, zemin, sw=0.01)]
        for n, dx, hh in nes: o.append(K.nesne(n, x + w * dx, y + h * 0.9, h=h * hh))
        o.append(K.parca(poz, x + w * 0.45, y + h * 0.95, yukseklik=h * 0.8))
        return "".join(o)
    return fn


S = {
1: dict(kok="On a rainy Sunday, Ali and Zeynep are looking at an old photo album. Ali points at a man in one of the photos and asks a question.\n\n**Which of the following completes Zeynep's answer in the speech bubble?**"),
2: dict(kok="Elif and Emre are texting about Emre's new piano teacher. One of Elif's messages is missing.\n\n**Which question does Elif ask in the chat?**"),
3: dict(kok="Ali's new friend Kerem is visiting him on a family day. Kerem looks at the six people and asks: <i>\"Which one is your grandma?\"</i>\n\n**What can Ali say about the people in the picture?**"),
4: dict(kok="A new student asks Defne about the adults at their school. Defne shows her the staff board next to the school entrance.\n\nI. The English teacher has got a beard.\nII. Ms Arslan has got long blond hair.\nIII. The caretaker is helpful.\nIV. The school doctor is strict.\n\n**According to the staff board, which statements are correct?**",
       secenekler=["I and III", "I and II", "II and IV", "I, III and IV"], cevap="A",
       ilke="Panodaki portreler dış görünüşü, kart satırları görevi ve kişiliği verir; ikisi birlikte okunur.",
       veri="Mr Kaya (English teacher) sakallı, patient; Ms Arslan kısa siyah saçlı, strict but fair; Dr Selin calm; Mr Hasan (caretaker) helpful.",
       sonuc="I ve III doğru; II (saç kısa ve siyah) ve IV (doktor sakin) yanlış. Cevap A.",
       celdiriciler={"B": "Ms Arslan'ın saçı kısa ve siyahtır.", "C": "Doktor 'calm' olarak verilmiştir; II de yanlıştır.", "D": "IV yanlıştır; 'strict' olan Ms Arslan'dır."},
       tip="Öncüllü · pano okuma", zorluk="zor", uyaran="kart",
       gorsel=lambda y: kartlar(y, [dict(ad="Mr Kaya", ikon="ogrt_e", satirlar=[("Job", "English teacher"), ("He is", "patient")]),
                                    dict(ad="Ms Arslan", ikon="ogrt_k", satirlar=[("Job", "Maths teacher"), ("She is", "strict but fair")]),
                                    dict(ad="Dr Selin", ikon="doktor", satirlar=[("Job", "school doctor"), ("She is", "calm")]),
                                    dict(ad="Mr Hasan", ikon="hizmetli", satirlar=[("Job", "caretaker"), ("He is", "helpful")])],
                                baslik="Meet our school staff!")),
5: dict(kok="Before the school photo, the photographer puts the students in a line. Elif wants to check something with Ali.\n\n**Elif:** Is Can taller than you?\n**Ali:** ______\n\n**Which answer is correct according to the picture?**"),
6: dict(kok="Defne is preparing a presentation about her classmates' personalities, and she uses four pictures.\n\n**Which sentence matches picture II in Defne's presentation?**"),
7: dict(kok="At a family wedding, Elif stands next to her little brother Kerem for a photo, and she talks about him to her friend.\n\n**Which sentence can Elif NOT say about the photo?**"),
8: dict(kok="During group work, Mr Kaya asks: <i>\"Who is the most hard-working student in your group?\"</i> The students answer in the speech bubbles.\n\n**Which student gives a reason for the answer?**"),
9: dict(kok="Zeynep is meeting her grandpa at the bus station with her friend. She tells her friend: <i>\"My grandpa is old. He wears a cap and he has got a white moustache.\"</i>\n\n**Which of the people A–D is Zeynep's grandpa?**"),
10: dict(kok="Zeynep and Ali are playing a guessing game with a family chart.\n\n**Zeynep:** He has got a moustache, but he doesn't have grey hair.\n**Ali:** ______\n\n**Which answer is correct according to the chart?**"),
11: dict(kok="Zeynep is telling Ali about her grandpa, and Ali wants to know more about his personality.\n\n**Which of the following completes Ali's question in the picture?**"),
12: dict(kok="Can tells his friends what happened on his way to school yesterday. The pictures show the story.\n\n**Which sentence describes Can best, according to the story in the pictures?**"),
13: dict(kok="In the English lesson, Can and Defne compare their free-time activities on a Venn diagram.\n\nI. Can and Defne both like reading.\nII. Defne plays football.\nIII. Can likes taking photos.\n\n**According to the Venn diagram, which statements are correct?**"),
14: dict(kok="A class survey asked the question <i>\"What do you like most in a friend?\"</i> and the results are on a bar graph.\n\n**Which sentence about the survey results is correct?**"),
15: dict(kok="Kerem is helping Elif find her sister in a crowded park.\n\n**Kerem:** Does your sister have straight hair?\n**Elif:** ______ It's long and curly.\n\n**Which of the following completes Elif's answer?**"),
16: dict(kok="There is a new P.E. teacher at school. Ali wants to learn about the teacher's personality, not appearance.\n\n**Which question should Ali ask his friend?**"),
17: dict(kok="Mum takes a photo of Ali and Zeynep at the beach and then stands next to them for a second photo.\n\n**Which sentence about the beach photo is NOT correct?**"),
18: dict(kok="At a school concert, Can sees a girl he doesn't know.\n\n**Can:** Who is that girl next to the window?\n**Defne:** That's my cousin, Ece. She is very clever. She always gets the best marks, but she never talks in class.\n\n**Which pair of words describes Ece, according to Defne?**"),
19: dict(kok="Zeynep wants to tell her friend about her new neighbour. Her neighbour is an old woman. She has got short grey hair and wears glasses. She often bakes cakes for the children in the building.\n\n**Which is the best description Zeynep can give?**"),
20: dict(kok="Zeynep is ill at home, so she texts Elif about the new teacher who came to school today. Zeynep's first message is missing.\n\n**Which question did Zeynep ask in her first message on the phone screen?**",
        secenekler=["What is the new teacher like?", "Do you like the new teacher?", "What does the new teacher look like?", "Where does the new teacher live?"], cevap="C",
        ilke="Cevaptaki bilgi türü (dış görünüş / kişilik) soru kalıbını belirler: look like → görünüş, be like → kişilik.",
        veri="Elif'in ilk cevabı: uzun boylu, kısa siyah saçlı, gözlüklü (görünüş). Kişilik sorusu daha sonra geliyor (Is she strict?).",
        sonuc="Görünüş bilgisi 'What does ... look like?' sorusunun cevabıdır. Cevap C.",
        celdiriciler={"A": "'What is she like?' kişilik sorar; Elif görünüş anlatıyor.", "B": "Evet/hayır sorusudur; cevap 'Yes/No' ile başlardı.",
                      "D": "Cevapta yer bilgisi yoktur."},
        tip="Görselli · sohbet boşluğu", uyaran="sohbet",
        gorsel=lambda y: sohbet(y, "Elif", [("Zeynep", "sag", "______", "16:40"),
                                             ("Elif", "sol", "She's tall and she has got short black hair. She wears glasses, too.", "16:42"),
                                             ("Zeynep", "sag", "Is she strict?", "16:43"),
                                             ("Elif", "sol", "No, she's really friendly. She told us funny stories about London!", "16:45")],
                                avatar_ad="elif")),
}

O = {
1: dict(kok="Ali and Zeynep are looking at a family album. Ali points at a photo of Zeynep's aunt."),
2: dict(kok="Two friends are playing \"Guess Who?\" with a chart of Zeynep's relatives. Complete their conversation.\n\n**A:** Does Aunt Leyla wear glasses?\n**B:** (1) ______\n**A:** (2) ______\n**B:** Yes, he has. He has got a moustache.",
        parts=[("Write answer (1).", "No, she doesn't.", 2, None),
               ("Write question (2) about Uncle Mehmet.", "Has Uncle Mehmet got a moustache? / Does Uncle Mehmet have a moustache?", 4, (2, "Doğru kişiyi soran ama soru yapısı hatalı cevaplar.")),
               ("Write one sentence about Mr Aksoy. Use the chart.", "Mr Aksoy has got grey hair and a moustache. / He doesn't wear glasses.", 4, (2, "Tabloya uygun ama dil bilgisi hatalı cümleler."))],
        gorsel=lambda y: tablo(y, "Guess Who? · Zeynep's relatives", ["Person", "moustache", "glasses", "grey hair"],
                               [["Aunt Leyla", "N", "N", "N"], ["Uncle Mehmet", "Y", "N", "N"], ["Grandma Nur", "N", "Y", "Y"], ["Mr Aksoy", "Y", "N", "Y"]],
                               avatarlar=["anne", "baba", "nine", "esnaf"], renk=P["turuncu"])),
3: dict(kok="The class teacher shows four photos from the school year and writes a note under each one.",
        parts=[("Write a question to ask about the boy's personality in picture II.", "What is he like? / What is Yusuf like?", 2, None),
               ("Answer the question for picture II.", "He is lazy.", 4, (2, "Anlamca uygun ama yazımı ya da yapısı hatalı cevaplar.")),
               ("Write two adjectives for the girl in picture III.", "sociable, friendly (outgoing, talkative)", 4, (2, "Yalnız bir uygun sıfat yazan cevaplar."))],
        gorsel=lambda y: paneller(y, [_pn("kerem_on_sus_isareti", [("kitaplik", 0.85, 0.7)]), _pn("yusuf_yan_uyuyan"),
                                      _pn("ece_on_el_sallayan", [("kamp_cadiri", 0.82, 0.45)], zemin=P["cimen"]), _pn("elif_yan_oturan", [("kitap_yigini", 0.85, 0.12)])],
                                  sutun=4, etiketler=["I", "II", "III", "IV"], H=460,
                                  alt_yazilar=["Kerem asks everyone to be quiet in the library.", "Yusuf · Saturday, 1 p.m. · still in bed",
                                               "Ece says hello to everyone at camp.", "Elif studies for two hours every evening."])),
4: dict(kok="The PE teacher measures four students and shows the results on a bar graph.",
        parts=[("Who is the tallest?", "Ece.", 2, None),
               ("Ask a question to compare Kerem and Ayşe.", "Is Kerem taller than Ayşe? / Who is taller, Kerem or Ayşe?", 4, (2, "Karşılaştırma sorusu kuran ama dil bilgisi hatalı cevaplar.")),
               ("Answer your question. Use the graph.", "Yes, he is. Kerem is taller than Ayşe. / Kerem is.", 4, (2, "Grafiğe uygun ama yapısı hatalı cevaplar."))],
        gorsel=lambda y: cubuk(y, "Heights in 7-A (cm)", ["Kerem", "Ayşe", "Yusuf", "Ece"], [158, 151, 147, 162], birim="cm",
                               avatarlar=["kerem", "ayse", "yusuf", "ece"], ymax=180, adim=20, H=820)),
5: dict(kok="A new student wants to meet your best friend and asks you some questions. Write your answers."),
}
