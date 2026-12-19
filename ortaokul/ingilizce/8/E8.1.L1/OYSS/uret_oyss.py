"""8. sınıf · Unit 1 Friendship · E8.1.L1 · OYSS havuzu (15 açık uçlu madde).
Kural: yalnız açık uçlu ve kısa cevaplı; şık, D/Y, eşleştirme yok. Her maddede ÖÇ kodu (öğretmen anahtarında), puan ve esnek puanlama anahtarı.
Görsel yardımcıları test üreticisinden (../../8_E8.1.L1/uret.py) alınır; çıktı bu klasörün gorseller/ klasörüne yazılır.
"""
import sys, os, json, importlib.util
BURA = os.path.dirname(os.path.abspath(__file__))
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(BURA, "..", "..", "_onarim")); import onar8 as O8   # denetim ing78 onarımı
TEST = os.path.join(BURA, "..", "..", "8_E8.1.L1", "uret.py")
spec = importlib.util.spec_from_file_location("uret_test", TEST); U = importlib.util.module_from_spec(spec); spec.loader.exec_module(U)
U.GD = os.path.join(BURA, "gorseller"); os.makedirs(U.GD, exist_ok=True)
from etiketle import balon, bant, kutu
B2 = U.B2
OC = U.OC
M = []


def O(z, uyaran, kok, parts, ilke, g=None, cizim="", beceri="", metin=None, belge=None):
    M.append(dict(z=z, uyaran=uyaran, kok=kok, parts=parts, ilke=ilke, g=g, cizim=cizim, beceri=beceri, metin=metin, belge=belge))


def p(label, kok, beklenen, puan): return dict(label=label, kok=kok, beklenen=beklenen, puan=puan)


O("kolay", "resim", "Look at the picture and read the conversation at Elif's birthday party.\nElif: It's a pity Can isn't here.\nEmre: He has a big exam on Monday, so he's studying.",
  [p("a", "Look at the small picture. Where is Can now?", "He is at the library (studying). (Köşe resimdeki kütüphane bilgisi 2 puan.)", 2),
   p("b", "Why didn't Can come to the party? Write one sentence.", "Because he has a big exam on Monday / He has to study for his exam. (Gerekçe 3 puan.)", 3),
   p("c", "Write a short message (2–3 sentences) from Can to Elif. Apologize and give the reason.", "Happy birthday, Elif! I'm sorry I couldn't come to your party. I had to study for my exam. (Kutlama/özür 2 + gerekçe 2 + dil 1 puan.)", 5)],
  "Gelmeyen kişinin nerede olduğu resimde, gerekçesi diyalogdadır; özür mesajı özür + gerekçe içerir.",
  g=lambda n: U.gorsel(n, "ING8_E811_G05"), cizim="Parti sahnesi; köşe çerçevede kütüphanede ders çalışan Can.", beceri="diyalogdan bilgi + özür mesajı")

O("kolay", "resim", "Emre has just come home from school. Look at the picture.",
  [p("a", "What does Emre's mother offer him? Write two things.", "Orange juice and pizza. (Her biri 1 puan.)", 2),
   p("b", "Emre ate a big lunch at school. Write his reply in the empty speech bubble. Refuse politely and give a reason.", "No, thanks, Mum. I'm full. I've just had lunch at school. (Kibar ret 2 + gerekçe 2 puan.)", 4)],
  "İkram reddedilirken teşekkür + gerekçe kullanılır.",
  g=lambda n: U.gorsel(n, "ING8_E811_G06", [balon(*B2[0], "Would you like some orange juice and pizza, Emre?"), balon(*B2[1], "")]),
  cizim="Mutfakta anne ikram ediyor; Emre'nin balonu boş.", beceri="ikramı reddetme")

O("orta", "resim", "Can is late for his English lesson. Look at the picture and read the teacher's words.",
  [p("a", "Write what Can says to his teacher. Apologize and give a reason.", "I'm sorry I'm late, Ms. Aydın. I missed the bus / I overslept. (Özür 2 + gerekçe 2 puan.)", 4),
   p("b", "What does the teacher want Can to do next time?", "She wants him to be on time / not to be late again. (2 puan.)", 2)],
  "Geç kalma özrü: özür + gerekçe; öğretmenin isteği balondadır.",
  g=lambda n: U.gorsel(n, "ING8_E811_G07", [balon(0.02, 0.04, 0.33, 0.2, ""), balon(0.66, 0.04, 0.32, 0.2, "That's all right, but please don't be late again.")]),
  cizim="Sınıf kapısında Can ve öğretmen; Can'ın balonu boş.", beceri="özür dileme")

