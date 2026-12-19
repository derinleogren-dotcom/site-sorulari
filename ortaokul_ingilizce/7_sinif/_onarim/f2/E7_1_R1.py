"""E7.1.R1 · faz2"""
from f2kit import *

ZT = "<i>My best friend Defne has got long, red, curly hair. She is taller than me. I have got a ponytail and I am a bit shorter. Defne is very talkative and outgoing because she loves meeting new people. I am quieter than her, but we are both very friendly. — Zeynep</i>"
KT = "<i>Hi, I'm Kerem. I have got two brothers, Mert and Arda. Mert is fifteen and Arda is ten. Mert is taller and stronger than Arda. Arda is very funny, but sometimes he is noisy. Mert is calm and he never shouts. I think I am more like Mert.</i>"


def _boylar(x, y, w, h):
    return ""


S = {
1: dict(kok="A teen magazine has a page called \"My Best Friend\". This month, Zeynep writes about Defne:\n\n" + ZT + "\n\n**According to Zeynep's text on the magazine page, which of the following is true?**"),
2: dict(kok="Zeynep's text in the magazine also gives a reason for Defne's personality:\n\n" + ZT + "\n\n**Why is Defne talkative and outgoing?**"),
3: dict(kok="Ali takes a photo at the family picnic and writes under it: <i>\"Our neighbour Mr Kaya is the tallest person here. My dad is shorter than Mr Kaya, but he is taller than my mum. Grandma is the shortest.\"</i>\n\n**Which letters in the photo show Ali's dad and Ali's mum?**",
       secenekler=["Dad: B, Mum: D", "Dad: A, Mum: C", "Dad: D, Mum: C", "Dad: D, Mum: A"], cevap="D",
       ilke="Metindeki karşılaştırma zinciri (tallest → shorter than → shortest) fotoğraftaki boylarla eşleştirilir.",
       veri="Fotoğrafta boy sırası: B (en uzun) > D > A > C (en kısa).",
       sonuc="Mr Kaya = B, baba = D, anne = A, büyükanne = C. Cevap D.",
       celdiriciler={"A": "B en uzun kişidir; o Mr Kaya'dır.", "B": "A anne, C büyükannedir; baba A olamaz.",
                     "C": "C en kısa kişidir; o büyükannedir."},
       tip="Görselli · metin + resim eşleştirme", zorluk="zor",
       gorsel=lambda y: sahne(y, [("anne_on_duz", 260, 930, 600), ("ogrt_e_on_duz", 620, 930, 760), ("nine_on_duz", 980, 930, 520), ("baba_on_duz", 1340, 930, 690)],
                              etiketler=[(220, 950, 80, 44, "A", P["sari"]), (580, 950, 80, 44, "B", P["sari"]), (940, 950, 80, 44, "C", P["sari"]), (1300, 950, 80, 44, "D", P["sari"])],
                              nesneler=[("cinar", 1520, 930, 700, "alt"), ("sepet", 790, 930, 110, "alt")], H=1010)),
4: dict(kok="Two new members of the school club write about themselves on their profile cards:\n\n<i>Ali: I love football and reading. I'm sporty and hard-working.</i>\n<i>Can: I play the guitar and I take photos. I'm creative and calm.</i>\n\n**Which sentence is correct according to the profile cards?**"),
5: dict(kok="A teacher writes four short notes for the class \"Personality Board\":\n\n1. <i>He is generous. He always gives presents to his friends.</i>\n2. <i>She is helpful. She carries the teacher's books.</i>\n3. <i>He is grumpy today. He is angry with everyone.</i>\n4. <i>She is curious. She reads books about everything.</i>\n\n**Which matching of the notes and the pictures I–IV is correct?**"),
6: dict(kok="Zeynep measures her family for a Maths project and draws a bar graph. Then she writes:\n\n<i>My dad is the tallest in my family. My grandma is the shortest. My grandpa is taller than my mum.</i>\n\n**Which bar on the graph shows Grandpa?**"),
7: dict(kok="Ali and Emre prepare a Venn diagram about their hobbies for the class newsletter. Under it, Ali writes: <i>\"We are best friends, but we are different in many ways.\"</i>\n\nI. Both boys like football.\nII. Emre likes chess.\nIII. Ali reads books.\n\n**According to the Venn diagram, which statements are correct?**",
       ilke="Venn şemasında ortak bölge iki kişiyi, yan bölgeler yalnız bir kişiyi gösterir.",
       veri="Ali: reading, chess · ortak: football · Emre: guitar, taking photos.",
       sonuc="I ve III doğru; satranç yalnız Ali'nin bölgesindedir. Cevap B.",
       celdiriciler={"A": "III de doğrudur; okuma Ali'nin bölgesindedir.", "C": "Satranç Emre'nin bölgesinde değildir.", "D": "II yanlıştır."},
       uyaran="şema",
       gorsel=lambda y: venn(y, "Our hobbies · Ali and Emre", "Ali", "Emre", ["reading", "playing chess"], ["playing football"], ["playing the guitar", "taking photos"], sol_av="ali", sag_av="emre")),
8: dict(kok="Class 7-B makes a chart about what four students like doing.\n\n**According to the chart, who likes football and giving presents, but doesn't play the guitar?**"),
9: dict(kok="Elif writes in her diary after a visit to Zeynep's house:\n\n<i>Dear Diary, Today I met Zeynep's cousin. She is older than Zeynep and she has got short black hair. She is very funny because she tells great jokes. But she is a bit messy.</i>\n\n**Which sentence is NOT true about Zeynep's cousin, according to Elif's diary?**"),
10: dict(kok="It is seven o'clock in the evening. Mum comes into the living room and says: <i>\"Zeynep is doing her homework, but Ali is playing games on the sofa again!\"</i>\n\n**What can we understand from Mum's words and the picture?**"),
11: dict(kok="At the end of the term, Emre's class teacher sends a behaviour report to his parents.\n\n**According to the report, how did Emre change?**",
        ilke="Rapordaki iki sütun (eylül / aralık) karşılaştırılarak değişim çıkarılır.",
        veri="Eylül: arkadaşlarına sık bağırıyor, hiç yardım etmiyor. Aralık: hiç bağırmıyor, sık yardım ediyor, her zaman kibar.",
        sonuc="Emre önce kaba, şimdi yardımsever. Cevap B.",
        celdiriciler={"A": "Değişim tersine yazılmıştır.", "C": "Eylül sütunu kaba davrandığını gösterir.", "D": "Aralık sütununda hiç bağırmıyor."},
        uyaran="tablo",
        gorsel=lambda y: tablo(y, "Behaviour report · Emre Yıldız · 7-B", ["", "September", "December"],
                               [["shouts at classmates", "often", "never"], ["helps his friends", "never", "often"], ["says \"please\" and \"thank you\"", "sometimes", "always"], ["shares his things", "never", "sometimes"]],
                               ilk_gen=640, renk=P["kirmizi"], ikon_baslik="emre")),
12: dict(kok="Students in 7-A answered the question <i>\"How do you describe yourself?\"</i> and their teacher showed the results on a graph.\n\n**Which sentence about the graph is correct?**"),
13: dict(kok="New neighbours are moving into Ali's building today. Ali writes about them in a message to his friend:\n\n<i>The girl has got long red hair. She looks friendly. Her father has got a moustache. They have got a lot of boxes.</i>\n\n**Who is the girl in the picture?**"),
14: dict(kok="For \"Talent Week\", the class teacher prepares two cards about Defne and Emre for the school board.\n\n**According to the cards, which statement is correct?**",
        ilke="Kartlardaki boy, hobi ve kişilik bilgileri birlikte değerlendirilir; 'because' gerekçesi kartla desteklenmelidir.",
        veri="Defne: 156 cm, kek yapmak ve resim, yaratıcı. Emre: 149 cm, futbol ve satranç, sporcu.",
        sonuc="Resim yapan Defne, Emre'den daha sanatçı ruhludur. Cevap B.",
        celdiriciler={"A": "Emre daha kısadır (149 cm).", "C": "Satranç Emre'nin hobisidir.", "D": "Kek yapmak Defne'nin hobisidir."},
        uyaran="kart",
        gorsel=lambda y: kartlar(y, [dict(ad="Defne", ikon="defne", satirlar=[("Height", "156 cm"), ("Hobbies", "baking cakes, painting"), ("Personality", "creative, cheerful")]),
                                     dict(ad="Emre", ikon="emre", satirlar=[("Height", "149 cm"), ("Hobbies", "football, chess"), ("Personality", "sporty, calm")])],
                                 sutun=2, baslik="Talent Week · Class 7-B", boy=32)),
15: dict(kok="Kerem introduces his family on the class blog:\n\n" + KT + "\n\n**Which is true about Arda, according to Kerem's blog post?**"),
16: dict(kok="In the last sentence of his blog post, Kerem compares himself to one of his brothers:\n\n" + KT + "\n\n**What can we say about Kerem?**"),
17: dict(kok="A short article in the school magazine has the title \"We Are All Different\":\n\n<i>People are different. Some people are outgoing and they love parties. Other people are shy and they like staying at home. Both are fine. We should respect everyone's personality.</i>\n\n**What is the main idea of the article?**"),
18: dict(kok="Ceren is writing a short paragraph about her sister for her English homework, but two words are missing.\n\n<i>My sister is very (1) ______ . She always helps me with my homework and she shares her things with me. But sometimes she is (2) ______ because she never tidies her room.</i>\n\n**Which words complete Ceren's paragraph?**",
        secenekler=["(1) selfish – (2) tidy", "(1) lazy – (2) helpful", "(1) rude – (2) generous", "(1) kind – (2) messy"], cevap="D",
        ilke="Boşluktan sonraki cümleler sıfatın gerekçesidir; 'But' zıt bir özelliğe geçişi gösterir.",
        veri="(1) yardım ediyor ve paylaşıyor; (2) odasını hiç toplamıyor.",
        sonuc="(1) kind, (2) messy. Cevap D.",
        celdiriciler={"A": "Paylaşan biri bencil değildir; odasını toplamayan biri düzenli değildir.", "B": "Yardım eden biri tembel değildir.", "C": "'never tidies her room' cömertlikle ilgili değildir."},
        tip="Bağlam · iki boşluk", zorluk="zor"),
19: dict(kok="Mert describes his grandfather in a letter to his pen friend:\n\n<i>My grandpa is seventy, but he is very active. He walks every morning and he swims twice a week. He is also very patient with children.</i>\n\n**Which word does NOT describe Grandpa in Mert's letter?**"),
20: dict(kok="A school newspaper article tells the story of the twins in Class 7-D:\n\n<i>Selin and her twin sister Sena look the same: they both have got long brown hair and green eyes. But their personalities are very different. Selin is talkative and she loves sports. Sena is quiet and she prefers reading.</i>\n\n**Which sentence summarises the article best?**"),
}


