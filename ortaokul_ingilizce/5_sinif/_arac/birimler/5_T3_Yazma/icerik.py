# 5. sınıf · Theme 3 Personal Life · Yazma (W1–W6) · 20 test + 5 OYSS
exec(open("/home/user/ing5/birimler/_t3ortak.py", encoding="utf-8").read())
B2 = [(0.03, 0.04, 0.38, 0.22), (0.59, 0.04, 0.38, 0.22)]


def kartlar(sozler, etiketler, W=1600, H=460):
    n = len(sozler)
    def ham(W_, H_):
        return "".join(K.rect(W_ * i / n + 14, H_ * 0.08, W_ / n - 28, H_ * 0.58, K.P["acik_sari"], rx=18, sw=3) for i in range(n))
    yz = [kutu(i / n + 0.012, 0.1, 1 / n - 0.024, 0.54, s, kalin=True, maks=60) for i, s in enumerate(sozler)]
    yz += [kutu(i / n, 0.74, 1 / n, 0.2, e, kalin=True, maks=48) for i, e in enumerate(etiketler)]
    return sahne(dict(ham=[ham]), yz, W, H)


ELIF_MODEL = dict(baslik="My Morning (by Elif)", satirlar=[["", "I get up at seven o'clock. First, I wash my face and brush my teeth. Then, I have breakfast with my family at half past seven. After that, I go to school by school bus at eight o'clock."]])

# 1
T("K2 En uygun", "kolay", "W1",
  "You are going to write about your friend Can. Look at his picture.\n\n**Which notes are the best for your writing?**",
  "curly black hair, glasses, purple hoodie, jeans",
  [("long red hair, red jacket, red trainers", "Defne'nin özellikleri; resimle uyumsuz."), ("short fair hair, red jumper, jeans", "Yusuf'un özellikleri; resimle uyumsuz."),
   ("gets up at seven, goes to school by bus", "Rutin bilgisi; betimleme notu değil.")],
  "Yazmadan önce resimden betimleme notları çıkar.", "Can: kıvırcık siyah saç, gözlük, mor kapüşonlu, kot.", "İlk not grubu.",
  g=sahne(dict(bg="ap_okul_bahce", kisiler=[("can", "on_duz", 0.5, 0.72)])), cizim="Okul bahçesinde Can.", uyaran="resim", beceri="yazma öncesi not alma")

# 2
T("K1 Öncüllü", "orta", "W2",
  "Read Elif's model text and look at the pictures.\n\nI. Elif uses times in her text.\nII. The text is about Elif's weekend.\nIII. Elif writes the activities in order with 'first', 'then' and 'after that'.\n\n**Which of the statements above are correct?**",
  "I and III",
  [("I only", "Sıralama sözcüklerini görmeme."), ("II and III", "Başlıktaki 'Morning'i hafta sonu sanma."), ("I, II and III", "Metnin konusunu sınamama.")],
  "Model metnin özelliklerini (saat, sıra sözcükleri, konu) incele.", "Saatler var; first/then/after that var; konu sabah rutini.", "I ve III.",
  belge=ELIF_MODEL, g=rutin([(7, 0), (7, 15), (7, 30), (8, 0)], ["yatak_yan", "dis_fircasi", "sut_bardak", "okul_servisi"]),
  cizim="Elif'in sabah rutini: 7.00 kalkış, 7.15 diş fırçası, 7.30 kahvaltı, 8.00 servis.", uyaran="metin + resim", beceri="model metni anlama")

# 3
T("K8 Boşluk doldurma", "kolay", "W3",
  "Ali is writing about his morning. Look at the pictures.\n\"First, I get up at seven o'clock. Then, ______. After that, I go to school at eight o'clock.\"\n\n**Which of the following completes Ali's text?**",
  "I brush my teeth at half past seven",
  [("I go to bed at half past seven", "Sabah rutinine ve resme uymaz."), ("I brush my teeth at nine o'clock", "Saat 8.00'dan sonra; sıraya uymaz."), ("I have got short brown hair", "Betimleme; rutin paragrafına uymaz.")],
  "Boşluk, resimdeki ikinci etkinlik ve saatle uyumlu olmalı.", "7.00 kalkış, 7.30 diş fırçalama, 8.00 okul.", "İlk seçenek.",
  g=rutin([(7, 0), (7, 30), (8, 0)], ["yatak_yan", "dis_fircasi", "okul_servisi"]), cizim="Ali'nin sabah şeridi: 7.00 yatak, 7.30 diş fırçası, 8.00 servis.", uyaran="resim", beceri="paragrafı tamamlama")

