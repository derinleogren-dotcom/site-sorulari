# E8.1.L1 · 50 soru metni (uret.py içinden exec edilir). Her Q: kalıp, zorluk, uyaran, kök, doğru şık, [(çeldirici, gerekçe)×3], ilke, veri, sonuç.
# Görselli sorularda g = lambda n: gorsel(n, taban, [bindirmeler]); grafikler grafik_* ile çizilir.

def agac_gorsel(n, kutular, cikis):
    s = K.Sahne(1600, 1200); s.ekle(K.agac(0, 0, 1600, 1200)); ad = f"{n:02d}"
    yol = os.path.join(GD, ad); s.kaydet(yol)
    if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
    W, H = 1600, 1200; bw, bh = W * 0.2, H * 0.14; ek = []
    lv = [(1, H * 0.08, 1.6), (2, H * 0.36, 1.2), (4, H * 0.64, 0.9)]; k = 0
    for n_, yy, kat in lv:
        for i in range(n_):
            cx = W * (i + 0.5) / n_; w = bw * kat
            ek.append(kutu((cx - w / 2) / W, yy / H, w / W, bh / H, kutular[k], maks=30, ic=0.05)); k += 1
    for j in range(8):
        cx = W * (j + 0.5) / 8
        ek.append(kutu(cx / W - 0.03, 0.93 - 0.04, 0.06, 0.08, str(j + 1), kalin=True, maks=34, ic=0.0))
    etiketle(yol + ".png", yol + ".png", ek)
    return ad + ".png"


def pasta_etiketli(ad, degerler, adlar):
    import math
    s = K.Sahne(1600, 1000); s.ekle(K.pasta(800, 500, 330, degerler)); yol = os.path.join(GD, ad); s.kaydet(yol)
    if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
    top = sum(degerler); a0 = -90; ek = []
    for d, a in zip(degerler, adlar):
        a1 = a0 + 360 * d / top; am = math.radians((a0 + a1) / 2)
        cx, cy = 800 + 200 * math.cos(am), 500 + 200 * math.sin(am)
        ek.append(kutu(cx / 1600 - 0.06, cy / 1000 - 0.05, 0.12, 0.1, f"{round(100 * d / top)}%", kalin=True, maks=60))
        ox, oy = 800 + 470 * math.cos(am), 500 + 430 * math.sin(am)
        ek.append(kutu(ox / 1600 - 0.13, oy / 1000 - 0.06, 0.26, 0.12, a, kalin=True, maks=54))
        a0 = a1
    etiketle(yol + ".png", yol + ".png", ek)
    return ad + ".png"


GUN = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
TAKVIM_BAS = [kutu(0.25 + i * 0.72 / 7, 0.25, 0.72 / 7, 0.07, g, kalin=True, maks=30) for i, g in enumerate(GUN)]
TABLO_AD = [kutu(0.05 + 0.225 * 0.44, 0.05 + (r + 1) * 0.225 + 0.07, 0.12, 0.08, a, kalin=True, maks=34) for r, a in enumerate(["Can", "Elif", "Emre"])]

# ------------------------------------------------------------------ 1–10
Q("K8 Boşluk doldurma", "kolay", "resim",
  "Can is inviting his classmate Elif to his birthday party. Look at the picture.<br>**Which of the following completes Elif's reply?**",
  "That sounds great!",
  [("Sorry, I can't make it.", "Arkasından gelen 'I'd love to' ile çelişir (kabul ↔ ret karıştırma)."),
   ("Yes, I did.", "Geçmiş zaman kısa cevabı; davete yanıt işlevi yok (kalıbı tanımadan seçme)."),
   ("I'm afraid I'm busy.", "Ret kalıbı; balonun devamıyla çelişir.")],
  "Daveti kabul eden kişi önce olumlu bir tepki verir, sonra ayrıntı sorar.", "Elif'in balonu: '______ I'd love to. What time does it start?'",
  "Boşluğa yalnız kabul bildiren 'That sounds great!' uyar.",
  g=lambda n: gorsel(n, "ING8_E811_G01", [balon(*B2[0], "Hi Elif! Would you like to come to my birthday party on Saturday?"),
                                         balon(*B2[1], "______ I'd love to. What time does it start?")]),
  cizim="Okul bahçesinde davetiye tutan Can ve Elif; iki balonda diyalog (Elif'inkinde boşluk).", beceri="diyalogda kabul ifadesini bulma")

Q("K1 Öncüllü", "orta", "resim",
  "Look at the picture and read the conversation at Elif's party.<br>**Elif:** It's a pity Can isn't here.<br>**Emre:** He told me he has a big exam on Monday, so he's studying at the library.<br><br>"
  "I. Can didn't accept Elif's invitation.\nII. Can is having fun with his friends at the party.\nIII. Can gave a reason for not coming.<br>**Which of the statements above are correct?**",
  "I and III",
  [("I only", "III'ü gözden kaçıran öğrenci: Emre gerekçeyi (sınav) açıkça söylüyor."),
   ("II only", "Resmin büyük bölümüne bakıp köşedeki Can'ı partide sanan öğrenci."),
   ("II and III", "Gerekçeyi doğru bulup Can'ın yerini yanlış okuyan öğrenci.")],
  "Davete gelmeyen kişi daveti reddetmiştir; gerekçe diyalogda verilir.", "Köşe çerçevede Can kütüphanede ders çalışıyor; Emre 'he has a big exam… studying at the library' diyor.",
  "I ve III doğru, II yanlış.", kt="öncüllü",
  g=lambda n: gorsel(n, "ING8_E811_G05"), cizim="Salonda doğum günü (Elif, Emre, balon, pasta); köşe çerçevede evde ders çalışan Can.", beceri="diyalog + resimden çıkarım")

Q("K3 Olumsuz kök", "orta", "grafik",
  "Mr. Demir asked the students in 8/A: \"Why did you say no to an invitation last month?\" Each student gave one answer. The chart shows the results.<br>**Which of the following is <u>NOT</u> true according to the chart?**",
  "Visiting relatives was the most common reason for refusing an invitation in 8/A.",
  [("More students refused because of studying than because of sports practice.", "Doğru bilgi: 9 > 7 (çubuk boylarını karşılaştırmayan öğrenci bunu yanlış sanabilir)."),
   ("Only three students said no because they were ill.", "Doğru bilgi: doktor ikonu 3."),
   ("Twenty-five students answered Mr. Demir's question.", "Doğru bilgi: 9+6+3+7 = 25; toplama yapmayan öğrenci şüphelenir.")],
  "Grafikte en uzun çubuk en sık nedeni gösterir.", "Ders çalışma 9, akraba ziyareti 6, hastalık 3, spor antrenmanı 7.",
  "En sık neden ders çalışmadır (9); akraba ziyareti (6) değildir.", kt="olumsuz", uzun=True,
  g=lambda n: grafik_cubuk(f"{n:02d}", [9, 6, 3, 7], ["kitap_yigini", "nine_on_duz", "doktor_on_duz", "futbol_topu"], 10, 5),
  cizim="Sütun grafiği: ders çalışma 9, akraba ziyareti (nine portresi) 6, hastalık (doktor) 3, spor (top) 7; y ekseni 0–10.", beceri="grafik okuma, karşılaştırma")

