"""E7.2.SI1 · faz2"""
from f2kit import *

GUN = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
KEY = "Key: always = every day · usually = 5–6 days · often = 3–4 days · sometimes = 2 days · rarely = 1 day · never = 0 days"


def hafta(yol, baslik, adlar, gunler, ikon, renk=None, alt=None):
    ik = [[(ikon[i] if g in gunler[i] else None) for g in range(7)] for i in range(len(adlar))]
    return plan(yol, baslik, GUN, adlar, ikonlar=ik, renk=renk, alt=alt)


def saat(s, d=0):
    def fn(x, y, w, h):
        return rect(x, y, w, h, "#EAF4FB", sw=0.01) + K.saat_kadran(x + w / 2, y + h * 0.55, h * 0.6, s, d)
    return fn


def ip(ikon, boy=0.62, zemin="#EAF4FB"):
    def fn(x, y, w, h):
        return rect(x, y, w, h, zemin, sw=0.01) + K.ikon(ikon)(x + w / 2, y + h * 0.55, h * boy)
    return fn


S = {
1: dict(kok="Two friends meet at the swimming pool on a Saturday morning, and one of them asks a question.\n\n**Which question completes the conversation in the picture?**"),
2: dict(kok="Defne shows her weekly activity chart to Ece. Ece asks a question, and Defne answers: <i>\"Twice a week, on Tuesdays and Saturdays.\"</i>\n\n**What is Ece's question, according to Defne's chart?**",
       ilke="Cevaptaki günler çizelgede hangi etkinliğe aitse soru o etkinliği sorar.",
       veri="Defne: masa tenisi salı-cumartesi; yüzme pazartesi-çarşamba-cuma; bisiklet pazar.",
       secenekler=["How often do you play table tennis?", "Do you play football every day?", "How often do you go swimming?", "How often do you ride your bike?"], cevap="A",
       sonuc="Salı ve cumartesi masa tenisidir. Cevap A.",
       celdiriciler={"B": "Futbol çizelgede yok; cevap da 'every day' değil.", "C": "Yüzme haftada üç gün.", "D": "Bisiklet yalnız pazar."},
       uyaran="tablo",
       gorsel=lambda y: plan(y, "Defne's activity chart", GUN, ["table tennis", "swimming", "riding a bike"],
                             ikonlar=[[None, "masa_tenisi_raket", None, None, None, "masa_tenisi_raket", None],
                                      ["defne_yan_yuzen", None, "defne_yan_yuzen", None, "defne_yan_yuzen", None, None],
                                      [None] * 6 + ["bisiklet"]], renk=P["turuncu"])),
3: dict(kok="Elif marks how she goes to school on a weekly plan for a class project. Can sees it and asks her: <i>\"Do you always go to school by bus?\"</i>\n\n**Which answer is correct, according to Elif's plan?**",
       secenekler=["Yes, always.", "No, not always. I sometimes go by car.", "Yes, I am.", "No, I never take the bus."], cevap="B",
       ilke="Çizelgedeki ulaşım günleri 'always' sorusuyla karşılaştırılır; 'Do you…?' sorusu 'do/don't' ile cevaplanır.",
       veri="Plan: Pzt, Çrş, Per otobüs; Sal, Cum araba.",
       sonuc="Elif her gün otobüsle gitmiyor; iki gün arabayla gidiyor. Cevap B.",
       celdiriciler={"A": "Salı ve cuma araba ile gidiyor.", "C": "'Do you' sorusuna 'I am' ile cevap verilmez.", "D": "Üç gün otobüsle gidiyor."},
       uyaran="tablo",
       gorsel=lambda y: plan(y, "How I go to school · Elif", GUN[:5], ["this week"], hucreler=[["bus", "car", "bus", "bus", "car"]],
                             ikonlar=[["otobus", "araba_mavi", "otobus", "otobus", "araba_mavi"]], renk=P["sari"], ikon_boy=90)),
4: dict(kok="Kerem shows his daily routine in four pictures for a class presentation. Ali asks: <i>\"What time do you usually get up?\"</i>\n\n**What does Kerem answer, according to his routine?**"),
5: dict(kok="Selin prepares four pictures about her Saturdays for the class magazine. You want to ask her about one of them.\n\n**Which question can you ask Selin about picture IV?**",
       ilke="Resimdeki etkinlik ve saat, uygun sıklık sorusunu belirler.",
       veri="I 08.00 kahvaltı, II 10.00 yüzme kursu, III 13.00 büyükanneyle öğle yemeği, IV 15.00 basketbol.",
       sonuc="IV. resim basketbol; uygun soru 'How often do you play basketball on Saturdays?'. Cevap D.",
       celdiriciler={"A": "Uyku resimlerde yok.", "B": "Kahvaltı I. resimdir.", "C": "Okul ulaşımı cumartesi resimlerinde yok."},
       uyaran="resim",
       gorsel=lambda y: paneller(y, [ip("kahvalti" if False else "yemek_sofrasi"), ip("zeynep_yan_yuzen"), ip("nine_on_duz", 0.75), ip("top_oyuncak")],
                                 sutun=4, etiketler=["I", "II", "III", "IV"], H=380,
                                 alt_yazilar=["08.00 · breakfast", "10.00 · swimming course", "13.00 · lunch with Grandma", "15.00 · basketball"])),
6: dict(kok="For a class survey, Ece writes four questions on a card, but her teacher wants only questions about frequency.\n\nI. How often do you visit your grandparents?\nII. How many times a week do you play tennis?\nIII. Where do you usually play tennis?\nIV. Do you ever go skiing?\n\n**Which of Ece's questions are about frequency?**"),
7: dict(kok="Four friends fill in a sports chart. Their teacher reads four questions aloud and the students answer them.\n\n**Which question has the answer \"Never\", according to the chart?**",
       secenekler=["How often does Ayşe skip rope?", "How often does Yusuf go to the gym?", "How often does Mert go cycling?", "How often does Selin go running?"], cevap="C",
       ilke="Boş satır 'never' cevabına karşılık gelir.",
       veri="Ayşe ip atlama 3 gün; Mert bisiklet 0 gün; Yusuf spor salonu 1 gün; Selin koşu 5 gün.",
       sonuc="Mert'in satırı boştur. Cevap C.",
       celdiriciler={"A": "Ayşe 3 gün ip atlıyor (often).", "B": "Yusuf cumartesi spor salonuna gidiyor (rarely).", "D": "Selin 5 gün koşuyor (usually)."},
       uyaran="tablo",
       gorsel=lambda y: hafta(y, "Sports chart · 7-D", ["Ayşe", "Mert", "Yusuf", "Selin"], [[0, 2, 4], [], [5], [0, 1, 2, 3, 4]],
                              ["ip_atlama", "bisiklet", "agirlik_seti", "spor_ayakkabi"], renk=P["mor"], alt=KEY)),
8: dict(kok="Zeynep sees Ece with a sports bag at the bus stop and asks her a question.\n\n**Zeynep:** ______\n**Ece:** I go there on Saturdays. My coach is very good.\n\n**Which question is the most suitable for Zeynep?**"),
9: dict(kok="Ms Arslan asked her class a question and showed the answers on a graph.\n\n**What was Ms Arslan's question, according to the graph?**"),
10: dict(kok="Can and Ali are talking in the school garden. Can asks a question about Ali's hobby.\n\n**Which answer is the most suitable for Ali in the speech bubble?**"),
11: dict(kok="Kerem tells his new classmate: <i>\"I go cycling on Saturdays and Sundays.\"</i>\n\n**Which question can NOT be answered with Kerem's information?**"),
12: dict(kok="Ayşe is preparing questions for a school survey about sports, and she wants to check her grammar.\n\n**Which question is grammatically correct?**"),
13: dict(kok="Ali asks four friends how often they do their sports. Then he checks their answers with the class sports chart.\n\n**Which answer is NOT correct, according to the chart?**",
         secenekler=["Kerem: \"I play football every day.\"", "Ece: \"I go swimming three times a week.\"", "Can: \"I play table tennis twice a week.\"", "Elif: \"I usually ride my bike.\""], cevap="D",
         ilke="Her cevaptaki sıklık, çizelgedeki gün sayısıyla denetlenir.",
         veri="Kerem futbol 7 gün; Ece yüzme 3 gün; Can masa tenisi 2 gün; Elif bisiklet 1 gün.",
         sonuc="Elif yalnız pazar bisiklete biniyor (rarely); 'usually' yanlış. Cevap D.",
         celdiriciler={"A": "Kerem her gün oynuyor.", "B": "Ece pazartesi, çarşamba, cuma yüzüyor.", "C": "Can salı ve cumartesi oynuyor."},
         uyaran="tablo",
         gorsel=lambda y: hafta(y, "Class sports chart", ["Kerem", "Ece", "Can", "Elif"], [[0, 1, 2, 3, 4, 5, 6], [0, 2, 4], [1, 5], [6]],
                                ["futbol_topu", "zeynep_yan_yuzen", "masa_tenisi_raket", "bisiklet"], renk=P["yesil"], alt=KEY)),
14: dict(kok="You meet Emre in the park. He is running, and he shows you the running app on his phone. You ask him: <i>\"How often do you come here to run?\"</i>\n\n**Which answer can Emre give, according to his running app?**",
         secenekler=["Every day.", "Four times a week.", "Twice a month.", "Never."], cevap="B",
         ilke="'How often' sorusunun cevabı uygulamadaki işaretli gün sayısından çıkarılır.",
         veri="Uygulama: koşu pazartesi, çarşamba, cuma, pazar (4 gün).",
         sonuc="Haftada dört gün koşuyor. Cevap B.",
         celdiriciler={"A": "Salı, perşembe ve cumartesi koşmuyor.", "C": "Ayda iki değil, haftada dört kez.", "D": "Şu anda koşuyor; never olamaz."},
         uyaran="tablo",
         gorsel=lambda y: plan(y, "RunTime app · Emre · this week", GUN, ["park run"], hucreler=[["5 km", "—", "4 km", "—", "5 km", "—", "6 km"]],
                               ikonlar=[["spor_ayakkabi", None, "spor_ayakkabi", None, "spor_ayakkabi", None, "spor_ayakkabi"]], renk=P["kirmizi"])),
15: dict(kok="Elif sees Can's evening calendar on the fridge and asks him: <i>\"Do you ever play chess?\"</i>\n\n**Can:** Yes, ______ . I play with my grandpa after dinner.\n\n**Which word completes Can's answer, according to the calendar?**",
         ilke="Takvimdeki her günde satranç varsa sıklık 'always' olur.",
         veri="Takvim: pazartesiden pazara her akşam 'chess with Grandpa'.",
         secenekler=["never", "rarely", "sometimes", "always"], cevap="D",
         sonuc="Yedi gün → always. Cevap D.",
         celdiriciler={"A": "'Yes' ile 'never' çelişir; takvimde her gün var.", "B": "Bir gün değil, her gün.", "C": "İki gün değil, her gün."},
         uyaran="tablo",
         gorsel=lambda y: plan(y, "Can's evenings", GUN, ["after dinner"], hucreler=[["chess with Grandpa"] * 7],
                               ikonlar=[["satranc"] * 7], renk=P["kahve"])),
16: dict(kok="A new student has joined your class, and you want to learn about his weekend routine.\n\n**Which group of questions is the most suitable?**"),
17: dict(kok="Can looks at Deniz's weekly sports chart and asks him: <i>\"Do you go running at the weekend?\"</i>\n\n**What is Deniz's answer, according to the chart?**",
         ilke="Çizelgede koşu günleri hafta içi mi hafta sonu mu, ona bakılır; 'Do you' sorusu do/don't ile cevaplanır.",
         veri="Koşu: pazartesi-cuma; cumartesi yüzme, pazar tenis.",
         sonuc="Hafta sonu koşmuyor, yalnız hafta içi koşuyor. Cevap B.",
         celdiriciler={"A": "Hafta sonu koşmuyor; 'every day' yanlış.", "C": "'Do you' sorusuna 'I am' ile cevap verilmez.", "D": "Hafta içi beş gün koşuyor."},
         uyaran="tablo",
         gorsel=lambda y: plan(y, "Deniz's sports week", GUN, ["running", "swimming", "tennis"],
                               ikonlar=[["spor_ayakkabi"] * 5 + [None, None], [None] * 5 + ["ali_yan_yuzen", None], [None] * 6 + ["masa_tenisi_raket"]],
                               renk=P["mavi"])),
18: dict(kok="Two friends are chatting after school, but their lines are mixed up.\n\n1. Twice a week. On Mondays and Thursdays.\n2. How often do you go to the gym?\n3. Do you go alone?\n4. No, I go with my sister.\n\n**Which order makes a correct conversation?**"),
19: dict(kok="In four pictures, Mert presents his morning routine. Ali asks him: <i>\"How do you go to school?\"</i>\n\n**What does Mert say, according to the pictures?**",
         ilke="'How do you go…' ulaşım aracını sorar; resim ve saat bilgisi cevabı verir.",
         veri="I 07.00 kalkış, II 07.30 kahvaltı, III 08.00 okul servisi (Mon–Fri), IV 08.30 okul.",
         sonuc="Hafta içi her gün okul servisiyle gidiyor. Cevap B.",
         celdiriciler={"A": "Resimde yürüme yok.", "C": "Araba değil, okul servisi.", "D": "Bisiklet resmi yok."},
         uyaran="resim",
         gorsel=lambda y: paneller(y, [saat(7, 0), ip("yemek_sofrasi"), ip("okul_servisi"), ip("okul")], sutun=4, etiketler=["I", "II", "III", "IV"], H=380,
                                   alt_yazilar=["07.00 · get up", "07.30 · breakfast", "08.00 · school bus (Mon–Fri)", "08.30 · lessons start"])),
20: dict(kok="During the break, Defne tells her friends: <i>\"I go to the swimming pool every morning before school.\"</i>\n\n**Which follow-up question is the most suitable?**"),
}