# 4
T("K7 Sıralama", "orta", "W3",
  "Ece is writing a paragraph about Kerem's day. Look at the pictures. The sentences are mixed up.\na) At four o'clock he does his homework.\nb) Kerem gets up at seven o'clock.\nc) He goes to bed at half past nine.\nd) He goes to school at eight o'clock.\n\n**Which order is correct for the paragraph?**",
  "b – d – a – c",
  [("b – a – d – c", "Ödevi okula gitmeden önce koyma."), ("d – b – a – c", "Kalkmayı ikinci sıraya koyma."), ("b – d – c – a", "Yatmayı ödevden önce koyma.")],
  "Paragrafta olayları saat sırasına göre diz.", "7.00, 8.00, 4.00, 9.30.", "b – d – a – c.",
  g=rutin([(7, 0), (8, 0), (4, 0), (9, 30)], ["yatak_yan", "okul_servisi", "kitap_acik", "yatak_yan"]), cizim="Kerem'in günü: 7.00, 8.00, 4.00, 9.30.", uyaran="resim", beceri="paragraf düzenleme")

# 5
T("K10 Hata bulma", "zor", "W5", kt="olumsuz",
  kok="Ece is writing to her cousin about her clothes for the school party.\n\"(I) I'm wearing my pink dress to the party. (II) I've got new pink trainers too. (III) My brother gets up at six every day. (IV) I'm wearing my red hairband with it.\"\n\n**Which sentence does <u>NOT</u> fit the purpose of her message?**",
  dogru="III",
  celd=[("I", "Parti kıyafeti; amaca uygun."), ("II", "Parti için yeni ayakkabı; amaca uygun."), ("IV", "Saç bandı; amaca uygun.")],
  ilke="Mesajın amacına (parti kıyafeti) uymayan cümleyi bul.", veri="(III) kardeşin kalkış saati.", sonuc="III.", uyaran="mesaj", beceri="yazının amacı")

# 6
T("K3 Olumsuz kök", "orta", "W4", kt="olumsuz",
  kok="Zeynep is writing about herself. Look at her picture.\n\n**Which sentence should Zeynep <u>NOT</u> write?**",
  dogru="I've got curly red hair.",
  celd=[("I've got a ponytail.", "Resimle uyumlu."), ("I'm wearing a light blue jumper.", "Resimle uyumlu."), ("I'm wearing white trainers.", "Resimle uyumlu.")],
  ilke="Yazacağı cümleleri resimle karşılaştır.", veri="Zeynep kahverengi at kuyruğu, açık mavi kazak, beyaz spor ayakkabı.", sonuc="Kıvırcık kızıl saç yanlış.",
  g=sahne(dict(bg="ap_okul_bahce", kisiler=[("zeynep", "on_duz", 0.5, 0.72)])), cizim="Zeynep.", uyaran="resim", beceri="kendini betimleme")

# 7
T("K6 Eşleştirme", "orta", "W2",
  "Read the parts of Can's e-mail.\n1. Dear Ali,\n2. How are you?\n3. I'm wearing my new jacket today. It's blue and very warm.\n4. Bye for now, Can\na) closing  b) greeting  c) main part  d) opening question\n\n**Which of the following is correct?**",
  "1 – b, 2 – d, 3 – c, 4 – a",
  [("1 – d, 2 – b, 3 – c, 4 – a", "Hitap ile açılış sorusunu karıştırma."), ("1 – b, 2 – c, 3 – d, 4 – a", "Ana bölüm ile açılış sorusunu karıştırma."), ("1 – a, 2 – d, 3 – c, 4 – b", "Hitap ile kapanışı karıştırma.")],
  "E-postanın bölümlerini işlevleriyle eşle.", "Dear… hitap, How are you? soru, ana bölüm, Bye… kapanış.", "1–b, 2–d, 3–c, 4–a.", uyaran="e-posta", beceri="model e-posta yapısı")