Q("K6 Eşleştirme", "zor", "resim",
  "Zeynep invited four friends to a picnic. Read their replies and look at the pictures.<br>"
  "1. \"I'd love to come, but our team has a match that afternoon.\"<br>2. \"Sorry, I can't. I have to revise for tomorrow's science test.\"<br>"
  "3. \"I'm afraid I can't. I'm going to see my grandma. She lives alone.\"<br>4. \"Thanks, but I've got an appointment at the hospital.\"<br>"
  "**Which of the following matches the replies with the pictures correctly?**",
  "1 – IV, 2 – I, 3 – II, 4 – III",
  [("1 – IV, 2 – III, 3 – II, 4 – I", "'test' ile 'hospital' gerekçelerini karıştıran öğrenci."),
   ("1 – I, 2 – IV, 3 – II, 4 – III", "'team' sözcüğünü ders grubu sanan öğrenci."),
   ("1 – IV, 2 – I, 3 – III, 4 – II", "'grandma' ile hastane resmini (yaşlı hasta) ilişkilendiren öğrenci.")],
  "Her ret, resimdeki ayırt edici gerekçe nesnesiyle eşleşir.", "I kitaplar, II büyükanne, III hastane, IV futbol sahası.",
  "1 maç–IV, 2 test–I, 3 büyükanne–II, 4 hastane–III.", kt="eşleştirme",
  g=lambda n: gorsel(n, "ING8_E811_G02", [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]),
  cizim="4 panel: ders çalışan Emre, büyükannesi yanında Elif, hastanede Can, maça giden Defne.", beceri="dinlenen gerekçeyi resimle eşleme")

Q("K7 Sıralama", "kolay", "resim",
  "The pictures show what happened between Defne and Emre last week. Read the sentences.<br>"
  "a) \"Here's a small present. I'm really sorry I missed your party.\"<br>b) \"Would you like to come to my party on Friday?\"<br>c) \"Sorry, I can't. My cousins are visiting us that day.\"<br>"
  "**Which order of the sentences matches pictures I, II and III?**",
  "b – c – a",
  [("c – b – a", "Reddi davetten önce koyan öğrenci (diyalog mantığı)."),
   ("b – a – c", "Hediyeli özrü ortaya koyan öğrenci; II'deki çarpı işaretini okumamış."),
   ("a – b – c", "Hediye ile davetiyeyi karıştıran öğrenci.")],
  "Olay sırası: davet → ret → özür.", "I davetiye, II çarpı ve üzgün yüz, III hediye kutusu.", "Sıra b – c – a.", kt="sıralama",
  g=lambda n: gorsel(n, "ING8_E811_G08", [bant(3, 1, 0.14, ["I", "II", "III"])]),
  cizim="3 panel: Defne davetiye uzatıyor; Emre üzgün, çarpı; Emre hediye kutusuyla.", beceri="olay sırası")

Q("K8 Boşluk doldurma", "kolay", "resim",
  "Emre has just come home from school. His mother is offering him something. Look at the picture.<br>**Which of the following completes Emre's answer?**",
  "No, thanks. I'm full.",
  [("Yes, please. I'm starving.", "Devamındaki 'I've just had lunch' ile çelişir."),
   ("Sorry, I'm late.", "Özür kalıbı; ikram yanıtı değildir (işlev karıştırma)."),
   ("Here you are.", "İkram eden kişinin sözü; rolleri karıştırma.")],
  "İkramı reddeden kişi teşekkür eder ve neden söyler.", "Emre'nin balonu: '______ I've just had lunch at school.'", "Uygun yanıt: 'No, thanks. I'm full.'",
  g=lambda n: gorsel(n, "ING8_E811_G06", [balon(*B2[0], "Would you like some orange juice and pizza, Emre?"), balon(*B2[1], "______ I've just had lunch at school.")]),
  cizim="Mutfakta anne meyve suyu ve pizza ikram ediyor; Emre karşısında; iki balon.", beceri="ikramı reddetme")

Q("K10 Hata bulma", "orta", "belge",
  "Read the conversation between Can and his teacher.<br>**Which line does <u>NOT</u> fit the conversation?**",
  "III",
  [("I", "Geç kalan öğrencinin özrü ve gerekçesi; uygun."),
   ("II", "Öğretmenin özrü kabul edip uyarması; uygun."),
   ("IV", "Teşekkür ve söz verme; uygun.")],
  "Diyalogdaki her satır bir öncekine uygun işlevle yanıt verir.", "III: 'Thanks for inviting me, I'd love to come.' Ortada davet yok.",
  "Davet olmadan davete teşekkür eden III uymaz.", kt="olumsuz",
  belge=dict(baslik="In the classroom", satirlar=[["Teacher", "Can, you're late again. The lesson started twenty minutes ago."],
                                                  ["Can", "(I) I'm really sorry, Ms. Aydın. I missed the bus."],
                                                  ["Teacher", "(II) OK, but please try to get up earlier."],
                                                  ["Can", "(III) Thanks for inviting me. I'd love to come."],
                                                  ["Teacher", "Now, sit down and open your books, please."],
                                                  ["Can", "(IV) Thank you. It won't happen again."]]), beceri="diyalogda uymayan satır")

Q("Tip3k Karar", "zor", "resim",
  "This is Elif's plan for next week. Her friend Defne sends her a message:<br>\"Hi Elif! I want to see the new animation film this week. I can go on Wednesday, Friday or Saturday. When are you free?\"<br>"
  "**According to her plan, which reply would Elif most likely send?**",
  "I'm free on Friday, so let's meet in front of the cinema at six. I can't wait!",
  [("Wednesday is perfect for me because I don't have any plans on that day at all.", "Çarşamba hücresinde futbol topu var; takvimi okumayan öğrenci."),
   ("Saturday is fine. I'm not doing anything special at the weekend, so I can come.", "Cumartesi doğum günü hediyesi var; hafta sonunu boş sanan öğrenci."),
   ("Sorry, I can't go out this week. I'm busy every day because of my lessons.", "Salı, cuma ve pazar boş; takvimi yalnız dolu günlerle okuyan öğrenci.")],
  "Davet edilen kişi, önerilen günlerden yalnız boş olanı seçebilir.", "Defne'nin günleri: çarşamba (futbol), cuma (boş), cumartesi (doğum günü).",
  "Ortak boş gün cumadır.", uzun=True,
  g=lambda n: gorsel(n, "ING8_E811_G04", TAKVIM_BAS), cizim="Elif'in haftalık takvimi: Mon gitar, Wed futbol, Thu kitap, Sat hediye; Tue, Fri, Sun boş.", beceri="programa göre karar")

Q("K5 Çok sütunlu", "kolay", "şema",
  "Can, Elif and Emre were invited to three events: a birthday party, a football match and a film. The table shows who accepted (✓) and who refused (✗).<br>**Which of the following is correct?**",
  ["Can", "Emre"],
  [(["Elif", "Emre"], "Elif'in satırını futbol sütununda yanlış okuyan öğrenci."),
   (["Can", "Elif"], "Film sütununda Elif'i ✗ sanan öğrenci."),
   (["Emre", "Can"], "Sütunları yer değiştiren öğrenci.")],
  "Satır kişiyi, sütun daveti gösterir.", "Futbol sütununda ✗ yalnız Can'da; film sütununda ✗ yalnız Emre'de.",
  "Maçı Can, filmi Emre reddetti.", kt="çok sütunlu", sutun=["Refused the football match", "Refused the film"],
  g=lambda n: gorsel(n, "ING8_E811_G09", TABLO_AD), cizim="3×3 tablo: satırlar Can, Elif, Emre; sütunlar pasta, top, bilet; ✓/✗.", beceri="tablodan iki bilgi")