def _pn(poz, nes=(), zemin=P["ahsap"]):
    def fn(x, y, w, h):
        o = [rect(x, y + h * 0.8, w, h * 0.2, zemin, sw=0.01)]
        for n, dx, hh in nes: o.append(K.nesne(n, x + w * dx, y + h * 0.9, h=h * hh))
        o.append(K.parca(poz, x + w * 0.45, y + h * 0.95, yukseklik=h * 0.8))
        return "".join(o)
    return fn


O = {
1: dict(kok="Zeynep writes about her best friend for the \"My Best Friend\" page of a teen magazine.\n\n" + ZT),
2: dict(kok="Four students in 7-C fill in a chart for the class \"Helping Hands\" project.",
        parts=[("Who doesn't read every day?", "Yusuf.", 2, None),
               ("Write a sentence about Kerem. Use the chart.", "Kerem helps at home, reads every day and plays sports, but he doesn't share his things.", 4, (2, "Tabloya uygun tek bilgi veren ya da dil bilgisi hatalı cümleler.")),
               ("Who is more generous, Ayşe or Yusuf? Why?", "Ayşe, because she shares her things.", 4, (2, "Doğru kişiyi yazıp gerekçe vermeyen cevaplar."))],
        gorsel=lambda y: tablo(y, "Helping Hands · 7-C", ["Name", "helps at home", "shares things", "reads every day", "plays sports"],
                               [["Ayşe", "Y", "Y", "Y", "N"], ["Kerem", "Y", "N", "Y", "Y"], ["Yusuf", "N", "N", "N", "Y"], ["Ece", "N", "Y", "Y", "N"]],
                               avatarlar=["ayse", "kerem", "yusuf", "ece"], renk=P["yesil"])),
3: dict(kok="Kerem introduces his two brothers on the class blog.\n\n" + KT),
4: dict(kok="The class album has four photos with short notes under them.",
        parts=[("Write the picture number for \"She is helpful.\"", "III", 2, None),
               ("Write an adjective for the boy in picture II.", "grumpy / angry / unhappy", 4, (2, "Anlamca yakın ama yazımı hatalı sıfatlar.")),
               ("Write a sentence about the girl in picture I. Use \"because\".", "She is generous because she gives presents to her friends.", 4, (2, "'because' kullanmadan doğru bilgi veren cevaplar."))],
        gorsel=lambda y: paneller(y, [_pn("zeynep_yan_gosteren", [("hediye_kutusu", 0.82, 0.22)]), _pn("emre_yan_uzgun_otur"),
                                      _pn("defne_yan_egilmis", [("kitap_yigini", 0.8, 0.16)]), _pn("can_yan_yerde_kitap", [("kitaplik", 0.85, 0.7)])],
                                  sutun=4, etiketler=["I", "II", "III", "IV"], H=460,
                                  alt_yazilar=["Zeynep brings a present for every friend.", "Emre shouts at everyone today.",
                                               "Defne picks up the teacher's books.", "Can wants to learn everything."])),
5: dict(kok="The school newspaper writes about the twins in Class 7-D. Read the article and the sentences. Write T (true) or F (false). Correct the false ones.\n\n<i>Selin and her twin sister Sena look the same: they both have got long brown hair and green eyes. Selin is talkative and she loves sports. Sena is quiet and she prefers reading.</i>"),
}