# 8
T("K2 En uygun (grafik)", "zor", "W5", grafik=True,
  kok="Ali asked his classmates about their favourite clothes. Now he is writing a report.\n\n**Which sentence can Ali write in his report?**",
  dogru="Most students like T-shirts, and the fewest students like dresses.",
  celd=[("Most students like jumpers, and the fewest students like jackets.", "Kazak %25'i en çok, ceketi en az sanma."), ("Half of the students like dresses.", "%15'i yarı sanma."),
        ("Jackets are more popular than T-shirts.", "%20 ile %40'ı ters karşılaştırma.")],
  ilke="Rapor cümlesini grafikteki verilere göre seç.", veri="Tişört %40, kazak %25, ceket %20, elbise %15.", sonuc="İlk seçenek.",
  g=pasta([40, 25, 20, 15], ["tisort", "kazak", "mont", "elbise"]), cizim="Daire grafiği: tişört %40, kazak %25, ceket %20, elbise %15.", uyaran="grafik", beceri="grafikten rapor yazma")

# 9
T("K13 Görüş değerlendirme", "zor", "W6", kt="görüş",
  kok="Defne wrote this text. Four friends checked it.\n\"I have got long red hair. I am wearing red jacket. I like my red trainers.\"\n<i>Ali:</i> She uses capital letters correctly.\n<i>Can:</i> She forgot 'a' before 'red jacket'.\n<i>Ece:</i> Her text is about her daily routine.\n<i>Kerem:</i> 'I have got' is wrong. It must be 'I has got'.\n\n**Whose comments are correct?**",
  dogru="Ali and Can",
  celd=[("Ali and Ece", "Metnin konusunu (betimleme) rutin sanma."), ("Can and Kerem", "'I have got' doğru yapısını yanlış sanma."), ("Ali, Can and Kerem", "Kerem'in yorumunu sınamama.")],
  ilke="Yazıyı noktalama, dil bilgisi ve konu açısından değerlendir.", veri="Büyük harfler doğru; 'a red jacket' olmalı; konu betimleme; 'I have got' doğru.", sonuc="Ali ve Can.",
  uyaran="metin", beceri="yazıyı değerlendirme")

# 10
T("K9 D/Y dizisi", "orta", "W4",
  "Yusuf wrote four sentences about himself. Look at his picture.\n1. I've got short hair.\n2. I'm wearing a red jumper.\n3. I'm wearing glasses.\n4. I'm wearing jeans.\n\n**Which of the following shows True (T) and False (F) for his sentences in order?**",
  "T – T – F – T",
  [("T – T – T – T", "Gözlük olmadığını görmeme."), ("T – F – F – T", "Kırmızı kazağı görmeme."), ("F – T – F – T", "Kısa saçı görmeme.")],
  "Her cümleyi resimle karşılaştır.", "Kısa saç, kırmızı kazak, gözlük yok, kot.", "T – T – F – T.",
  g=sahne(dict(bg="ap_park", kisiler=[("yusuf", "on_duz", 0.5, 0.72)])), cizim="Parkta Yusuf.", uyaran="resim", beceri="kendini betimleme")

# 11
T("Görsel seçenek", "kolay", "W1", "Ali wants to write about his winter clothes.\n\n**Which picture can help him?**", "II",
  [("I", "Sandalet yazlık."), ("III", "Mayo yazlık."), ("IV", "Güneş gözlüğü yazlık.")],
  "Konuya (kışlık giysiler) uygun görseli seç.", "I sandalet, II mont, III mayo, IV güneş gözlüğü.", "II.",
  g=ikon_satiri(["sandalet", "mont", "mayo", "gunes_gozlugu"], ["I", "II", "III", "IV"]), cizim="Sandalet, mont, mayo, güneş gözlüğü (I–IV).", uyaran="resim", beceri="yazma öncesi hazırlık")