O("orta", "resim", "Look at the picture. Defne is talking to Can in the park.",
  [p("a", "What is Defne inviting Can to?", "To the cinema / to see a film tonight. (2 puan.)", 2),
   p("b", "Look at what Can is thinking. Why can't he accept the invitation? Write one reason.", "He has to study / He has an exam / It is late. (Düşünce balonundaki kitap ya da saate uygun gerekçe 3 puan.)", 3),
   p("c", "Write Can's reply to Defne (2 sentences). Thank her and refuse politely.", "Thanks for inviting me, Defne, but I can't. I have to study for my exam. (Teşekkür 1 + ret 2 + gerekçe 2 puan.)", 5)],
  "Resimdeki düşünce balonu gerekçeyi verir.",
  g=lambda n: U.gorsel(n, "ING8_E811_G10", [balon(0.03, 0.04, 0.36, 0.2, "I've got two tickets for the film tonight. Do you want to come?")]),
  cizim="Parkta Defne bilet gösteriyor; Can'ın düşüncesinde kitap ve saat.", beceri="davete gerekçeli ret")

O("orta", "resim", "Look at the picture and read the conversation.\nCan: We've got a football match on Saturday at two. Will you join us, Emre?\nElif: My birthday party is on Saturday afternoon too! You must come!",
  [p("a", "What are the two invitations? Write them.", "A football match and Elif's birthday party. (Her biri 1 puan.)", 2),
   p("b", "Why is it difficult for Emre to decide?", "Because both events are on Saturday afternoon / at the same time. (3 puan.)", 3),
   p("c", "Emre decides to go to Elif's party. Write what he says to Can.", "Sorry, Can. I can't come to the match because I'm going to Elif's birthday party. Good luck! (Ret 2 + gerekçe 2 + kibar ifade 1 puan.)", 5)],
  "Aynı zamana düşen iki davetten biri gerekçeyle reddedilir.",
  g=lambda n: U.gorsel(n, "ING8_E811_G13"), cizim="Emre'nin düşüncesinde top ve pasta.", beceri="seçim ve ret")

O("orta", "resim", "Elif is at the school library. Look at the picture. The librarian answers two of Elif's questions.\n1. \"It's on the second floor, next to the computer room.\"\n2. \"You can keep them for two weeks.\"",
  [p("a", "Write Elif's question for answer 1.", "Where is the science/history section? / Where are the comics? (Where ile yer sorusu 3 puan.)", 3),
   p("b", "Write Elif's question for answer 2.", "How long can I keep these books? (How long ile süre sorusu 3 puan.)", 3)],
  "Yanıttaki bilgi türü soru sözcüğünü belirler (yer → Where, süre → How long).",
  g=lambda n: U.gorsel(n, "ING8_E811_G14", [balon(*B2[0], "Excuse me, ...?"), balon(*B2[1], "...")]),
  cizim="Kütüphanede Elif ve görevli.", beceri="basit bilgi sorma")

O("zor", "resim", "This is Elif's plan for next week. Defne sends her a message: \"Let's go ice-skating next week! I can go on Monday, Wednesday or Friday.\"",
  [p("a", "On which day can Elif go ice-skating with Defne?", "On Friday. (3 puan.)", 3),
   p("b", "Write Elif's reply to Defne (2–3 sentences). Accept for the right day and say why she can't go on the other days.", "That's a great idea! I can't go on Monday because I have a guitar lesson, and on Wednesday I have a football match. Let's go on Friday! (Kabul 2 + iki gerekçe 4 + dil 1 puan.)", 7)],
  "Takvimdeki dolu günler ret, boş gün kabul gerekçesidir.",
  g=lambda n: U.gorsel(n, "ING8_E811_G04", U.TAKVIM_BAS) if hasattr(U, "TAKVIM_BAS") else None,
  cizim="Elif'in takvimi (Mon gitar, Wed futbol, Thu kitap, Sat hediye).", beceri="programa göre kabul/ret")