Q("K13 Görüş değerlendirme", "orta", "resim",
  "Look at the picture. Four students made comments about it.<br>**Kerem:** Defne is inviting Can to the cinema.<br>**Ece:** Can is thinking about his studies and the time.<br>"
  "**Yusuf:** Can has already said yes to Defne.<br>**Ayşe:** Defne is apologizing to Can.<br>**Whose comments are correct?**",
  "Kerem and Ece",
  [("Kerem and Yusuf", "Biletleri görüp kabul edildiğini varsayan öğrenci; Can henüz yanıt vermedi."),
   ("Ece and Ayşe", "Defne'nin konuşma balonunu özür sanan öğrenci."),
   ("Yusuf and Ayşe", "Resmi hiç yorumlamayan öğrenci.")],
  "Yorum yalnız resimde görülenle desteklenir.", "Defne iki bilet gösteriyor; Can'ın düşünce balonunda kitaplar ve saat var; Can'ın balonu yok.",
  "Kerem ve Ece doğru.", kt="görüş",
  g=lambda n: gorsel(n, "ING8_E811_G10", [balon(0.03, 0.04, 0.36, 0.2, "I've got two tickets for the film tonight. Do you want to come?")]),
  cizim="Parkta Defne iki bilet gösteriyor; Can'ın düşünce balonunda kitap ve saat.", beceri="resme dayalı yorum değerlendirme")

# ------------------------------------------------------------------ 11–20
Q("K12 Dallanmış ağaç", "zor", "şema",
  "Read the conversation. Start at the top box and follow the boxes. Go <b>left</b> if the sentence is <b>True</b> and <b>right</b> if it is <b>False</b>.<br>"
  "**Zeynep:** Hi Ece, would you like to come to the science museum with us on Sunday?<br>**Ece:** I'd love to, but I'm going to my cousin's wedding on Sunday. How about Saturday?<br>"
  "**Zeynep:** Sorry, we can't change the day. Maybe next time!<br>**Which exit do you reach?**",
  "3",
  [("1", "İkinci kutuda 'Ece accepts' cümlesini doğru sayan öğrenci ('I'd love to' ile yetinmiş)."),
   ("4", "Son kutuda Ece'nin başka gün önermesini yanlış sayan öğrenci."),
   ("6", "İlk kutuyu yanlış sayan öğrenci (müze daveti var).")],
  "Her kutuda tek bir bilgiyi diyalogla karşılaştır.", "Zeynep davet ediyor (D) → Ece kabul etmiyor (Y) → Ece başka gün öneriyor (D).",
  "Sol, sağ, sol yolu 3. çıkışa varır.",
  g=lambda n: agac_gorsel(n, ["Zeynep invites Ece to a museum.", "Ece accepts the invitation.", "The museum trip is on Saturday.",
                              "Ece goes to the museum.", "Ece suggests another day.", "Zeynep agrees to change the day.", "Ece is going to a party."], 8),
  cizim="Dallanmış ağaç: 1 + 2 + 4 kutu, 8 çıkış; kutularda doğru/yanlış cümleleri.", beceri="diyalogdan doğru/yanlış zinciri")

Q("K9 D/Y dizisi", "zor", "grafik",
  "Defne invited 40 classmates to her end-of-term party. The chart shows their answers.<br>"
  "1. Half of the classmates accepted the invitation.<br>2. Twelve classmates refused the invitation.<br>3. More classmates refused than accepted.<br>4. Eight classmates haven't answered yet.<br>"
  "**Which of the following shows True (T) and False (F) for the sentences in order?**",
  "T – T – F – T",
  [("T – F – F – T", "%30'u 40 üzerinden hesaplamayan öğrenci (12)."),
   ("F – T – F – T", "%50'yi 'yarısı' ile eşleştirmeyen öğrenci."),
   ("T – T – T – F", "Ret ve kabul dilimlerini karıştıran öğrenci.")],
  "Yüzdeyi kişi sayısına çevir: 40 × yüzde.", "Kabul %50 = 20, ret %30 = 12, yanıtsız %20 = 8.", "Sıra: D, D, Y, D.", kt="D/Y dizisi",
  g=lambda n: pasta_etiketli(f"{n:02d}", [50, 30, 20], ["Accepted", "Refused", "No answer yet"]),
  cizim="Daire grafiği: accepted %50, refused %30, no answer yet %20.", beceri="daire grafiğinden hesap")

Q("Görsel seçenek", "kolay", "resim",
  "**Ali:** Would you like to come to my house this afternoon? We can play chess.<br>**Ece:** I'm sorry, I can't. I'm visiting my grandmother this afternoon.<br>**Which picture shows Ece's answer?**",
  "III",
  [("I", "Tik ve mutlu yüz kabul gösterir."), ("II", "Ret doğru ama gerekçe (kitaplar) yanlış."), ("IV", "Tik ve hediye kabul gösterir.")],
  "Yanıtta iki bilgi aranır: ret mi kabul mü, gerekçe ne?", "Ece reddediyor (✗), gerekçe büyükanne.", "III: çarpı + büyükanne.", kt="görsel seçenek",
  g=lambda n: gorsel(n, "ING8_E811_G12", [bant(4, 1, 0.16, ["I", "II", "III", "IV"])]),
  cizim="4 panel: tik+mutlu yüz, çarpı+kitaplar, çarpı+büyükanne, tik+hediye.", beceri="yanıtı resimle eşleme")

Q("Görsel seçenek", "kolay", "resim",
  "**Emre:** We're having a small party for Zeynep's birthday on Sunday. Can you join us?<br>**Kerem:** Of course! I'd love to come. I'll bring a present for her.<br>**Which picture shows Kerem's answer?**",
  "IV",
  [("I", "Kabul doğru ama hediye ayrıntısı eksik."), ("II", "Ret resmi."), ("III", "Ret resmi.")],
  "Kabul resimleri arasında ayırt edici ayrıntıya bak.", "Kerem kabul ediyor ve hediye getireceğini söylüyor.", "IV: tik + hediye.", kt="görsel seçenek",
  g=lambda n: gorsel(n, "ING8_E811_G12", [bant(4, 1, 0.16, ["I", "II", "III", "IV"])]),
  cizim="Aynı 4 panel (tik+mutlu, çarpı+kitap, çarpı+büyükanne, tik+hediye).", beceri="ayrıntı ile ayırt etme")

Q("K3 Olumsuz kök", "orta", "resim",
  "Look at the picture and read the conversation.<br>**Can:** We've got a football match on Saturday at two. Will you join us, Emre?<br>**Elif:** And my birthday party is on Saturday afternoon too! You must come!<br>"
  "**Emre:** Oh no! I don't want to miss either of them. Let me talk to my mum. I'll call you tonight.<br>**Which of the following is <u>NOT</u> true?**",
  "Emre refuses both invitations at once because he is too busy at the weekend.",
  [("Emre has got two invitations for the same day.", "Doğru: maç ve parti ikisi de cumartesi."),
   ("Emre hasn't made his final decision yet.", "Doğru: 'I'll call you tonight.'"),
   ("Elif's birthday party and the match are both on Saturday afternoon.", "Doğru: 'at two' ve 'Saturday afternoon'.")],
  "Kararsız kişi ne kabul eder ne reddeder; yanıtı erteler.", "Düşünce balonunda top ve pasta; Emre 'I'll call you tonight' diyor.",
  "Emre iki daveti de reddetmedi.", kt="olumsuz", uzun=True,
  g=lambda n: gorsel(n, "ING8_E811_G13"), cizim="Emre ortada, düşünce balonunda top ve pasta; iki yanında Can ve Elif.", beceri="kararsızlığı anlama")

Q("K2 En uygun", "kolay", "resim",
  "Elif is at the school library with some books. Look at the picture.<br>**What is Elif most likely asking the librarian?**",
  "How long can I keep these books?",
  [("Can I borrow your pen, please?", "Görevlinin yanıtı süre bildiriyor; kalem sorusuyla ilgisiz."),
   ("Where is the school library?", "Elif zaten kütüphanede."),
   ("Would you like to read this book?", "İkram/öneri kalıbı; bilgi sorma değil.")],
  "Soru, alınan yanıtın türünü belirler (süre → How long).", "Görevli: 'You can keep them for two weeks.'", "Elif süre soruyor.",
  g=lambda n: gorsel(n, "ING8_E811_G14", [balon(*B2[0], "Excuse me. ______?"), balon(*B2[1], "You can keep them for two weeks.")]),
  cizim="Kütüphanede Elif ve görevli; masada kitap yığını; iki balon.", beceri="basit bilgi sorma")

