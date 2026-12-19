# 5. sınıf · Theme 3 Personal Life · Dil bilgisi ve sesletim (G1, P1) · 20 test + 5 OYSS
exec(open(KOK + "/birimler/_t3ortak.py", encoding="utf-8").read())
B2 = [(0.03, 0.04, 0.38, 0.22), (0.59, 0.04, 0.38, 0.22)]


def kartlar(sozler, etiketler, W=1600, H=460):
    n = len(sozler)
    def ham(W_, H_):
        return "".join(K.rect(W_ * i / n + 14, H_ * 0.08, W_ / n - 28, H_ * 0.58, K.P["acik_sari"], rx=18, sw=3) for i in range(n))
    yz = [kutu(i / n + 0.012, 0.1, 1 / n - 0.024, 0.54, s, kalin=True, maks=60) for i, s in enumerate(sozler)]
    yz += [kutu(i / n, 0.74, 1 / n, 0.2, e, kalin=True, maks=48) for i, e in enumerate(etiketler)]
    return sahne(dict(ham=[ham]), yz, W, H)


# 1
T("K8 Boşluk doldurma", "kolay", "G1", "Ece's new school ID card is ready. Her friend writes a sentence about the photo on it.\nThis is Ece. She ______ got two pigtails.\n\n**Which word completes the sentence?**", "has",
  [("have", "'She' ile 'has' kullanılır (özne-yüklem uyumu)."), ("is", "'got' ile 'has/have' kullanılır."), ("are", "Tekil özne ile 'are' olmaz.")],
  "He/She/It ile 'has got' kullanılır.", "Özne: She.", "has.",
  g=V.form("SCHOOL ID CARD", [("Name", "Ece Aydın"), ("Class", "5/A"), ("Age", "eleven"), ("Hair", "two pigtails")], foto="ece", renk=V.PEMBE), cizim="Ece'nin okul kimlik kartı: fotoğraf (iki yandan toplu saç), ad, sınıf, yaş.", uyaran="belge", beceri="has got")

# 2
T("K1 Öncüllü", "orta", "G1",
  "Yusuf makes a poster of his day for the English corner. His friend writes three sentences about it.\nI. Yusuf gets up at seven o'clock.\nII. Yusuf go to school at eight o'clock.\nIII. Yusuf has lunch at half past twelve.\n\n**According to the poster, which sentences are both grammatically correct and true?**",
  "I and III",
  [("I only", "III'teki 'has lunch' yapısını yanlış sanma."), ("II and III", "'Yusuf go' yapısındaki -s eksikliğini görmeme."), ("I, II and III", "Özne-yüklem uyumunu kontrol etmeme.")],
  "Hem resimle doğruluğu hem de 3. tekil şahıs -s ekini sına.", "7.00 kalkış, 8.00 okul, 12.30 öğle yemeği; II'de 'go' → 'goes' olmalı.", "I ve III.",
  g=rutin([(7, 0), (8, 0), (12, 30), (9, 30)], ["yatak_yan", "okul_servisi", "sandvic", "televizyon"]), cizim="Yusuf'un rutin şeridi: 7.00 yatak, 8.00 servis, 12.30 sandviç, 9.30 TV.", uyaran="resim", beceri="geniş zaman 3. tekil")

# 3
T("K6 Eşleştirme", "zor", "P1",
  "Say the words. Listen to the last sound.\n1. gets   2. wears   3. watches   4. brushes\na) /s/   b) /z/   c) /ɪz/\n\n**Which of the following is correct?**",
  "1 – a, 2 – b, 3 – c, 4 – c",
  [("1 – b, 2 – a, 3 – c, 4 – c", "/s/ ile /z/'yi karıştırma."), ("1 – a, 2 – b, 3 – c, 4 – b", "'-shes' sonunu /z/ sanma."), ("1 – a, 2 – c, 3 – b, 4 – c", "'wears' sonunu /ɪz/ sanma.")],
  "Sert ünsüzden sonra /s/, ötümlüden sonra /z/, ch/sh'den sonra /ɪz/ okunur.", "gets /s/, wears /z/, watches /ɪz/, brushes /ɪz/.", "1–a, 2–b, 3–c, 4–c.",
  uyaran="metin", beceri="-s eki sesletimi")