# 12
T("K5 Çok sütunlu", "zor", "W3",
  "Kerem is planning a paragraph about Elif and Emre. Look at the picture and his plan.\n\n**Which of the following completes the gaps in his plan?**",
  ["long, straight", "a striped T-shirt"],
  [(["short, curly", "a striped T-shirt"], "Elif'in saçını yanlış betimleme."), (["long, straight", "a yellow jumper"], "Elif'in kıyafetini Emre'ye yazma."), (["short, curly", "a blue hoodie"], "İki bilgiyi de yanlış okuma.")],
  "Plan tablosundaki boşlukları resimden doldur.", "Elif: uzun düz saç · Emre: çizgili tişört.", "long, straight – a striped T-shirt.",
  tablo=dict(baslik=["Name", "Hair", "Clothes"], satirlar=[["Elif", "(1) ______", "a yellow jumper"], ["Emre", "short, black", "(2) ______"]]),
  g=dizi([("elif", "on_duz"), ("emre", "on_duz")], ["Elif", "Emre"]), sutun=["(1)", "(2)"], cizim="Elif ve Emre.", uyaran="resim + tablo", beceri="yazı planı")

# 13
T("K2 En uygun", "zor", "W5", uzun=True,
  kok="Can is going to meet his new pen friend Tom at the station. Tom doesn't know Can. Look at Can's picture.\n\n**Which message is the best for Can to write?**",
  dogru="Hi Tom! I've got curly black hair and glasses. I'm wearing a purple hoodie and jeans. See you!",
  celd=[("Hi Tom! I get up at seven o'clock, and I go to school by bus every morning. See you!", "Rutin; Tom'un Can'ı tanımasına yardım etmez."),
        ("Hi Tom! I've got long red hair, and I'm wearing a red jacket and red trainers. See you!", "Resimle uyumsuz betimleme."),
        ("Hi Tom! My favourite lesson is English, and my best friend's name is Ali. See you!", "Tanınmaya yardım etmez.")],
  ilke="Mesajın amacına (tanınmak) uygun bilgiyi seç.", veri="Can: kıvırcık siyah saç, gözlük, mor kapüşonlu, kot.", sonuc="İlk seçenek.",
  g=sahne(dict(bg="ap_sehir", kisiler=[("can", "on_el_sallama", 0.5, 0.72)])), cizim="Şehirde el sallayan Can.", uyaran="resim", beceri="amaca uygun mesaj")

# 14
T("K8 Boşluk doldurma", "orta", "W5", "Ece is texting her grandma.\n\n**Which of the following completes Ece's message?**",
  "My pink dress and my pink trainers.",
  [("My blue jeans and a black jumper.", "Büyükannenin 'Pink!' cevabıyla çelişir."), ("I go to bed at nine o'clock.", "Soruya cevap değil."), ("I've got two pigtails.", "Kıyafet sorusuna cevap değil.")],
  "Mesaj soruya cevap vermeli ve sonraki mesajla uyumlu olmalı.", "Nine: 'What are you wearing for the school show?' … 'Pink! Your favourite colour!'", "İlk seçenek.",
  g=sohbet("nine", "ece", [("sol", "What are you wearing for the school show?"), ("sag", "______"), ("sol", "Pink! Your favourite colour!")]), cizim="Nine ile Ece'nin mesajlaşması.", uyaran="sohbet ekranı", beceri="mesaj yazma")

# 15
T("Tip3k Karar", "zor", "W4",
  "Read Ali's text and look at the pictures.\n\"On Mondays I get up at half past six. I go to school at half past seven. After school I go to football practice at four o'clock. Then I do my homework at six. I'm very busy!\"\n\n**Which title is the best for Ali's text?**",
  "My Busy Monday",
  [("My Favourite Clothes", "Metinde kıyafet yok."), ("My Best Friend", "Metin bir arkadaşı anlatmıyor."), ("My Lazy Sunday", "Metin pazartesi ve yoğun bir gün.")],
  "Başlık metnin konusunu ve gününü yansıtmalı.", "Pazartesi, yoğun program.", "My Busy Monday.",
  g=rutin([(6, 30), (7, 30), (4, 0), (6, 0)], ["yatak_yan", "okul_cantasi", "futbol_topu", "kitap_acik"]), cizim="Ali'nin pazartesi şeridi.", uyaran="metin + resim", beceri="başlık seçme")