Q("K8 Boşluk doldurma", "orta", "resim",
  "Defne is offering Can something to eat in the school canteen. Look at what Can is thinking about his lunch.<br>**Which of the following is Can's most suitable reply?**",
  "No, thank you. I've just eaten some pizza, so I'm really full now.",
  [("Yes, please! I haven't eaten anything since breakfast, and I'm so hungry.", "Düşünce balonundaki tok yüz ve pizzayla çelişir."),
   ("Sorry, I can't come to your party on Sunday because I'm visiting my aunt.", "Ortada davet yok; ret kalıbını yanlış yerde kullanma."),
   ("Thanks a lot, but I don't like pizza at all. Can I have a sandwich instead?", "Pizza ikram edilmiyor; resmi ters okuma.")],
  "İkram reddedilirken teşekkür ve gerekçe verilir.", "Defne sandviç ve süt ikram ediyor; Can'ın düşüncesinde mutlu yüz + pizza dilimi (yedi, doydu).",
  "Uygun yanıt: tok olduğunu söyleyen ret.", uzun=True,
  g=lambda n: gorsel(n, "ING8_E811_G15", [balon(0.03, 0.04, 0.36, 0.2, "Would you like a sandwich and some milk, Can?")]),
  cizim="Kantinde Defne sandviç ve süt uzatıyor; Can'ın düşüncesinde mutlu yüz ve pizza dilimi.", beceri="ikramı gerekçeyle reddetme")

Q("K2 En uygun", "kolay", "resim",
  "Look at the picture and read Elif's reply.<br>**What did Can most likely say to Elif?**",
  "Would you like to come to my birthday party on Saturday?",
  [("I'm sorry I broke your new bike yesterday.", "Özür; Elif'in davete teşekkürüyle uyuşmaz."),
   ("What time does the wedding start?", "Düğün Elif'in gerekçesi; Can'ın sorusu değil."),
   ("Can I borrow your notebook for the weekend?", "İstek kalıbı; 'Thanks for the invitation' ile uyuşmaz.")],
  "Yanıttaki 'Thanks for the invitation' önceki cümlenin davet olduğunu gösterir.", "Can'ın elinde davetiye; Elif reddediyor.", "Can davet etti.",
  g=lambda n: gorsel(n, "ING8_E811_G01", [balon(*B2[0], "______"), balon(*B2[1], "Thanks for the invitation, but I'm going to my cousin's wedding on Saturday.")]),
  cizim="G01 sahnesi; Can'ın balonu boş, Elif'in balonunda ret.", beceri="yanıttan soruyu bulma")

Q("K1 Öncüllü", "orta", "resim",
  "This is Elif's plan for next week.<br>I. Elif has a guitar lesson at the beginning of the week.\nII. Elif is free on Thursday.\nIII. Elif has a plan on Saturday.<br>**Which of the statements are correct according to the plan?**",
  "I and III",
  [("I only", "Cumartesi hediyesini plan saymayan öğrenci."), ("II and III", "Perşembe kitabını boş gün sanan öğrenci."), ("I, II and III", "Takvimi gözden geçirmeden hepsini doğru sayan öğrenci.")],
  "Takvimde ikonlu gün doludur.", "Mon gitar, Thu kitap, Sat hediye.", "I ve III doğru.", kt="öncüllü",
  g=lambda n: gorsel(n, "ING8_E811_G04", TAKVIM_BAS), cizim="Elif'in takvimi (Q8 ile aynı).", beceri="programı okuma")

Q("K6 Eşleştirme", "kolay", "belge",
  "Defne is texting Can. Two of Can's messages are missing.<br>a) Sorry, I can't. I'm busy.<br>b) Yes, I am. Why?<br>c) Sounds fun! See you there.<br>d) No, thanks. I'm full.<br>**Which replies go in gaps (1) and (2)?**",
  "(1) b, (2) c",
  [("(1) a, (2) c", "'Are you free?' sorusuna ret veren ama sonra kabul eden tutarsız seçim."),
   ("(1) b, (2) d", "İkram reddini davete yanıt sanma."),
   ("(1) c, (2) b", "Yanıtları yer değiştirme.")],
  "Her mesaj bir öncekinin sorusuna yanıt verir.", "Defne: 'Are you free tomorrow afternoon?' → (1); 'Let's go to the science fair… It starts at 3.' → (2).",
  "(1) b, (2) c.", kt="eşleştirme",
  g=lambda n: sohbet_genis(n, "defne", "can", [("sol", "Hi Can! Are you free tomorrow afternoon?"), ("sag", "(1) ......................"),
                                                 ("sol", "Great! Let's go to the science fair together. It starts at 3."), ("sag", "(2) ......................")]),
  cizim="Mesajlaşma penceresi: solda Defne (portre), sağda Can; Defne'nin 2 mesajı, Can'ın 2 boş mesajı.", beceri="mesaj ↔ yanıt")

# ------------------------------------------------------------------ 21–30
Q("K5 Çok sütunlu", "zor", "şema",
  "Look at the table about three friends' answers to three invitations again.<br>**Which of the following is correct?**",
  ["Elif", "the football match and the film"],
  [(["Elif", "the birthday party and the film"], "Elif'in reddettiği daveti kabul edilenler arasında sayan öğrenci."),
   (["Can", "the birthday party and the film"], "Satırları karıştıran öğrenci; Can partiyi kabul etti."),
   (["Emre", "the birthday party and the football match"], "Emre filmi reddetti, partiyi değil.")],
  "Önce ✗ olan kişiyi bul, sonra aynı satırdaki ✓'leri oku.", "Pasta sütununda ✗ yalnız Elif'te; Elif'in satırında top ve bilet ✓.",
  "Partiyi Elif reddetti; maçı ve filmi kabul etti.", kt="çok sütunlu", sutun=["Who refused the birthday party?", "What did he/she accept?"],
  g=lambda n: gorsel(n, "ING8_E811_G09", TABLO_AD), cizim="Q9 tablosu.", beceri="tablodan iki aşamalı bilgi")

Q("K9 D/Y dizisi", "orta", "resim",
  "Look at the picture and read the conversation at the picnic.<br>**Elif:** Where's Can? He's late again.<br>**Defne:** He texted me. He said sorry, the bus was late.<br><br>"
  "1. Two friends are sitting at the picnic table.<br>2. There is some fruit juice on the table.<br>3. Can is late because of the bus.<br>4. Emre is apologizing to his friends.<br>"
  "**Which of the following shows True (T) and False (F) for the sentences in order?**",
  "T – T – T – F",
  [("T – F – T – F", "Masadaki meyve suyunu görmeyen öğrenci."),
   ("F – T – T – F", "Ayakta duran Emre'yi oturuyor sanan öğrenci."),
   ("T – T – F – T", "Özrü Can yerine Emre'ye bağlayan öğrenci.")],
  "Her cümleyi resim ya da diyalogla tek tek karşılaştır.", "Elif ve Defne oturuyor; masada meyve suyu; Can otobüs yüzünden geç; özür dileyen Can.",
  "Sıra: D, D, D, Y.", kt="D/Y dizisi",
  g=lambda n: gorsel(n, "ING8_E811_G11"), cizim="Parkta piknik masası: Emre ayakta, Elif ve Defne oturuyor; meyve sepeti, sandviç, meyve suyu; Can yürüyerek geliyor.", beceri="resim + diyalog D/Y")