# 4
T("K3 Olumsuz kök", "kolay", "G1", kt="olumsuz",
  kok="Three cousins, Ali (I), Ece (II) and Kerem (III), are at a family party. Their grandma describes them on the phone.\n\n**Which of Grandma's sentences is <u>NOT</u> correct?**",
  dogru="Kerem is wearing a purple hoodie.",
  celd=[("Ali is wearing an orange T-shirt.", "Resimle uyumlu, dil bilgisi doğru."), ("Ece is wearing a pink dress.", "Resimle uyumlu."), ("Kerem is wearing a blue T-shirt.", "Resimle uyumlu.")],
  ilke="Şimdiki zaman cümlelerini resimle sına.", veri="Ali turuncu tişört, Ece pembe elbise, Kerem mavi tişört.", sonuc="Kerem mor kapüşonlu giymiyor.",
  g=dizi([("ali", "on_duz"), ("ece", "on_duz"), ("kerem", "on_duz")], ["I", "II", "III"]), cizim="Ali, Ece, Kerem (I–III).", uyaran="resim", beceri="is wearing")

# 5
T("K5 Çok sütunlu", "zor", "G1",
  "Elif and her brothers, Ali and Kerem, are going to a wedding. Their mum takes a photo of them.\nElif ______ a yellow jumper, and her brothers ______ T-shirts.\n\n**Which of the following completes the sentence about the photo?**",
  ["is wearing", "are wearing"],
  [(["are wearing", "is wearing"], "Tekil/çoğul özneyi ters eşleme."), (["is wearing", "is wearing"], "'her brothers' çoğul öznesini görmeme."), (["wear", "wears"], "Özne uyumunu ters kurma.")],
  "Tekil özne 'is', çoğul özne 'are' + -ing alır.", "Elif (tekil), her brothers (çoğul).", "is wearing – are wearing.",
  g=dizi([("elif", "on_duz"), ("ali", "on_duz"), ("kerem", "on_duz")], ["Elif", "Ali", "Kerem"]), sutun=["Elif", "her brothers"],
  cizim="Elif (sarı kazak), Ali ve Kerem (tişört).", uyaran="resim", beceri="is/are wearing")

# 6
T("K7 Sıralama", "orta", "G1", "Ali's teacher gives him four word cards for a sentence game.\n\n**Which order of the cards makes a correct sentence?**", "IV – II – I – III",
  [("II – IV – I – III", "Fiili özneden önce koyma."), ("IV – I – II – III", "'up gets' gibi yanlış sıra."), ("IV – II – III – I", "'up'ı sona atma.")],
  "Özne + fiil (+ edat) + zaman ifadesi.", "I up, II gets, III at seven, IV Ali.", "Ali gets up at seven.",
  g=kartlar(["up", "gets", "at seven", "Ali"], ["I", "II", "III", "IV"]), cizim="4 sözcük kartı: up, gets, at seven, Ali.", uyaran="resim", beceri="cümle kurma")

# 7
T("Görsel seçenek", "kolay", "G1", "Ece's mum sends a message to Grandma at night: <b>She is brushing her teeth.</b>\n\n**Which picture shows what Ece is doing?**", "III",
  [("I", "Yemek yiyor."), ("II", "Uyuyor."), ("IV", "Bisiklet sürüyor.")],
  "Şimdiki zaman cümlesini eylemle eşle.", "I yemek, II uyuma, III diş fırçalama, IV bisiklet.", "III.",
  g=panel([dict(bg="ap_mutfak", kisiler=[("ece", "yan_yemek_yiyen", 0.45, 0.8)]), dict(bg="ap_salon", kisiler=[("ece", "yan_uyuyan", 0.5, 0.55, False, 0.85)]),
           dict(zemin_renk=K.P["acik_mavi"], nesneler=[("lavabo_cocuk", 0.72, 0.97, 0.6)], kisiler=[("ece", "on_dis_fircalayan", 0.35, 0.85)]),
           dict(bg="ap_park", kisiler=[("ece", "yan_bisiklette", 0.5, 0.7)])], 4, 1, ["I", "II", "III", "IV"], H=520, bant_oran=0.16),
  cizim="4 panel Ece: yemek, uyuma, diş fırçalama, bisiklet.", uyaran="resim", beceri="şimdiki zaman")