O = {
1: dict(kok="Three friends mark their activities on a chart. Write questions for the answers.",
        parts=[("______? – Every day.", "How often does Yusuf ride his bike?", 5, (2, "Doğru kişiyi ve etkinliği soran ama yapı hatası olan sorular.")),
               ("______? – Twice a week.", "How often does Selin play tennis?", 5, (2, "Doğru kişiyi ve etkinliği soran ama yapı hatası olan sorular."))],
        gorsel=lambda y: hafta(y, "Activity chart", ["Yusuf", "Selin", "Mert"], [[0, 1, 2, 3, 4, 5, 6], [2, 5], [0]],
                               ["bisiklet", "masa_tenisi_raket", "satranc"], renk=P["yesil"])),
2: dict(kok="Elif's daily routine is in four pictures. Complete the conversation between Elif (B) and a classmate (A).\n\n**A:** (1) ______ ?\n**B:** I usually get up at quarter to seven.\n**A:** (2) ______ ?\n**B:** On foot. I walk with my brother.\n**A:** How often do you have piano lessons?\n**B:** (3) ______",
        parts=[("Write question (1).", "What time do you usually get up?", 3, None),
               ("Write question (2).", "How do you go to school?", 3, None),
               ("Write answer (3). Use the pictures.", "Twice a week, on Tuesdays and Thursdays.", 4, (2, "Sıklığı ya da günleri eksik veren cevaplar."))],
        gorsel=lambda y: paneller(y, [saat(6, 45), ip("elif_yan_yuruyen", 0.8), ip("piyano_dik"), ip("yatak_yan")], sutun=4, etiketler=["I", "II", "III", "IV"], H=380,
                                  alt_yazilar=["06.45 · get up", "07.30 · walk to school", "Tue & Thu 16.00 · piano lesson", "21.30 · go to bed"])),
3: dict(kok="Mr Aydın asked his class a question and showed the answers on a bar graph.",
        parts=[("Write the question for the graph.", "How often do you play computer games?", 4, (2, "Konusu doğru ama yapısı hatalı sorular.")),
               ("How many students never play computer games?", "Three.", 2, None),
               ("Write one sentence. Use \"sometimes\".", "Ten students sometimes play computer games.", 4, (2, "'sometimes' kullanan ama sayı ya da yapı hatası olan cevaplar."))],
        gorsel=lambda y: cubuk(y, "Computer games · Class 7-E", ["always", "usually", "sometimes", "never"], [5, 7, 10, 3], birim="students", ymax=12, adim=2, H=760,
                               ikonlar=["bilgisayar"] * 4)),
4: dict(kok="Kerem's little brother wrote three questions for his homework, but each one has a mistake. Correct the questions."),
5: dict(kok="You are a reporter for the school newspaper, and a famous athlete is visiting your school. Write three frequency questions to ask the athlete."),
}