Q("K10 Hata bulma", "orta", "belge",
  "Defne and Can are texting. Read the messages.<br>**Which message does <u>NOT</u> fit the conversation?**",
  "(4)",
  [("(1)", "Davet; sohbetin başlangıcı olarak uygun."), ("(2)", "Gerekçeli ret; uygun."), ("(3)", "Reddi anlayışla karşılama; uygun.")],
  "Reddedilen davetten sonra buluşma onayı gelmez.", "(2) Can reddediyor; (4) 'See you at the park at five then!' diyor.", "(4) uymaz.", kt="olumsuz",
  g=lambda n: sohbet_genis(n, "defne", "can", [("sol", "(1) Hi Can! Would you like to come to the park with me after school?"), ("sag", "(2) I'd love to, but I can't. I have a guitar lesson."),
                                                 ("sol", "(3) That's OK. Maybe another time."), ("sag", "(4) Great! See you at the park at five then!")]),
  cizim="Mesajlaşma penceresi: Defne (sol) ve Can (sağ), 4 numaralı mesaj.", beceri="tutarsız mesajı bulma")

Q("K7 Sıralama", "kolay", "belge",
  "The sentences of a phone conversation are mixed up.<br>I. Oh, what a pity! Maybe we can go next week.<br>II. Hi Ali, would you like to go to the cinema on Saturday?<br>"
  "III. Sure! Next Saturday is fine for me.<br>IV. Sorry, Zeynep. I can't. I'm going to my uncle's house.<br>**Which is the correct order?**",
  "II – IV – I – III",
  [("II – I – IV – III", "Üzüntü ifadesini retten önce koyan öğrenci."),
   ("IV – II – I – III", "Yanıtı davetten önce koyan öğrenci."),
   ("II – IV – III – I", "Yeni öneriyi kabulden sonra koyan öğrenci.")],
  "Davet → ret ve gerekçe → üzüntü ve yeni öneri → kabul.", "II davet, IV ret, I öneri, III kabul.", "II – IV – I – III.", kt="sıralama", beceri="diyalog sıralama")

Q("K5 Çok sütunlu", "zor", "tablo",
  "Kerem is asking his friends about their weekend plans. Read the table.<br>Kerem wants to invite one friend to his house on <b>Saturday morning</b> and another friend to the swimming pool on <b>Sunday afternoon</b>.<br>"
  "**Which of the following is correct?**",
  ["Ece", "Ali"],
  [(["Yusuf", "Ali"], "Yusuf cumartesi sabahı dişçide; sabah/öğleden sonra ayrımını kaçıran öğrenci."),
   (["Ece", "Zeynep"], "Zeynep pazar öğleden sonra kursta."),
   (["Ali", "Ece"], "Ece pazar öğleden sonra büyükannesinde; sütunları karıştırma.")],
  "Davet edilecek kişi o zaman diliminde boş olmalıdır.", "Cumartesi sabahı boş: Ece. Pazar öğleden sonra boş: Ali.",
  "Ece ve Ali.", kt="çok sütunlu", sutun=["Saturday morning", "Sunday afternoon"],
  tablo=dict(baslik=["Name", "Saturday morning", "Saturday afternoon", "Sunday morning", "Sunday afternoon"],
             satirlar=[["Ece", "free", "football practice", "free", "visit grandma"], ["Yusuf", "dentist", "free", "free", "free"],
                       ["Zeynep", "piano lesson", "free", "free", "art course"], ["Ali", "shopping with mum", "free", "football match", "free"]]),
  beceri="tablodan iki koşullu seçim")

Q("K8 Boşluk doldurma", "kolay", "belge",
  "Read the conversation.<br>**Which of the following completes the conversation?**",
  "My phone was broken, so I couldn't answer.",
  [("Would you like to call me tonight?", "Davet/istek; özrün gerekçesi değil."),
   ("Thanks for calling me back.", "Teşekkür; özürle başlayan cümleyi tamamlamaz."),
   ("I'm going to call you yesterday.", "Zaman uyumsuzluğu (going to + yesterday).")],
  "Özür dileyen kişi gerekçe verir.", "Selin: 'I'm sorry I didn't call you back yesterday. ______' / Mert: 'Oh, no problem!'", "Gerekçe: telefon bozuktu.",
  belge=dict(baslik="", satirlar=[["Selin", "Hi Mert! I'm sorry I didn't call you back yesterday. ______"], ["Mert", "Oh, no problem! Is it OK now?"], ["Selin", "Yes, my dad fixed it this morning."]]),
  beceri="özür + gerekçe")

Q("K2 En uygun", "orta", "resim",
  "Look at the picture. Can is late for class and the teacher replies to him.<br>**What did Can most likely say to his teacher?**",
  "I'm sorry I'm late. I missed the school bus this morning, so I walked.",
  [("Would you like to join our school trip to the museum next week?", "Davet; öğretmenin yanıtıyla uyuşmaz."),
   ("Thank you very much for your help with my homework yesterday.", "Teşekkür; 'don't be late again' yanıtını açıklamaz."),
   ("Sorry, but I can't come to class today because I'm ill.", "Can sınıfın kapısında; gelmemeyi bildiren cümle resimle çelişir.")],
  "Öğretmenin 'don't be late again' yanıtı, önceki cümlenin geç kalma özrü olduğunu gösterir.", "Can kapıda, öğretmen 'That's all right, but don't be late again'.",
  "Can geç kaldığı için özür diliyor.", uzun=True,
  g=lambda n: gorsel(n, "ING8_E811_G07", [balon(0.02, 0.04, 0.33, 0.2, "______"), balon(0.66, 0.04, 0.32, 0.2, "That's all right, but don't be late again, please.")]),
  cizim="Sınıf kapısında Can, karşısında öğretmen; duvar saati; iki balon.", beceri="yanıttan özrü bulma")

Q("K1 Öncüllü", "zor", "belge",
  "Ayşe is calling the science centre. Read the conversation.<br>"
  "I. The science centre is open on Mondays.\nII. Ayşe will pay less because she is a student.\nIII. The planetarium show starts after the centre opens.<br>**Which of the statements are correct?**",
  "II and III",
  [("I only", "'except Mondays' ifadesini kaçıran öğrenci."), ("I and II", "Pazartesi bilgisini ters okuyan öğrenci."), ("I, II and III", "Tüm bilgileri doğru sayan dikkatsiz okuma.")],
  "Basit bilgi sorma diyaloglarında her yanıt tek bir bilgi verir.", "Open every day except Mondays; students pay half price; opens at 9, show at 11.",
  "II ve III doğru, I yanlış.", kt="öncüllü",
  belge=dict(baslik="On the phone", satirlar=[["Ayşe", "Hello. Can I ask a few questions about the science centre?"], ["Officer", "Of course."],
                                             ["Ayşe", "Is it open every day?"], ["Officer", "Yes, every day except Mondays, from 9 a.m. to 5 p.m."],
                                             ["Ayşe", "How much is a ticket? I'm a student."], ["Officer", "Students pay half price. And don't miss the planetarium show at 11."]]),
  beceri="bilgi sorma diyaloğundan çıkarım")

Q("K3 Olumsuz kök", "kolay", "resim",
  "Four friends refused Zeynep's invitation. Look at the pictures.<br>**Which reason is <u>NOT</u> shown in the pictures?**",
  "Sorry, I have to help my father in his shop this afternoon.",
  [("I'm sorry, but I've got an exam tomorrow, so I have to study.", "I. resimde ders çalışma var."),
   ("I can't come because I'm visiting my grandmother today.", "II. resimde büyükanne var."),
   ("Our team is playing a football match, so I can't join you.", "IV. resimde futbol sahası var.")],
  "Resimlerde görülen gerekçeleri tek tek eşle; dışarıda kalanı bul.", "Resimler: ders, büyükanne, hastane, maç.", "Dükkânda yardım resimde yok.", kt="olumsuz", uzun=True,
  g=lambda n: gorsel(n, "ING8_E811_G02", [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]), cizim="Q4 ile aynı 4 panel.", beceri="gerekçeleri resimle doğrulama")