O("orta", "grafik", "Ms. Yıldız asked the students in 8/B: \"Why did you say no to an invitation last month?\" The chart shows their answers.",
  [p("a", "What was the most common reason?", "Visiting relatives / family. (2 puan.)", 2),
   p("b", "How many students refused because of sports practice?", "Four (4). (2 puan.)", 2),
   p("c", "Write a sentence to refuse an invitation. Use the most common reason in the chart.", "Sorry, I can't come because I'm visiting my relatives this weekend. (Ret 2 + doğru gerekçe 2 puan.)", 4)],
  "En uzun çubuk en sık nedendir.",
  g=lambda n: O8.grafik_ret_8b(U.GD, n),
  cizim="Sütun grafiği: ders 5, akraba ziyareti 8, hastalık 2, spor 4.", beceri="grafikten bilgi + ret cümlesi")

O("orta", "belge", "Read the phone conversation.",
  [p("a", "What does Kerem invite Ayşe to?", "To a picnic (at the lake) on Sunday. (2 puan.)", 2),
   p("b", "Why can't Ayşe go?", "Because she has to look after her little brother / her parents are at work. (3 puan.)", 3),
   p("c", "What does Kerem suggest at the end?", "He suggests going next Sunday / another time. (3 puan.)", 3)],
  "Diyalogda davet, gerekçe ve yeni öneri ayrı satırlardadır.",
  belge=dict(baslik="On the phone", satirlar=[["Kerem", "Hi Ayşe! We're having a picnic at the lake on Sunday. Would you like to come?"],
                                             ["Ayşe", "I'd love to, but I can't. My parents are working on Sunday, so I have to look after my little brother."],
                                             ["Kerem", "Oh, that's a pity. How about next Sunday? We can go again."], ["Ayşe", "Great! Next Sunday is fine."]]),
  beceri="diyalogdan wh- bilgisi")

O("kolay", "belge", "Read Zeynep's voice message to her friend Ali.",
  [p("a", "Where does Zeynep want to go?", "To the school concert. (2 puan.)", 2),
   p("b", "When is the event?", "On Saturday evening. (2 puan.)", 2),
   p("c", "What must Ali do before Wednesday?", "He must call Zeynep / give an answer. (2 puan.)", 2)],
  "Sesli mesajda yer, zaman ve istenen eylem ayrı ayrı verilir.",
  belge=dict(baslik="Voice message", satirlar=["Hi Ali, it's Zeynep. Would you like to come to the school concert with me on Saturday evening? My brother is playing the guitar in it! "
                                                "I'll buy the tickets tomorrow, so please call me by Wednesday. Bye!"]), beceri="mesajdan ayrıntı")

O("orta", "belge", "Complete the conversation. Write the missing lines.",
  [p("a", "Line (1): Ece refuses the invitation and gives a reason.", "Sorry, I can't. I'm going to my grandparents' house. (Ret 2 + gerekçe 2 puan.)", 4),
   p("b", "Line (2): Yusuf asks about another day.", "What about Sunday? / Are you free on Sunday? (3 puan.)", 3)],
  "Boşluk, önceki ve sonraki satırla uyumlu işlevi taşır.",
  belge=dict(baslik="", satirlar=[["Yusuf", "Would you like to go to the science fair on Saturday?"], ["Ece", "(1) .................................."],
                                  ["Yusuf", "(2) .................................."], ["Ece", "Yes, I'm free on Sunday. Let's go then!"]]), beceri="diyalog tamamlama")

O("zor", "metin", "You borrowed your friend Defne's book last week. Yesterday, you spilled juice on it and now some pages are wet.",
  [p("a", "Write what you say to Defne (3 sentences). Apologize, explain what happened and offer a solution.", "I'm really sorry, Defne. I spilled some juice on your book yesterday. I'll buy you a new one. (Özür 2 + açıklama 3 + çözüm 3 puan.)", 8),
   p("b", "Defne accepts your apology. Write one sentence she might say.", "That's OK. Don't worry about it. / No problem, accidents happen. (2 puan.)", 2)],
  "Özür: özür ifadesi + ne olduğu + telafi önerisi.", beceri="duruma göre özür")