# 8
T("K2 En uygun (grafik)", "orta", "G1", grafik=True,
  kok="The students in 5/E answer the question \"What time do you get up?\" and their teacher shows the results in a chart.\n\n**According to the chart, which sentence is both correct and true?**",
  dogru="Eleven students get up at seven o'clock.",
  celd=[("Nine students gets up at half past seven.", "Sayı doğru ama 'gets' çoğul özneyle kullanılmaz."), ("Three students get up at half past six.", "6.30'da 5 öğrenci var."),
        ("Five students get up at eight o'clock.", "8.00'de 3 öğrenci var.")],
  ilke="Grafiği oku ve çoğul özneyle fiil uyumunu kontrol et.", veri="6.30: 5, 7.00: 11, 7.30: 9, 8.00: 3.", sonuc="Eleven students get up at seven.",
  g=cubuk([5, 11, 9, 3], ["saat_6_30", "saat_7", "saat_7_30", "saat_8"], ["6.30", "7.00", "7.30", "8.00"], 12, 6),
  cizim="Kalkış saatleri sütun grafiği: 6.30→5, 7.00→11, 7.30→9, 8.00→3.", uyaran="grafik", beceri="geniş zaman, çoğul özne")

# 9
T("K13 Görüş değerlendirme", "zor", "G1", kt="görüş",
  kok="Zeynep is the student of the month, and her photo is on the school board. Four students write about her.\n<i>Ali:</i> Zeynep has got a ponytail.\n<i>Can:</i> Zeynep have got a blue jumper.\n<i>Elif:</i> She is wearing white trainers.\n<i>Emre:</i> She wear dark blue trousers.\n\n**Whose sentences are both grammatically correct and true?**",
  dogru="Ali and Elif",
  celd=[("Ali and Can", "'Zeynep have got' uyumsuzluğunu görmeme."), ("Elif and Emre", "'She wear' hatasını görmeme."), ("Ali, Can and Elif", "Can'ın cümlesini sınamama.")],
  ilke="Her cümlede hem resimle doğruluğu hem de dil bilgisini sına.", veri="Zeynep at kuyruklu, açık mavi kazak, beyaz spor ayakkabı, lacivert pantolon.", sonuc="Ali ve Elif.",
  g=sahne(dict(bg="ap_okul_bahce", kisiler=[("zeynep", "on_duz", 0.5, 0.72)])), cizim="Okul bahçesinde Zeynep.", uyaran="resim", beceri="has got / is wearing")

# 10
T("K9 D/Y dizisi", "orta", "P1",
  "In the English lesson, Ms. Kaya puts four clothes cards on the board. The capital letters on each card should show the stressed part of the word.\n\n**Which shows True (T) and False (F) for the stress on cards 1–4 in order?**",
  "T – F – T – T",
  [("T – T – T – T", "'jacket'in ilk hecede vurgulandığını bilmeme."), ("F – F – T – T", "'trousers' vurgusunu yanlış sanma."), ("T – F – F – T", "'jumper' vurgusunu yanlış sanma.")],
  "İki heceli giysi adları çoğunlukla ilk hecede vurgulanır; 'umbrella' ikinci hecede.", "Kartlar: TROU-sers, jac-KET, JUM-per, um-BREL-la; doğrusu TROUsers, JACKet, JUMper, umBRELla.", "T – F – T – T.",
  g=V.kartlar([dict(baslik=str(i + 1), ikon=ik, satirlar=["**" + w + "**"], renk=r) for i, (ik, w, r) in enumerate((("pantolon", "TROU-sers", V.MAVI), ("mont", "jac-KET", V.TURUNCU), ("kazak", "JUM-per", V.YESIL), ("semsiye_acik", "um-BREL-la", V.MOR)))], sutun=4, punto=44, ikon_boy=200),
  cizim="Dört giysi kartı: resim ve büyük harfle vurgulanmış hece (TROU-sers, jac-KET, JUM-per, um-BREL-la).", uyaran="resim", beceri="sözcük vurgusu")

# 11
T("K10 Hata bulma", "zor", "G1", kt="olumsuz",
  kok="Defne writes an e-mail to her pen friend about her family's mornings. Here is part of it.\n\"(I) I get up at seven every day. (II) My brother get up at eight. (III) We have breakfast together. (IV) My mum goes to work by car.\"\n\n**Which sentence is <u>NOT</u> grammatically correct?**",
  dogru="II",
  celd=[("I", "'I get' doğru."), ("III", "'We have' doğru."), ("IV", "'My mum goes' doğru.")],
  ilke="Tekil 3. şahıs öznede fiile -s eklenir.", veri="'My brother get' → 'gets'.", sonuc="II hatalı.", uyaran="e-posta", beceri="özne-fiil uyumu")