Q("K6 Eşleştirme", "orta", "belge",
  "Match the sentences (1–4) with their purposes (a–d).<br>1. \"I'm terribly sorry. I forgot to bring your book.\"<br>2. \"Do you know what time the concert starts?\"<br>"
  "3. \"Thanks, I'd be happy to come.\"<br>4. \"I'm afraid I can't. I have to look after my little sister.\"<br>a) accepting an invitation  b) refusing an invitation  c) apologizing  d) making an inquiry<br>"
  "**Which of the following is correct?**",
  "1 – c, 2 – d, 3 – a, 4 – b",
  [("1 – b, 2 – d, 3 – a, 4 – c", "'sorry' sözcüğü geçtiği için 1'i ret sanan öğrenci."),
   ("1 – c, 2 – a, 3 – d, 4 – b", "Soru cümlesini davet sanan öğrenci."),
   ("1 – c, 2 – d, 3 – b, 4 – a", "'I'd be happy' ile 'I'm afraid' kalıplarını karıştıran öğrenci.")],
  "Kalıp işlevi belirler: I'm sorry I… (özür), Do you know…? (bilgi), I'd be happy to (kabul), I'm afraid I can't (ret).",
  "1 özür, 2 bilgi sorma, 3 kabul, 4 ret.", "1–c, 2–d, 3–a, 4–b.", kt="eşleştirme", beceri="işlev tanıma")

# ------------------------------------------------------------------ 31–40
Q("K2 En uygun", "orta", "resim",
  "Look at the picture. Defne is inviting Can, but Can can't go.<br>**Which of the following is Can's most suitable reply?**",
  "Thanks, but I can't. I have to study for tomorrow's exam, and it's getting late.",
  [("Sure! What time does the film start? I'll meet you at the cinema.", "Kabul; düşünce balonuyla ve 'can't go' bilgisiyle çelişir."),
   ("Sorry, I'm late. The bus didn't come, so I had to walk all the way.", "Geç kalma özrü; davete yanıt değil."),
   ("Thanks, but I've already seen this film twice with my cousins.", "Ret ama gerekçe resimde yok (kitap ve saat).")],
  "Ret, düşünce balonundaki gerekçeyle desteklenmelidir.", "Can'ın düşüncesinde kitaplar ve saat.", "Ders çalışma ve saat gerekçeli ret uygundur.", uzun=True,
  g=lambda n: gorsel(n, "ING8_E811_G10", [balon(0.03, 0.04, 0.36, 0.2, "Would you like to come to the cinema with me tonight?")]),
  cizim="Q10 sahnesi; Defne'nin balonunda davet.", beceri="resme uygun ret")

Q("K8 Boşluk doldurma", "kolay", "resim",
  "Elif is asking the librarian a question. Look at the picture.<br>**Which of the following completes Elif's question?**",
  "where is the science section",
  [("how long can I keep it", "Yanıt yer bildiriyor; süre sorusu uymaz."),
   ("would you like a book", "İkram kalıbı."),
   ("when does the library close", "Yanıt saat değil yer bildiriyor.")],
  "Yanıttaki bilgi türü soru sözcüğünü belirler.", "Görevli: 'It's on the second floor, next to the computer room.'", "Yer → where.",
  g=lambda n: gorsel(n, "ING8_E811_G14", [balon(*B2[0], "Excuse me, ______?"), balon(*B2[1], "It's on the second floor, next to the computer room.")]),
  cizim="Q16 kütüphane sahnesi; yeni balon metinleri.", beceri="bilgi sorma (wh-)")

Q("K1 Öncüllü", "orta", "resim",
  "Look at the picture and read the conversation.<br>**Elif:** Can, you're late! We've already started eating.<br>**Can:** Sorry, guys. My mum asked me to take my little brother to his friend's house.<br>**Defne:** No worries. Have some juice!<br>"
  "I. Can apologizes for being late.\nII. Can's mother is at the picnic too.\nIII. Defne offers Can a drink.<br>**Which of the statements are correct?**",
  "I and III",
  [("I only", "'Have some juice' ikramını kaçıran öğrenci."), ("II and III", "'My mum asked me' cümlesinden annenin pikniğe geldiğini çıkaran öğrenci."), ("I, II and III", "Resimde anne olmadığını kontrol etmeyen öğrenci.")],
  "Öncülü resim ve diyalogla doğrula.", "Can özür diliyor; resimde anne yok; Defne meyve suyu ikram ediyor.", "I ve III.", kt="öncüllü",
  g=lambda n: gorsel(n, "ING8_E811_G11"), cizim="Q22 piknik sahnesi.", beceri="özür ve ikramı tanıma")

Q("K3 Olumsuz kök", "kolay", "resim",
  "Look at the picture and read the speech bubbles.<br>**Which of the following is <u>NOT</u> correct?**",
  "Emre accepts the pizza and starts eating it immediately.",
  [("Emre's mother offers him something to eat.", "Doğru: anne pizza ikram ediyor."),
   ("Emre refuses the offer politely.", "Doğru: 'Thanks, Mum, but…'"),
   ("Emre wants to eat the pizza later.", "Doğru: 'Can I have some later?'")],
  "Kibar ret: teşekkür + gerekçe + erteleme.", "Emre: 'Thanks, Mum, but I'm not hungry now. Can I have some later?'", "Emre hemen yemiyor.", kt="olumsuz",
  g=lambda n: gorsel(n, "ING8_E811_G06", [balon(*B2[0], "Emre, would you like some pizza? I've just made it."), balon(*B2[1], "Thanks, Mum, but I'm not hungry now. Can I have some later?")]),
  cizim="Q6 mutfak sahnesi; yeni balonlar.", beceri="ikram ve kibar ret")

Q("K13 Görüş değerlendirme", "zor", "grafik",
  "The chart shows how many invitations four friends accepted this term. Four students commented on it.<br>**Ece:** Ali accepted the most invitations.<br>**Kerem:** Can accepted half as many invitations as Zeynep.<br>"
  "**Yusuf:** Defne accepted more invitations than Ali.<br>**Ayşe:** Zeynep and Can together accepted as many invitations as Ali.<br>**Whose comments are correct?**",
  "Ece, Kerem and Ayşe",
  [("Ece and Yusuf", "Defne ile Ali çubuklarını karıştıran öğrenci."),
   ("Kerem and Yusuf", "En yüksek çubuğu Defne sanan öğrenci."),
   ("Ece and Kerem", "Toplama gerektiren Ayşe'nin yorumunu hesaplamayan öğrenci.")],
  "Her yorumu grafikteki sayılarla tek tek sına.", "Ali 6, Zeynep 4, Can 2, Defne 5.", "Ece (6 en çok), Kerem (2 = 4'ün yarısı), Ayşe (4+2 = 6) doğru; Yusuf yanlış.", kt="görüş",
  g=lambda n: grafik_cubuk(f"{n:02d}", [6, 4, 2, 5], ["ali_on_duz", "zeynep_on_duz", "can_on_duz", "defne_on_duz"], 8, 4, adlar=["Ali", "Zeynep", "Can", "Defne"]),
  cizim="Sütun grafiği (portre ikonlu): Ali 6, Zeynep 4, Can 2, Defne 5; y ekseni 0–8.", beceri="grafikle yorum sınama")

Q("K3 Olumsuz kök", "kolay", "şema",
  "Look at the table about Can, Elif and Emre's answers to three invitations.<br>**Which of the following is <u>NOT</u> true?**",
  "Emre accepted all three invitations.",
  [("Can said yes to the birthday party.", "Doğru: Can satırında pasta ✓."), ("Elif accepted the invitation to the film.", "Doğru: Elif satırında bilet ✓."),
   ("Each friend refused one invitation.", "Doğru: her satırda tek ✗.")],
  "Tabloda ✗ ret demektir.", "Emre satırında bilet ✗.", "Emre üç daveti de kabul etmedi.", kt="olumsuz",
  g=lambda n: gorsel(n, "ING8_E811_G09", TABLO_AD), cizim="Q9 tablosu.", beceri="tablo okuma")