O("orta", "metin", "Read the conversation between two friends.\nMert: Hey Selin, do you want to come to the swimming pool with us tomorrow?\nSelin: Thanks, but I'm afraid I can't. I've got a cold.\nMert: Oh, I'm sorry to hear that. Get well soon!\nSelin: Thank you. Have fun!",
  [p("a", "Write the sentence in which Selin refuses the invitation.", "\"Thanks, but I'm afraid I can't.\" (3 puan.)", 3),
   p("b", "What is Selin's reason?", "She has got a cold / She is ill. (2 puan.)", 2),
   p("c", "What does Mert say to show he cares about Selin?", "\"I'm sorry to hear that. Get well soon!\" (3 puan.)", 3)],
  "Diyalogdaki işlevleri (ret, gerekçe, iyi dilek) ayırt etme.", beceri="işlev bulma")

O("orta", "resim", "Four friends answered Defne's invitation to her party. The pictures show their answers.",
  [p("a", "Write the answer for picture II. Refuse and give the reason in the picture.", "Sorry, I can't come. I have to study for my exam / I have a lot of homework. (Ret 2 + resme uygun gerekçe 2 puan.)", 4),
   p("b", "Write the answer for picture IV. Accept the invitation and use the object in the picture.", "Sure, I'd love to come! I'll bring a present for you. (Kabul 2 + hediye 2 puan.)", 4)],
  "İşaret (✓/✗) kabul ya da reddi, ikon gerekçeyi ya da ayrıntıyı gösterir.",
  g=lambda n: U.gorsel(n, "ING8_E811_G12", [bant(4, 1, 0.16, ["I", "II", "III", "IV"])]), cizim="4 panel: ✓ mutlu, ✗ kitap, ✗ büyükanne, ✓ hediye.", beceri="resimden yanıt yazma")

O("zor", "belge", "Read the poster about a school event. Some information is missing.",
  [p("a", "Write TWO questions to ask the club teacher to learn the missing information.", "What time does the trip start? / How much does it cost? / Where will we meet? (Eksik bilgiye uygun her soru 3 puan.)", 6),
   p("b", "You want to join the trip. Write one sentence to accept the invitation on the poster.", "I'd love to join the trip! / Count me in! (2 puan.)", 2)],
  "Basit bilgi sorma: eksik bilgiye uygun wh- sorusu.",
  belge=dict(baslik="SCIENCE CLUB TRIP", satirlar=["Visit the new Space Museum with the Science Club!", "Day: Saturday, 18 October", "Time: ?", "Meeting place: ?", "Price: ?",
                                                    "Ask Mr. Demir for more information."]), beceri="eksik bilgiyi sorma")


def kur():
    assert len(M) == 15, len(M)
    out = []
    for i, m in enumerate(M, 1):
        g = m["g"](i) if callable(m["g"]) else None
        top = sum(x["puan"] for x in m["parts"])
        d = dict(no=i, soru_kodu=f"ING8_OYSS_E811_{i:02d}", tur="açık uçlu", tip="OYSS" + (" (görselli)" if g else ""), ogrenme_ciktisi=OC,
                 beceri=m["beceri"], zorluk=m["z"], uyaran=m["uyaran"], uyaranlar=[], baglam=True, kok_tipi="olumlu", kok=m["kok"],
                 parts=m["parts"], puan=top, ilke=m["ilke"], sonuc="Bkz. alt maddelerin beklenen yanıtları ve puanlama.", surum=1)
        if m["metin"]: d["metin"] = m["metin"]
        if m["belge"]: d["belge"] = m["belge"]
        if g:
            d["gorsel"] = "gorseller/" + g
            d["cizim"] = dict(tur=m["uyaran"], uretici="vektör kit (Gemini parçası + kod)", tarif=m["cizim"], sizdirma="Görselde cevap yazmaz.", durum="cizildi")
        out.append(d)
    json.dump(dict(kademe="ortaokul", ders="İngilizce", ders_kod="ingilizce", sinif=8, program="2018",
                   baslik="Unit 1 · Friendship · OYSS Havuzu (15)", sinav_profili="ortak sınav", sorular=out),
              open(os.path.join(BURA, "sorular.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("yazıldı:", len(out), "görselli:", sum(1 for d in out if d.get("gorsel")))


if __name__ == "__main__":
    kur()
    import subprocess as _sp; _sp.run([sys.executable, "-I", os.path.join(BURA, "..", "..", "_onarim", "faz2.py"), os.path.basename(os.path.dirname(BURA))])  # 2. aşama düzeltmeleri