# 16
T("K3 Olumsuz kök", "kolay", "W6", kt="olumsuz",
  kok="You finished your paragraph about your daily routine.\n\n**Which question should you <u>NOT</u> ask yourself?**",
  dogru="Is my handwriting the same as my friend's?",
  celd=[("Did I use capital letters?", "Yazı kontrolü için uygun."), ("Did I use full stops?", "Yazı kontrolü için uygun."), ("Did I write the activities in order?", "Yazı kontrolü için uygun.")],
  ilke="Yazıyı değerlendirirken içerik ve biçim sorularını sor.", veri="El yazısının arkadaşınınkiyle aynılığı bir ölçüt değil.", sonuc="İlk seçenek.", uyaran="metin", beceri="öz değerlendirme")

# 17
T("K1 Öncüllü", "orta", "W6",
  "Kerem checked his paragraph and filled in the checklist.\n\nI. Kerem used capital letters.\nII. Kerem checked his spelling.\nIII. Kerem wrote the sentences in order.\n\n**Which of the statements above are correct?**",
  "I and III",
  [("I only", "Sıralamayı atlama."), ("II and III", "Yazım kontrolünde çarpı olduğunu görmeme."), ("I, II and III", "Tabloyu dikkatli okumama.")],
  "Kontrol listesindeki ✓ ve ✗ işaretlerini oku.", "Capital letters ✓, spelling ✗, order ✓.", "I ve III.",
  tablo=dict(baslik=["My checklist", "✓ / ✗"], satirlar=[["I used capital letters.", "✓"], ["I checked my spelling.", "✗"], ["I wrote the sentences in order.", "✓"]]),
  uyaran="tablo", beceri="öz değerlendirme")

# 18
T("K7 Sıralama", "kolay", "W2", "Look at the word cards from Ece's model sentence.\n\n**Which order makes a correct sentence?**", "II – I – III – IV",
  [("I – II – III – IV", "Fiili özneden önce koyma."), ("II – III – I – IV", "'wearing'i sona atma."), ("IV – I – II – III", "Zaman ifadesini başa alıp fiili özneden önce koyma.")],
  "Özne + fiil + nesne + zaman.", "I wearing, II I'm, III a yellow raincoat, IV today.", "I'm wearing a yellow raincoat today.",
  g=kartlar(["wearing", "I'm", "a yellow raincoat", "today"], ["I", "II", "III", "IV"]), cizim="Sözcük kartları.", uyaran="resim", beceri="model cümle kurma")

# 19
T("K6 Eşleştirme", "zor", "W4",
  "Elif wrote about her family. Look at the picture: I Grandma, II Grandpa, III Dad, IV Mum.\n1. He has got a cap and a moustache.\n2. She has got grey hair and glasses.\n3. He is wearing a checked shirt.\n4. She is wearing an orange top.\n\n**Which of the following is correct?**",
  "1 – II, 2 – I, 3 – III, 4 – IV",
  [("1 – III, 2 – I, 3 – II, 4 – IV", "Babanın bıyığına bakıp kasketi atlama."), ("1 – II, 2 – IV, 3 – III, 4 – I", "Gri saçlı nineyi anneyle karıştırma."), ("1 – II, 2 – I, 3 – IV, 4 – III", "Kareli gömleği anneye verme.")],
  "Her cümlenin ipucunu (kasket, gri saç, kareli gömlek, turuncu üst) resimle eşle.", "Nine gri saç-gözlük, dede kasket-bıyık, baba kareli gömlek, anne turuncu üst.", "1–II, 2–I, 3–III, 4–IV.",
  g=dizi([("nine", "on_duz"), ("dede", "on_duz"), ("baba", "on_duz"), ("anne", "on_duz")], ["I", "II", "III", "IV"]), cizim="Nine, dede, baba, anne.", uyaran="resim", beceri="betimleme cümleleri")