Q("K7 Sıralama", "orta", "belge",
  "Put the sentences in order to make a conversation.<br>I. That's very kind of you. Thanks!<br>II. I'm so sorry, Yusuf. I lost the book you gave me.<br>III. Don't worry. I'll buy you a new one tomorrow.<br>"
  "IV. Oh no! I needed it for my homework.<br>**Which is the correct order?**",
  "II – IV – III – I",
  [("II – III – IV – I", "Telafi teklifini tepkiden önce koyan öğrenci."), ("IV – II – III – I", "Tepkiyi özürden önce koyan öğrenci."), ("II – IV – I – III", "Teşekkürü teklif gelmeden koyan öğrenci.")],
  "Özür diyaloğu: özür → tepki → telafi teklifi → teşekkür.", "II özür, IV tepki, III teklif, I teşekkür.", "II – IV – III – I.", kt="sıralama", beceri="özür diyaloğu sırası")

Q("K10 Hata bulma", "zor", "resim",
  "Look at the picture of Elif's birthday party and read the conversation.<br>(I) **Elif:** Thanks for coming, Emre!<br>(II) **Emre:** Happy birthday! I hope you like the cake.<br>"
  "(III) **Elif:** Can is here too. He's in the kitchen.<br>(IV) **Emre:** Really? He told me he couldn't come because of his exam.<br>**Which line does <u>NOT</u> match the picture?**",
  "III",
  [("I", "Elif ve Emre partide; uygun."), ("II", "Masada pasta var; uygun."), ("IV", "Can'ın sınav gerekçesi köşe resimle uyumlu.")],
  "Diyalog satırını resimdeki bilgiyle karşılaştır.", "Köşe çerçevede Can kütüphanede ders çalışıyor.", "Can partide değil; III uymaz.", kt="olumsuz",
  g=lambda n: gorsel(n, "ING8_E811_G05"), cizim="Q2 parti sahnesi.", beceri="resimle çelişen satır")

Q("K9 D/Y dizisi", "orta", "grafik",
  "Ms. Kaya asked the students in 8/D why they were late for school last month. Each late student gave one reason and apologized to her. The chart shows the results.<br>"
  "1. The most common reason was oversleeping.<br>2. Eight students were late because they missed the bus.<br>3. The rain made more students late than the traffic did.<br>4. Twenty-eight students were late in total.<br>"
  "**Which of the following shows True (T) and False (F) in order?**",
  "T – T – F – T",
  [("T – F – F – T", "Otobüs çubuğunu 6 okuyan öğrenci."), ("T – T – T – F", "Yağmur ve trafik çubuklarını karıştıran, toplamı hesaplamayan öğrenci."), ("F – T – F – T", "En uzun çubuğu otobüs sanan öğrenci.")],
  "Çubukları karşılaştır ve topla.", "Uyuyakalma 10, otobüs 8, yağmur 4, trafik 6.", "D, D, Y (4 < 6), D (10+8+4+6 = 28).", kt="D/Y dizisi",
  g=lambda n: grafik_cubuk(f"{n:02d}", [8, 10, 4, 6], ["okul_servisi", "saat_duvar", "yagmur_bulutu", "trafik_isigi"], 12, 6),
  cizim="Sütun grafiği: kaçırılan servis 8, uyuyakalma (saat) 10, yağmur 4, trafik 6; y ekseni 0–12.", beceri="grafikten D/Y")

Q("K2 En uygun", "orta", "metin",
  "Your friend Ece has invited you to her pyjama party tonight. But you have a terrible cold and a high temperature.<br>**What is the most suitable thing to say to Ece?**",
  "Thank you for inviting me, Ece, but I'm ill in bed. I hope you all have a great time.",
  [("I'd love to come! I'll bring some snacks and my favourite films for all of us.", "Kabul; hasta olma durumuyla çelişir."),
   ("I'm sorry I didn't come to your party last week. I had too much homework to do.", "Geçmiş olay için özür; şimdiki davete yanıt değil."),
   ("Do you know where the pyjama party is? I want to ask my mum to take me there.", "Bilgi sorma; gitmeye niyetli, durumla çelişir.")],
  "Kibar ret: teşekkür + özür/gerekçe + iyi dilek.", "Hasta ve ateşli; davet bu gece.", "Teşekkür edip hastalık nedeniyle reddeden cümle uygundur.", uzun=True, beceri="duruma uygun ret")

# ------------------------------------------------------------------ 41–50
Q("K8 Boşluk doldurma", "kolay", "belge",
  "Read the conversation at the cinema.<br>**Which of the following completes the conversation?**",
  "What time does the next film start?",
  [("Would you like some popcorn?", "Görevlinin yanıtı saat bildiriyor; ikram uymaz."),
   ("How much is the popcorn?", "Yanıt fiyat değil saat."),
   ("Where is the cinema?", "Kişi zaten sinemada.")],
  "Yanıtta saat bilgisi var → What time…?", "Officer: 'At 4:30. You have twenty minutes.'", "Saat sorusu.",
  belge=dict(baslik="", satirlar=[["Emre", "Excuse me. ______"], ["Officer", "At 4:30. You have twenty minutes."], ["Emre", "Great, two tickets, please."]]), beceri="bilgi sorma")

Q("K6 Eşleştirme", "zor", "resim",
  "Four friends answered an invitation. Look at the pictures (I–IV) and read their answers.<br>1. \"Sure! I'll bring a gift for you.\"<br>2. \"Sorry, my grandma is coming to stay with us.\"<br>"
  "3. \"Yes, of course! I'm really happy for you.\"<br>4. \"I can't, sorry. I have a lot of homework.\"<br>**Which of the following is correct?**",
  "1 – IV, 2 – III, 3 – I, 4 – II",
  [("1 – I, 2 – III, 3 – IV, 4 – II", "İki kabul resmini ayırt etmeyen öğrenci (hediye ayrıntısı)."),
   ("1 – IV, 2 – II, 3 – I, 4 – III", "İki ret resmini karıştıran öğrenci."),
   ("1 – IV, 2 – III, 3 – II, 4 – I", "Kabul ve ret işaretlerini karıştıran öğrenci.")],
  "Önce işarete (✓/✗), sonra ikona bak.", "I ✓ mutlu, II ✗ kitaplar, III ✗ büyükanne, IV ✓ hediye.", "1–IV, 2–III, 3–I, 4–II.", kt="eşleştirme",
  g=lambda n: gorsel(n, "ING8_E811_G12", [bant(4, 1, 0.16, ["I", "II", "III", "IV"])]), cizim="Q13 4 panel.", beceri="yanıt ↔ resim")

Q("K13 Görüş değerlendirme", "zor", "belge",
  "Read the conversation. Then read the students' comments.<br>"
  "**Kerem:** Yusuf refuses the invitation but suggests a new plan.<br>**Ece:** Ayşe is apologizing for something she did.<br>**Ali:** They will meet on Sunday morning.<br>**Zeynep:** Ayşe is happy with Yusuf's idea.<br>"
  "**Whose comments are correct?**",
  "Kerem, Ali and Zeynep",
  [("Kerem and Ece", "Ayşe'nin 'What a shame' sözünü özür sanan öğrenci."), ("Ece, Ali and Zeynep", "Yusuf'un reddini gözden kaçıran öğrenci."),
   ("Kerem and Zeynep", "Yeni zamanı (Sunday morning) kaçıran öğrenci.")],
  "Yorumları diyalogdaki ifadelerle sına.", "Yusuf: 'I can't on Saturday… How about Sunday morning?' Ayşe: 'Perfect! See you then.'",
  "Kerem, Ali ve Zeynep doğru; Ece yanlış.", kt="görüş",
  belge=dict(baslik="", satirlar=[["Ayşe", "Hey Yusuf, shall we go cycling on Saturday?"], ["Yusuf", "Sorry, I can't on Saturday. I'm helping my dad. How about Sunday morning?"],
                                  ["Ayşe", "What a shame! But Sunday morning is perfect. See you then!"]]), beceri="yorum değerlendirme")