# 12
T("K2 En uygun", "zor", "G1", uzun=True,
  kok="Defne is in the park, and her friend takes a photo of her for the class album.\n\n**Which sentence is grammatically correct and describes the photo?**",
  dogru="Defne has got long red hair, and she is wearing a red jacket and jeans.",
  celd=[("Defne have got long red hair, and she is wearing a red jacket and jeans.", "'Defne have got' özne uyumu hatalı."),
        ("Defne has got short black hair, and she is wearing a yellow jumper and a skirt.", "Dil bilgisi doğru ama resimle uyumsuz."),
        ("Defne has got long red hair, and she are wearing a red jacket and jeans.", "'she are' hatalı.")],
  ilke="Hem dil bilgisini hem resimle uyumu sına.", veri="Kızıl uzun örgülü saç, kırmızı ceket, kot.", sonuc="İlk seçenek doğru.",
  g=sahne(dict(bg="ap_park", kisiler=[("defne", "on_duz", 0.5, 0.72)])), cizim="Parkta Defne.", uyaran="resim", beceri="has got + is wearing")

# 13
T("K8 Boşluk doldurma", "kolay", "G1", "Kerem and Yusuf are texting.\n\n**Which word completes Kerem's question?**", "do",
  [("does", "'you' ile 'do' kullanılır."), ("are", "Geniş zaman sorusunda 'are' kullanılmaz."), ("is", "'you' ile 'is' kullanılmaz.")],
  "Geniş zaman sorusu: What time + do + you + fiil?", "What time ______ you go to bed?", "do.",
  g=sohbet("kerem", "yusuf", [("sol", "What time ______ you go to bed?"), ("sag", "I go to bed at half past nine. And you?"), ("sol", "At ten o'clock.")]),
  cizim="Kerem ile Yusuf'un mesajlaşma ekranı.", uyaran="sohbet ekranı", beceri="geniş zaman sorusu")

# 14
T("K3 Olumsuz kök", "orta", "P1", kt="olumsuz",
  kok="Elif plays a rhyme game with her little brother. She shows him four pictures and says the word \"hair\".\n\n**Which picture's word does <u>NOT</u> rhyme with \"hair\"?**",
  dogru="IV",
  celd=[("I", "chair /eə/ ile uyaklı."), ("II", "bear /eə/ ile uyaklı."), ("III", "pear /eə/ ile uyaklı.")],
  ilke="Son sesleri karşılaştır.", veri="hair, chair, bear, pear /eə/; hat /æt/.", sonuc="IV hat.",
  g=ikon_satiri(["sandalye_tahta", "oyuncak_ayi", "armut", "sapka"], ["I", "II", "III", "IV"]), cizim="Sandalye, ayıcık, armut, şapka (I–IV).", uyaran="resim", beceri="uyak")

# 15
T("K6 Eşleştirme", "orta", "G1",
  "Kerem's English teacher prepares a question–answer game about people.\n1. What does she look like?\n2. What is he wearing?\n3. What time does she get up?\n4. Has he got glasses?\na) Yes, he has.  b) She's tall and she has got long hair.  c) At seven.  d) A blue jumper.\n\n**Which matching of the questions and the answers is correct?**",
  "1 – b, 2 – d, 3 – c, 4 – a",
  [("1 – d, 2 – b, 3 – c, 4 – a", "Görünüş ile kıyafet sorusunu karıştırma."), ("1 – b, 2 – d, 3 – a, 4 – c", "Saat sorusu ile has got sorusunu karıştırma."),
   ("1 – b, 2 – c, 3 – d, 4 – a", "Kıyafet ile saati karıştırma.")],
  "Soru kalıbını cevap türüyle eşle.", "look like → görünüş, wearing → giysi, what time → saat, has he got → Yes, he has.", "1–b, 2–d, 3–c, 4–a.",
  uyaran="metin", beceri="soru-cevap kalıpları")

# 16
T("K1 Öncüllü", "zor", "P1",
  "Emre is learning about silent letters, the letters we don't say in a word. He writes three sentences in his notebook.\nI. In \"knee\", we don't say the letter k.\nII. In \"write\", we don't say the letter w.\nIII. In \"hand\", we don't say the letter d.\n\n**Which of Emre's sentences are correct?**",
  "I and II",
  [("I only", "'write'taki sessiz w'yi bilmeme."), ("II and III", "'hand'deki d'yi sessiz sanma."), ("I, II and III", "Her harfi sessiz sanma.")],
  "Sözcükleri sesli söyleyip okunmayan harfi bul.", "knee /niː/, write /raɪt/, hand /hænd/.", "I ve II.", uyaran="metin", beceri="okunmayan harfler")