# 20
T("K2 En uygun", "kolay", "W6", "Ece finished writing her paragraph about her morning.\n\n**What should she do next?**", "Read it again and correct the mistakes.",
  [("Throw it away and never read it.", "Öz değerlendirmeyi atlar."), ("Copy her friend's paragraph.", "Kopyalama uygun değil."), ("Write the same sentences again.", "Gereksiz tekrar.")],
  "Yazdıktan sonra okuyup düzeltilir.", "Yazma sürecinin son adımı gözden geçirmedir.", "İlk seçenek.", uyaran="durum", beceri="gözden geçirme")

# ---------------- OYSS
O("kolay", "W4", "Look at Zeynep's picture.",
  [("Write three sentences about Zeynep's hair and clothes.", "She has got a brown ponytail. She is wearing a light blue jumper. She is wearing white trainers. (Her cümle 2 puan.)", 6, "Zeynep'in at kuyruğu, açık mavi kazağı ve beyaz spor ayakkabısından her doğru cümle 2 puan.")],
  "Resme bakarak betimleme yazma.", g=sahne(dict(bg="ap_okul_bahce", kisiler=[("zeynep", "on_duz", 0.5, 0.72)])), cizim="Zeynep.", uyaran="resim", beceri="betimleme yazma")
O("orta", "W3", "Look at Kerem's day.",
  [("Write a paragraph about Kerem's day. Use 'first', 'then', 'after that' and the times.",
    "First, Kerem gets up at seven. Then, he goes to school at eight. After that, he does his homework at four. He goes to bed at half past nine. (Sıra sözcükleri 3 + saatler 3 + dil 2 puan.)", 8,
    "Sıra sözcüğü ya da saatler eksik ise 3–5 puan.")],
  "Rutin paragrafı düzenleme.", g=rutin([(7, 0), (8, 0), (4, 0), (9, 30)], ["yatak_yan", "okul_servisi", "kitap_acik", "yatak_yan"]), cizim="Kerem'in günü.", uyaran="resim", beceri="paragraf yazma")
O("orta", "W2", "Read Elif's model text.\n\"I get up at seven o'clock. First, I wash my face and brush my teeth. Then, I have breakfast with my family at half past seven. After that, I go to school by school bus at eight o'clock.\"",
  [("Write two words Elif uses to show order.", "first, then, after that (her biri 1 puan).", 2, None),
   ("Write about your morning like Elif. Write three sentences.", "I get up at half past six. First, I brush my teeth. Then, I have breakfast at seven. (Her cümle 2 puan.)", 6, "Sıralı sabah cümlelerinden her biri 2 puan; sıra sözcüğü (first/then) hiç yoksa 1 puan düşülür.")],
  "Modeli kullanarak yazma.", uyaran="model metin", beceri="modelden yazma")
O("zor", "W5", "Your pen friend Tom is coming to your city. He doesn't know you.",
  [("Write a message to Tom. Describe your hair and your clothes. Write 3–4 sentences.",
    "Hi Tom! I've got short black hair and brown eyes. I'm tall. I'm wearing a green jacket and jeans. See you! (Betimleme 4 + kıyafet 2 + dil 2 puan.)", 8, "İçerik var, dil hatalı ise 4 puan.")],
  "Amaca uygun mesaj yazma.", g=sahne(dict(bg="ap_sehir", kisiler=[("can", "on_el_sallama", 0.5, 0.72)])), cizim="Şehirde bekleyen öğrenci (örnek).", uyaran="durum + resim", beceri="mesaj yazma")
O("zor", "W6", "Read Defne's text.\n\"I have got long red hair. I am wearing red jacket. i like my red trainers.\"",
  [("Find two mistakes and write the correct sentences.", "I am wearing a red jacket. I like my red trainers. (Her düzeltme 3 puan.)", 6, "'a red jacket' ya da büyük harfle 'I like' düzeltmelerinden yalnız biri doğruysa 3 puan."),
   ("Write one thing Defne can add to her text.", "Her eye colour / Her trousers / Her hairstyle … (Örn. My eyes are green.)", 2, None)],
  "Yazıyı değerlendirip düzeltme.", uyaran="metin", beceri="öz/akran değerlendirme")