Q("K1 Öncüllü", "zor", "metin",
  "Read Elif's e-mail to her friend.<br>I. Elif went to Defne's party.\nII. Elif is apologizing for something she forgot.\nIII. Elif is inviting Defne to her house.<br>**Which of the statements are correct?**",
  "II and III",
  [("I only", "'I couldn't come to your party' cümlesini kaçıran öğrenci."), ("I and II", "Partiye gittiğini varsayan öğrenci."), ("II only", "Son cümledeki daveti görmeyen öğrenci.")],
  "E-postadaki işlevleri ayır: özür, gerekçe, davet.", "'I'm sorry I forgot to tell you… I couldn't come… Would you like to come to my house on Sunday?'",
  "II ve III doğru.", kt="öncüllü",
  metin="Hi Defne,<br>I'm really sorry I forgot to tell you that I couldn't come to your party last Saturday. My aunt had an accident and we visited her in hospital. She is much better now. "
        "Would you like to come to my house on Sunday? We can watch a film together.<br>Love,<br>Elif", beceri="e-postadan işlev çıkarma")

Q("K5 Çok sütunlu", "orta", "grafik",
  "The chart shows where the students in 8/C usually meet their friends at the weekend.<br>**Which of the following is correct?**",
  ["the cinema", "35%"],
  [(["the sports field", "35%"], "Dilim renklerini karıştıran öğrenci."), (["the cinema", "25%"], "Yüzdeleri kaydıran öğrenci."), (["the café", "40%"], "Var olmayan yüzde.")],
  "En büyük dilim en sık yeri gösterir.", "Cinema 35%, sports field 25%, café 25%, library 15%.", "En sık yer sinema, %35.", kt="çok sütunlu",
  sutun=["The most popular place", "Percentage"],
  g=lambda n: pasta_etiketli(f"{n:02d}", [35, 25, 25, 15], ["Cinema", "Sports field", "Café", "Library"]),
  cizim="Daire grafiği: Cinema %35, Sports field %25, Café %25, Library %15.", beceri="daire grafiği")

Q("K10 Hata bulma", "kolay", "belge",
  "Can invited his friends to his house to play a new video game. Read their replies.<br>**Which reply is <u>NOT</u> suitable?**",
  "Defne: \"I'm sorry I broke your video game yesterday.\"",
  [("Ali: \"Thanks, I'd love to come!\"", "Uygun kabul."), ("Zeynep: \"Sorry, I can't. I have a piano lesson.\"", "Uygun ret."), ("Emre: \"Sounds great! What time should I come?\"", "Uygun kabul ve bilgi sorma.")],
  "Davete yanıt kabul ya da ret olmalıdır.", "Defne'nin yanıtı geçmiş bir olay için özür.", "Defne'nin yanıtı davete uymaz.", kt="olumsuz", beceri="uygun olmayan yanıt")

Q("K2 En uygun", "zor", "metin",
  "Yusuf wants to join the school chess club, but he doesn't know the day and time of the meetings. He goes to the club teacher.<br>**What is the most suitable thing for Yusuf to say?**",
  "Excuse me, sir. Could you tell me when the chess club meets? I'd like to join it.",
  [("Would you like to play chess with me after school today? I'm really good at it.", "Davet; bilgi sorma değil."),
   ("I'm sorry, sir, but I can't come to the chess club this week because I'm busy.", "Ret; Yusuf kulübe katılmak istiyor."),
   ("Thank you for inviting me to the chess club. I'll be there on Tuesday afternoon.", "Davet yok, gün de bilinmiyor.")],
  "Bilgi isterken kibar soru kalıbı kullanılır (Could you tell me…?).", "Yusuf gün ve saati bilmiyor; katılmak istiyor.", "Kibar bilgi sorma cümlesi uygun.", uzun=True, beceri="kibar bilgi sorma")

Q("K1 Öncüllü", "zor", "resim",
  "Look at the picture and read the conversation in the canteen.<br>**Defne:** Would you like a sandwich and some milk, Can?<br>**Can:** No, thank you. I've just had some pizza.<br>**Defne:** OK. What about after the lesson?<br>**Can:** Maybe! Thanks, Defne.<br>"
  "I. Can refuses Defne's offer because he is full.\nII. Defne offers the food again for later.\nIII. Can accepts the sandwich immediately.<br>**Which of the statements are correct?**",
  "I and II",
  [("I only", "'What about after the lesson?' cümlesini yeni teklif olarak görmeyen öğrenci."), ("II and III", "'Maybe' yanıtını kesin kabul sanan öğrenci."), ("I, II and III", "Hepsini doğru sayan dikkatsiz okuma.")],
  "Teklif, ret ve ikinci teklifi ayır.", "Can doydu (düşüncede mutlu yüz + pizza); Defne sonrası için teklif ediyor; Can kesin kabul etmiyor.", "I ve II.", kt="öncüllü",
  g=lambda n: gorsel(n, "ING8_E811_G15", [balon(0.03, 0.04, 0.36, 0.2, "Would you like a sandwich and some milk, Can?")]), cizim="Q17 kantin sahnesi.", beceri="teklif-ret çözümleme")

Q("K6 Eşleştirme", "zor", "resim",
  "Look at Elif's plan. Her friends invited her to three events.<br>a) A picnic on Tuesday  b) A concert on Monday evening  c) A party on Saturday<br>"
  "Elif's replies:<br>1. \"Sure, I'm free that day!\"<br>2. \"Sorry, I've got my guitar lesson that day.\"<br>3. \"I'm already going to a birthday party that day. Sorry!\"<br>**Which of the following matches the invitations with Elif's replies?**",
  "a – 1, b – 2, c – 3",
  [("a – 2, b – 1, c – 3", "Pazartesi ve salıyı karıştıran öğrenci."), ("a – 1, b – 3, c – 2", "Gitar ve hediye ikonlarını karıştıran öğrenci."), ("a – 3, b – 2, c – 1", "Cumartesiyi boş sanan öğrenci.")],
  "Önce davetin gününü takvimde bul, sonra o günün durumuna uyan yanıtı seç.", "Tue boş, Mon gitar, Sat hediye.", "a–1, b–2, c–3.", kt="eşleştirme",
  g=lambda n: gorsel(n, "ING8_E811_G04", TAKVIM_BAS), cizim="Elif'in takvimi.", beceri="takvime göre yanıt eşleme")

Q("K7 Sıralama", "zor", "belge",
  "Put the sentences in order to make a conversation between Ali and a shop assistant.<br>I. It's 250 liras. We also have it in blue.<br>II. Excuse me, how much is this red jacket?<br>"
  "III. No, thanks. I'll take the red one.<br>IV. Hmm, would you like to try the blue one?<br>**Which is the correct order?**",
  "II – I – IV – III",
  [("II – IV – I – III", "Fiyat sorusuna yanıt vermeden öneriye geçen sıralama."), ("I – II – IV – III", "Yanıtı sorudan önce koyan öğrenci."), ("II – I – III – IV", "Ret yanıtını tekliften önce koyan öğrenci.")],
  "Bilgi sorma → yanıt → teklif → teklife yanıt.", "II soru, I fiyat ve renk bilgisi, IV deneme teklifi, III teklife ret.", "II – I – IV – III.", kt="sıralama", beceri="diyalog sıralama")
