"""E7.2.W1 · faz2"""
from f2kit import *

GUN = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
KEY = "Key: always = every day · usually = 5–6 days · often = 3–4 days · sometimes = 2 days · rarely = 1 day · never = 0 days"
KEYK = "<i>(always: every day · usually: 5–6 days · often: 3–4 days · sometimes: 2 days · rarely: 1 day · never: 0 days)</i>"


def sat(ikonlar, gunler):
    return [[(ik if g in gunler[i] else None) for g in range(7)] for i, ik in enumerate(ikonlar)]


def saat(s, d=0):
    def fn(x, y, w, h):
        return rect(x, y, w, h, "#EAF4FB", sw=0.01) + K.saat_kadran(x + w / 2, y + h * 0.55, h * 0.6, s, d)
    return fn


def ip(ikon, boy=0.62):
    def fn(x, y, w, h):
        return rect(x, y, w, h, "#EAF4FB", sw=0.01) + K.ikon(ikon)(x + w / 2, y + h * 0.55, h * boy)
    return fn


S = {
1: dict(kok="For the class blog, Ali writes a paragraph about his week. He checks his activity chart first.\n\n**Which sentence is correct for Ali's paragraph, according to the chart?**\n" + KEYK,
       uyaran="tablo",
       gorsel=lambda y: plan(y, "Ali's week", GUN, ["football", "chess"], ikonlar=sat(["futbol_topu", "satranc"], [[0, 1, 2, 3, 4, 5, 6], [6]]), renk=P["yesil"])),
2: dict(kok="Defne writes four sentences about her week, but her teacher says one of them doesn't match her chart.\n\n**Which of Defne's sentences is NOT correct, according to the chart?**\n" + KEYK),
3: dict(kok="Elif shows her morning in three pictures, and she wants to write a paragraph about them.\n\n**Which paragraph is correct, according to the pictures?**",
       secenekler=["I get up at half past six. I have breakfast at seven. Then I walk to school.", "I get up at seven. I have breakfast at half past six. Then I go to school by bus.",
                   "I get up at half past six. I go to bed at seven. Then I walk to school.", "I have breakfast at seven. Then I get up at half past six."], cevap="A",
       ilke="Paragraftaki saat, etkinlik ve sıra resimlerle tek tek eşleşmelidir.",
       veri="I 06.30 kalkış, II 07.00 kahvaltı, III 07.30 okula yürüme.",
       sonuc="Saatler, etkinlikler ve sıra yalnız A'da doğrudur. Cevap A.",
       celdiriciler={"B": "Saatler yer değiştirmiş; okula otobüsle değil yürüyerek gidiyor.", "C": "07.00 yatma değil kahvaltı saatidir.", "D": "Sıra yanlış: önce kalkıp sonra kahvaltı yapıyor."},
       uyaran="resim", uzun_sikli=True,
       gorsel=lambda y: paneller(y, [saat(6, 30), ip("yemek_sofrasi"), ip("elif_yan_yuruyen", 0.8)], sutun=3, etiketler=["I", "II", "III"], H=420,
                                 alt_yazilar=["06.30 · get up", "07.00 · breakfast", "07.30 · walk to school"])),
4: dict(kok="In a grammar exercise, Mert has to put the word \"usually\" in the right place.\n\n<i>She (1) is (2) tired (3) after (4) school.</i>\n\n**Where should Mert put the word \"usually\"?**"),
5: dict(kok="Can wrote a short text about his routine, but his teacher circled one sentence with a mistake.\n\n(I) I usually get up at seven. (II) I never am late for school. (III) I often play chess with my dad. (IV) I sometimes watch TV.\n\n**Which of Can's sentences has a mistake?**"),
6: dict(kok="Zeynep writes about her swimming days under her weekly chart: <i>\"I love water, so I ______ go swimming.\"</i>\n\n**Which word completes Zeynep's text, according to her chart?**",
       ilke="Çizelgedeki yüzme günleri sayılır ve anahtardaki zarfla eşleştirilir.",
       veri="Yüzme: pazartesi, çarşamba, cuma (3 gün).",
       sonuc="3 gün → often. Cevap C.",
       celdiriciler={"A": "Her gün yüzmüyor.", "B": "Bir değil üç gün.", "D": "Üç gün yüzüyor; never olamaz."},
       uyaran="tablo",
       gorsel=lambda y: plan(y, "Zeynep's week", GUN, ["swimming", "guitar"], ikonlar=sat(["zeynep_yan_yuzen", "gitar"], [[0, 2, 4], [6]]), renk=P["mavi"], alt=KEY)),
7: dict(kok="Emre filled in a class survey form. Now he is writing a short text for the class wall.\n\n**Which text is correct, according to Emre's survey form?**",
       secenekler=["I always ride my bike to school because I have a new one.", "I never ride a bike because I don't have one. I usually walk to school.",
                   "I never walk to school because I don't like walking.", "I usually skate to school, so I never walk."], cevap="B",
       ilke="Metindeki her bilgi ve 'because/so' bağlantısı formdaki cevaplarla tutarlı olmalıdır.",
       veri="Form: bisiklet yok; kaykay var (yalnız hafta sonu); okula yürüyerek (Pzt–Cum).",
       sonuc="Bisikleti olmadığı için hiç binmiyor, okula yürüyor. Cevap B.",
       celdiriciler={"A": "Formda bisikleti olmadığı yazıyor.", "C": "Okula yürüyerek gidiyor.", "D": "Kaykayı yalnız hafta sonu kullanıyor."},
       uyaran="tablo", uzun_sikli=True,
       gorsel=lambda y: tablo(y, "Class survey · Emre", ["Question", "Answer"],
                              [["Have you got a bike?", "No."], ["Have you got a skateboard?", "Yes. (weekends only)"], ["How do you go to school?", "on foot (Mon – Fri)"]],
                              renk=P["turuncu"], ikon_baslik="emre")),
8: dict(kok="Elif's paragraph about her daily routine is on four cards, but the cards are mixed up.\n\n1. After school, I usually do my homework.\n2. My name is Elif and this is my daily routine.\n3. I always get up at seven in the morning.\n4. Finally, I go to bed at ten.\n\n**Which order makes a correct paragraph?**"),
9: dict(kok="Kerem made a graph about how often his classmates do sports, and he is writing a text about it.\n\n<i>In my class, ______ students never do sports.</i>\n\n**Which number completes Kerem's text, according to the graph?**"),
10: dict(kok="Arda writes a short text about his mornings for English homework:\n\n<i>I usually wake up at 7. I always brush my teeth. I sometimes have breakfast, but I never drink coffee.</i>\n\nI. All the frequency adverbs are in the correct place.\nII. There are four different frequency adverbs.\nIII. The text is about Arda's weekend only.\n\n**Which statements about Arda's text are correct?**"),
11: dict(kok="Ece is writing an e-mail to her pen friend about her week. She looks at her chart before she writes.\n\n**Which part is correct for Ece's e-mail, according to the chart?**\n" + KEYK,
         uyaran="tablo",
         gorsel=lambda y: plan(y, "Ece's week", GUN, ["skipping", "yoga"], ikonlar=sat(["ip_atlama", "ayse_on_ziplayan"], [[6], [0, 1, 2, 3, 4, 5]]), renk=P["mor"])),
12: dict(kok="The English teacher writes four sentences on the board and asks the students to find the wrong one.\n\n**Which sentence is NOT correct?**"),
13: dict(kok="Zeynep wrote a short text about her day: <i>\"I get up at seven. I go to school. I play tennis.\"</i> Then she checked it with her writing checklist.\n\n**According to the checklist, what should Zeynep add?**"),
14: dict(kok="In a writing exercise, Mert has to rewrite a sentence with \"never\" without changing its meaning.\n\n<i>Elif doesn't eat fast food.</i>\n\n**Which sentence has the same meaning?**"),
15: dict(kok="Ali is making a photo album about his best friend. He needs a caption for the photo with the sticky note.\n\n**Which caption is the best, according to the photo and the note?**",
         uyaran="resim",
         gorsel=lambda y: sahne(y, [("ali_yan_kosan", 450, 900, 560), ("can_yan_kosan", 1050, 900, 560, True)], nesneler=[("futbol_topu", 760, 900, 90, "alt"), ("futbol_kale_yan", 1450, 900, 380, "alt")],
                                etiketler=[(80, 60, 620, 60, "Ali & Can · football after school", P["sari"]), (80, 130, 620, 60, "Mon · Tue · Thu · Fri", P["sari"])], H=980)),
16: dict(kok="Selin writes about her grandpa for the school magazine. She uses the data from his step-counter app.\n\n<i>My grandpa is very active. He ______ walks in the park in the mornings, so he is fit and healthy.</i>\n\n**Which word completes Selin's text, according to the app?**",
         ilke="Grafikte her güne ait değer varsa sıklık 'always' olur.",
         veri="Uygulama: pazartesiden pazara her sabah 35–45 dakika yürüyüş.",
         sonuc="Yedi günün hepsinde yürüyüş → always. Cevap B.",
         celdiriciler={"A": "Her gün yürüyor.", "C": "Bir gün değil, her gün.", "D": "'doesn't' cümleyi olumsuz ve hatalı yapar; grafikle de çelişir."},
         uyaran="grafik",
         gorsel=lambda y: cubuk(y, "Grandpa's morning walks (minutes)", GUN, [40, 35, 45, 40, 40, 45, 35], birim="minutes", ymax=50, adim=10, H=700)),
17: dict(kok="Yusuf's teacher gives him some notes and asks him to write a paragraph:\n\n<i>Notes: Yusuf – get up 6.30 (every day) – swim (Tue, Thu) – video games (never)</i>\n\n**Which paragraph matches the notes best?**"),
18: dict(kok="Kerem's text about his everyday activities is on the class board, but it hasn't got a title yet.\n\n**Which title is the best for Kerem's text?**",
         uyaran="belge",
         gorsel=lambda y: belge(y, "Title: ____________", "I always get up at seven. I usually have cereal for breakfast and I go to school by bus. After school, I often play football with my friends. I never go to bed after ten.",
                                ust="Class 7-A · writing board", avatar_ad="kerem")),
19: dict(kok="Kerem's friend asked him: <i>\"How often do you help your parents?\"</i> Kerem wants to answer in his next text.\n\n**Which sentence should Kerem write?**"),
20: dict(kok="Kerem looks at his weekly chart and writes: <i>\"I visit my grandparents once a week, on ______ .\"</i>\n\n**Which word completes Kerem's sentence, according to the chart?**",
         secenekler=["Saturdays", "Sundays", "Mondays", "Fridays"], cevap="A",
         ilke="'Once a week' tek bir günü gösterir; çizelgede o satırın işaretli günü bulunur.",
         veri="Büyükanne-büyükbaba ziyareti: yalnız cumartesi. Gitar: Pzt, Çrş. Ödev: Pzt–Cum.",
         sonuc="Ziyaret günü cumartesi. Cevap A.",
         celdiriciler={"B": "Pazar günü işaret yok.", "C": "Pazartesi gitar ve ödev günüdür.", "D": "Cuma ödev günüdür."},
         uyaran="tablo",
         gorsel=lambda y: plan(y, "Kerem's week", GUN, ["homework", "guitar", "visit grandparents"],
                               ikonlar=sat(["kitap_acik", "gitar", "dede_on_duz"], [[0, 1, 2, 3, 4], [0, 2], [5]]), renk=P["turuncu"])),
}