# 17
T("K7 Sıralama", "kolay", "G1",
  "Can and Zeynep talk about Zeynep's brother, but the lines of their conversation are mixed up.\nI. No, he hasn't.\nII. What does your brother look like?\nIII. Has he got glasses?\nIV. He's tall and he has got short hair.\n\n**Which is the correct order of the conversation?**",
  "II – IV – III – I",
  [("II – III – IV – I", "Sorunun cevabını yerinden kaydırma."), ("III – I – II – IV", "Görünüş sorusunu sona atma."), ("II – IV – I – III", "Cevabı sorudan önce koyma.")],
  "Soru → cevap → soru → cevap.", "II soru, IV cevap, III soru, I kısa cevap.", "II – IV – III – I.", uyaran="diyalog", beceri="has got soru-cevap")

# 18
T("K8 Boşluk doldurma", "orta", "G1", "Ali is at home with his family. He sees his grandpa in the living room and says something to his mum.\n\n**Which word completes Ali's sentence?**", "is",
  [("are", "Tekil özne (Grandpa) ile 'are' olmaz."), ("has", "'wearing' ile 'is' kullanılır."), ("do", "Şimdiki zamanda yardımcı fiil 'is'.")],
  "Şimdiki zaman: tekil özne + is + -ing.", "Ali: 'Look! Grandpa ______ wearing his cap.'", "is.",
  g=sahne(dict(bg="ap_salon", kisiler=[("ali", "yan_gosteren", 0.3, 0.6), ("dede", "on_duz", 0.72, 0.72)], balon=[(*B2[0], 0.3, 0.42)]),
          [balon(*B2[0], "Look! Grandpa ______ wearing his cap.")]), cizim="Oturma odasında dedeyi gösteren Ali; Ali'nin balonu.", uyaran="resim", beceri="şimdiki zaman")

# 19
T("K2 En uygun", "kolay", "P1", "Ms. Kaya says the word <b>eye</b> and asks the class to find a word with the same vowel sound.\n\n**Which word has the same vowel sound as \"eye\"?**", "nine",
  [("hair", "/eə/ sesi."), ("ear", "/ɪə/ sesi."), ("leg", "/e/ sesi.")],
  "'eye' /aɪ/ sesiyle söylenir.", "nine /naɪn/.", "nine.", uyaran="metin", beceri="ünlü sesleri")

# 20
T("K9 D/Y dizisi", "orta", "G1",
  "Ece makes a poster about her mum's day for a family project.\n1. She gets up at six o'clock.\n2. She goes to work by bus.\n3. She has lunch at one o'clock.\n4. She goes to bed at eleven o'clock.\n\n**According to the poster, which shows True (T) and False (F) for the sentences in order?**",
  "T – F – T – F",
  [("T – T – T – F", "Arabayı otobüs sanma."), ("T – F – T – T", "10.00 ile 11.00'i karıştırma."), ("F – F – T – F", "6.00'ı yanlış okuma.")],
  "Her cümleyi rutin şeridiyle karşılaştır.", "6.00 kalkış, 8.00 araba, 1.00 çorba, 10.00 yatak.", "T – F – T – F.",
  g=rutin([(6, 0), (8, 0), (1, 0), (10, 0)], ["yatak_yan", "araba_kirmizi", "corba_kase", "yatak_yan"], ["get up", "go to work", "have lunch", "go to bed"]),
  cizim="Annenin rutin şeridi: 6.00 kalkış, 8.00 araba, 1.00 öğle yemeği, 10.00 yatma.", uyaran="resim", beceri="geniş zaman")

# ---------------- OYSS
O("kolay", "G1", "Your cousin Ece is visiting you this weekend. You describe her to your friend.",
  [("Complete the sentence: Ece ______ got two pigtails.", "has", 2, None),
   ("Write two sentences about Ece. Use 'has got' and 'is wearing'.", "She has got brown hair. She is wearing a pink dress. (Her cümle 3 puan.)", 6, "'has got' ya da 'is wearing' cümlelerinden yalnız biri resimle uyumlu ve doğruysa 3 puan.")],
  "has got / is wearing ile betimleme.", g=V.kartlar([dict(baslik="My cousin Ece", kisi="ece", poz="on_el_sallayan", satirlar=[], renk=V.PEMBE)], sutun=1, W=1000, ikon_boy=560), cizim="El sallayan Ece (iki yandan toplu kahve saç, pembe elbise) tek kartta.", uyaran="resim", beceri="has got / is wearing")