O = {
1: dict(kok="Mert's teacher gives him a chart about his week. Write sentences about Mert's week. Use the key under the chart.",
        parts=[("homework", "He usually does his homework.", 3, (1, "Doğru zarf ama yapı hatası olan cümleler.")),
               ("visit Grandma", "He rarely visits his grandma.", 3, (1, "Doğru zarf ama yapı hatası olan cümleler.")),
               ("cinema", "He never goes to the cinema.", 4, (2, "Doğru zarf ama yapı hatası olan cümleler."))],
        gorsel=lambda y: plan(y, "Mert's week", GUN, ["homework", "visit Grandma", "cinema"],
                              ikonlar=sat(["kitap_acik", "nine_on_duz", "bilet_bos"], [[0, 1, 2, 3, 4, 5], [2], []]), renk=P["kirmizi"], alt=KEY)),
2: dict(kok="Can shows his day in four pictures. Write a short paragraph (3 sentences) as Can. Use frequency adverbs.",
        parts=[("Write your paragraph.", "e.g. I usually get up at quarter to seven. I always have breakfast at quarter past seven. I sometimes go swimming at five.", 10,
                (5, "İki cümlesi doğru ya da zarf kullanımı eksik paragraflar."))],
        gorsel=lambda y: paneller(y, [saat(6, 45), ip("yemek_sofrasi"), ip("can_yan_yuzen", 0.8), saat(9, 45)], sutun=4, etiketler=["I", "II", "III", "IV"], H=380,
                                  alt_yazilar=["06.45 · get up", "07.15 · breakfast (every day)", "Tue & Thu 17.00 · swimming", "21.45 · go to bed"])),
3: dict(kok="Mert's sentences need frequency adverbs. Put the adverbs in the correct place and rewrite the sentences."),
4: dict(kok="Class 7-C answered the question \"How often do you read books?\" Write sentences about the graph.",
        parts=[("How many students always read books?", "Four students always read books.", 3, (1, "Yalnız sayıyı yazan cevaplar.")),
               ("Which adverb has the most students?", "often", 3, None),
               ("Write one more sentence.", "Six students sometimes read books. / Two students never read books.", 4, (2, "Grafiğe uygun ama yapı hatası olan cümleler."))],
        gorsel=lambda y: cubuk(y, "How often do you read books? · 7-C", ["always", "often", "sometimes", "never"], [4, 9, 6, 2], birim="students", ymax=10, adim=2, H=760,
                               ikonlar=["kitap_acik"] * 4)),
5: dict(kok="Your pen friend in Canada wants to know about your weekends. Write an e-mail (5–6 sentences) about your weekend routine. Use at least four different frequency adverbs."),
}