O("orta", "G1", "Ece's mum has a busy day. Ece shows her mum's day on a timeline.",
  [("Write two sentences about Mum's day. Use the times.", "She gets up at six o'clock. She goes to work at eight o'clock. (Her cümle 3 puan.)", 6, "Saatli cümle doğru ama 3. tekil -s eki eksikse (ör. 'She get up at six') cümle başına 1 puan düşülür."),
   ("Write one sentence about your day.", "I get up at seven o'clock.", 2, None)],
  "Geniş zaman 3. tekil ve 1. tekil.", g=V.zaman_seridi([("6:00", "yatak_yan", "get up"), ("8:00", "araba_kirmizi", "go to work"), ("1:00", "corba_kase", "have lunch"), ("10:00", "yatak_yan", "go to bed")], baslik="Mum's Day", renk=V.MOR, H=700),
  cizim="Annenin zaman şeridi: 6.00 kalkış, 8.00 arabayla işe, 1.00 öğle yemeği, 10.00 yatma.", uyaran="resim", beceri="geniş zaman")
O("orta", "G1", "Defne sends an e-mail to her pen friend, but she makes some mistakes.\n\"I get up at seven every day. My brother get up at eight. We has breakfast together. My mum goes to work by car.\"",
  [("Find two mistakes in the e-mail. Write the correct sentences.", "My brother gets up at eight. We have breakfast together. (Her düzeltme 3 puan.)", 6, "'gets up' ya da 'have breakfast' düzeltmelerinden yalnız biri doğruysa 3 puan.")],
  "Özne-fiil uyumu hatalarını düzeltme.", uyaran="e-posta", beceri="hata düzeltme")
O("orta", "P1", "Ms. Kaya prepares word cards for a pronunciation game.",
  [("Write the three words that rhyme with 'hair'.", "chair, bear, pear (her biri 1 puan).", 3, "chair, bear, pear sözcüklerinden her doğru sözcük 1 puan (hat yazılırsa puan verilmez)."),
   ("Write the stressed part of these words in capital letters: trousers, jumper, umbrella.", "TROUsers, JUMper, umBRELla (her biri 1 puan).", 3, "TROUsers, JUMper, umBRELla vurgularından her doğru vurgu 1 puan.")],
  "Uyak ve vurgu.", g=V.kartlar([dict(baslik=w, ikon=ik, renk=r) for ik, w, r in (("sandalye_tahta", "chair", V.MAVI), ("oyuncak_ayi", "bear", V.MAVI), ("armut", "pear", V.MAVI), ("sapka", "hat", V.MAVI), ("pantolon", "trousers", V.YESIL), ("kazak", "jumper", V.YESIL), ("semsiye_acik", "umbrella", V.YESIL))], sutun=4, ikon_boy=190), cizim="Yedi sözcük kartı: chair, bear, pear, hat; trousers, jumper, umbrella (resimli).", uyaran="resim", beceri="uyak, vurgu")
O("zor", "G1", "It's Monday morning. Elif and her brothers, Ali and Kerem, are ready for school.",
  [("Write a question about Ali with 'Has he got …?' and answer it.", "Has he got glasses? No, he hasn't. (Soru 2 + cevap 2 puan.)", 4, "'Has he got …?' sorusu doğru ama cevap resimle uyumsuz ya da 'No, he hasn't' kalıbı hatalıysa 2 puan."),
   ("Write what Elif and her brothers are wearing.", "Elif is wearing a yellow jumper. Ali and Kerem are wearing T-shirts. (Her cümle 2 puan.)", 4, "Elif'in ya da Ali ile Kerem'in kıyafetinden yalnız biri doğru cümleyle verilmişse 2 puan.")],
  "has got sorusu ve is/are wearing.", g=V.kartlar([dict(baslik=a.capitalize(), kisi=a, poz="on_duz", renk=r) for a, r in (("elif", V.PEMBE), ("ali", V.TURUNCU), ("kerem", V.MAVI))], sutun=3, ikon_boy=420), cizim="Üç kart: Elif (sarı kazak), Ali (turuncu tişört), Kerem (mavi tişört) tam boy.", uyaran="resim", beceri="soru kurma")
