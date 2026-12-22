# İngilizce 5 · Tema 4 · Konuşma
KN = {"KG1": "Karşılaştırma", "KG2": "Değişen ve değişmeyen", "KG3": "Çıkarım", "KG4": "Hatayı bulma", "KG5": "Koşul değişince", "KG6": "Sonuçtan başa", "KG7": "Temsil değiştirme",
      "KG8": "Ölçütlere göre karar", "KG9": "Gerekli bilgi", "KG10": "Çürüten örnek", "KG13": "Sınır koşulu", "KG14": "Kuralı uygulama", "KG15": "İki kaynağı birleştirme", "KG17": "Neden-sonuç", "KG18": "Kanıt seçme"}
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, beceri=alan, tip=KN[kurgu], neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran, baglam=True, kok_tipi="olumlu",
             belge=None, tablo=None, secenek_sutun=None, uzun_sikli=max(len(x) for x in s["secenekler"]) > 60)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    d.update(k); return d
def onar(harf, a, b, c, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [9, 19, 20]
BO = [2]
T = {
1: yen("KG9", "konuşma için eksik sayı", "çeldiriciler konuyla ilgisizdi (en sevdiğin renk, kütüphane); doğru şık bariz",
  "Zeynep is preparing a talk: \"Who Cooks at Home?\" One number is missing from her table, so she calls Uncle Selim.\n\n**Which question should Zeynep ask him?**",
  sec("D", "How often do you cook at home?", [
    ("What do you cook at home?", "Yemeğin adını sorar; tabloda gün sayısı eksiktir."),
    ("Who do you cook with at home?", "Birlikte pişirdiği kişiyi sorar, sayı öğrenmez."),
    ("Where do you eat at weekends?", "Yemek yenen yeri sorar; tablodaki bilgiyle ilgisi yoktur.")]),
  "Sorulacak soru eksik bilginin türüne uymalıdır: gün sayısı için 'How often' kullanılır.", "Tablonun sütunu 'Days a week'; Uncle Selim satırı boş.", "Zeynep amcasına ne sıklıkla yemek yaptığını sorar.",
  lambda y: K8.tablo(y, "WHO COOKS AT HOME?", ["Person", "Days a week"], [["Mum", "4"], ["Dad", "3"], ["Uncle Selim", "?"]], ilk_gen=0.5, renk="turuncu", H=620), "tablo", "Eksik bilginin gün sayısı olduğu yalnız tablodan anlaşılır."),
2: onar("D", "Amcayı doğru söyler ama erkek için 'she' kullanır.", "'This is' ile 'He is' kalıplarının yerini değiştirir.", "İki cümlede de 'is' fiilini yazmayı unutur."),
3: onar("A", "Yaşı gösteren satırı okumaz, II. cümleyi atlar.", "Karttaki 'bread' sözcüğünü pasta sanır, I. cümleyi atlar.", "III. cümleyi karttaki ekmek bilgisiyle karşılaştırmaz.",
  veri="Kart: Konya, 68 yaş, ekmek yapar, her sabah yürür. III. cümlede ekmek yerine 'cakes' geçer."),
4: onar("D", "Satranç oynayan baba ile büyükbabayı görmez; cümle doğrudur.", "Kitap okuyan anneyi fark etmez; cümle fotoğrafa uygundur.", "Halının üstündeki kediyi görmez; cümle fotoğrafa uygundur.",
  veri="Fotoğrafta baba ile büyükbaba satranç oynuyor, anne kitap okuyor, kedi halının üstünde.", sonuc="Büyükbaba uyumadığı için Can D'yi söyleyemez."),
5: onar("A", "'Do you …?' sorusuna 'Yes, I am' ile cevap verir.", "'No' dedikten sonra her zaman yardım ettiğini söyleyip çelişir.", "Ev işi sorusuna anne babasının mesleğiyle cevap verir."),
6: yen("KG8", "bisiklet tamiri için yardım isteme", "Okuma 6 ve Yazma 6 ile aynı 'boş kutulu plan' sorusu",
  "Ada wants to ride her bike now, but it is broken. She needs a person who can repair bikes and who is free now.\n\n**What should Ada say?**",
  sec("C", "Kaan, can you repair my bike, please?", [
    ("Dad, can you repair my bike, please?", "Babanın tamir bildiğini görür, işte olduğunu atlar."),
    ("Mum, can you repair my bike, please?", "Annenin boş olduğunu görür, tamir bilmediğini atlar."),
    ("Grandpa, can you repair my bike, please?", "Dedenin tamir bildiğini görür, uyuduğunu atlar.")]),
  "Seçilen kişi iki koşula birden uymalıdır: tamir edebilmeli ve şu an boş olmalı.", "Dad: yes / at work · Mum: no / free · Kaan: yes / free · Grandpa: yes / sleeping", "Ada, Kaan'dan yardım ister.",
  lambda y: K8.tablo(y, "WHO CAN HELP ADA?", ["Person", "Repairs bikes?", "Now"], [["Dad", "yes", "at work"], ["Mum", "no", "free"], ["Kaan", "yes", "free"], ["Grandpa", "yes", "sleeping"]], ilk_gen=0.28, renk="mavi", H=760), "tablo", "Kimin ne yapabildiği ve ne durumda olduğu yalnız tablodadır."),
7: onar("B", "Babanın iş yerini annenin satırına da yazar.", "Annenin gece çalışma bilgisini babaya da verir.", "Notlardaki doktor ile aşçıyı ters kişilere verir.", gorsel=None,
  istem="Two scenes side by side with a thin white gap between them. Left: a hospital corridor at night, a dark sky and a crescent moon in the window, a woman doctor in a white coat with a stethoscope walks and reads a chart. Right: a bright restaurant kitchen, a man in a white chef hat and apron stirs soup in a big pot that stands on the stove. Different people, no patients, no clocks, no writing."),
8: onar("A", "Babayı daha uyanmadan işe gönderir.", "Eve dönüşü işe gidişten önce söyler.", "Yatmadan önceki hikâyeyi akşam yemeğinden önceye koyar.",
  veri="Kalkış 7 (II), işe gidiş 8 (III), eve dönüş ve yemek 6 (I), yatmadan önce hikâye (IV)."),
10: yen("KG4", "konuşma notu ile cümleler", "9 ile aynı anket verisi ikinci kez soruluyordu",
  "Umut makes a note card and writes four sentences for his talk:\n\n1. My aunt Derya is a pilot.\n2. She gets up at four o'clock.\n3. In her free time, she paints pictures.\n4. On Sundays, we go to her house.\n\n**Which sentence is different from his notes?**",
  sec("D", "Sentence 4", [
    ("Sentence 1", "Karttaki meslek satırına bakmaz; cümle notla aynıdır."),
    ("Sentence 2", "4.00 ile 'four o'clock' yazımını eşlemez; bilgi aynıdır."),
    ("Sentence 3", "'Painting' ile 'paints pictures' anlatımını farklı sanır.")]),
  "Her cümle karttaki satırıyla karşılaştırılır; ziyarete kimin gittiğine dikkat edilir.", "Kart: 'Sundays – comes to our house'. Cümle 4: 'we go to her house'.", "Notlara uymayan cümle dördüncüsüdür.",
  lambda y: K8.tablo(y, "AUNT DERYA", ["", ""], [["Job", "pilot"], ["Gets up", "at 4.00"], ["Free time", "painting"], ["Sundays", "comes to our house"]], ilk_gen=0.35, renk="mor", H=700), "tablo", "Notlar yalnız karttadır."),
11: yen("KG17", "arkadaşın üzücü haberi", "tek sözcükle çözülen ikon eşleme",
  "Two friends are talking at break time:\n\n<i>Ege: \"You are very quiet today, Naz.\"\nNaz: \"Yes. My grandma is in hospital, and I miss her.\"\nEge: \"______ I hope she gets well soon.\"</i>\n\n**Which of the following completes the conversation?**",
  sec("B", "I'm sorry to hear that.", [
    ("I'm happy to hear that.", "Üzücü habere sevinç bildiren kalıpla karşılık verir."),
    ("I'm sorry, I'm late today.", "'Sorry' sözcüğünü görür ama özür kalıbını seçer."),
    ("I'm fine, thank you.", "Kendi hâli sorulmuş gibi cevap verir.")]),
  "Karşılık, konuşanın duygusuna uygun olmalıdır; üzücü haberde 'I'm sorry to hear that.' denir.", "Büyükanne hastanede, Naz onu özlüyor; Ege 'gets well soon' diyor.", "Boşluğa 'I'm sorry to hear that.' gelir."),
12: onar("B", "3. cümlede geçmeyen okul derslerini konuşmada var sayar.", "Konuşmanın başındaki selamı görmez, 1'i yanlış sayar.", "Kız kardeşin adını ve yaşını veren cümleyi atlar."),
13: onar("C", "Okulun nasıl geçtiği sorusuna uygun cevabı hatalı sanır.", "Ödev sorusuna verilen uygun cevabı hatalı sanır.", "Makarna sözüne verilen uygun cevabı hatalı sanır."),
14: yen("KG18", "arkadaşının konuşmasını dinleme", "doğru şık, ötekiler konu dışı olduğu için hemen bulunuyordu",
  "Ms. Kaya listens to Deniz's talk and writes on his card:\n\n<i>\"Well done! You use <b>two family words</b> in one sentence.\"</i>\n\n**Which sentence in Deniz's talk shows this?**",
  sec("B", "My aunt and my cousins live next door.", [
    ("My mother has got a small red car.", "Aile sözcüğü geçer ama yalnız bir tanedir (mother)."),
    ("My best friend and I play football.", "İki kişiyi yeterli sayar; 'friend' aile sözcüğü değildir."),
    ("I get up at seven o'clock every day.", "Rutin cümlesini seçer; içinde aile sözcüğü yoktur.")]),
  "Kanıt cümlesinde öğretmenin söylediği özellik bulunmalıdır: iki aile sözcüğü.", "aunt + cousins = iki aile sözcüğü; öteki cümlelerde bir tane var ya da hiç yok.", "Kanıt 'My aunt and my cousins live next door.' cümlesidir."),
15: yen("KG6", "balık tutma üzerine mesajlaşma", "çeldiriciler dil bilgisiyle eleniyordu; dört birimde aynı tamamlama",
  "Can is chatting with his cousin Ela. One of Ela's questions is missing.\n\n**Which question does Ela ask?**",
  sec("C", "Who do you go fishing with?", [
    ("Where do you go fishing?", "'Boat' sözcüğüne bakıp yer sorulduğunu sanır."),
    ("When do you go fishing?", "Zamanı sorar; Can cumartesiyi zaten söylemiştir."),
    ("Why do you go fishing?", "Neden sorar; cevap 'because' ile başlamıyor.")]),
  "Cevap 'With my grandpa' ise soru kişiyi sorar: 'Who … with?'", "Can'ın cevabı: 'With my grandpa. He's got a boat.'", "Ela, Can'ın kiminle balığa gittiğini sorar.",
  lambda y: K8.telefon(y, "Can", [("sol", "I go fishing every Saturday.", "17.02"), ("sag", "Really? ____________ ?", "17.03"), ("sol", "With my grandpa. He's got a boat.", "17.04"), ("sag", "That's great!", "17.05")]), "belge", "Eksik soruyu belirleyen cevap yalnız mesaj ekranındadır."),
16: yen("KG14", "meslek tanıtma modeli", "resimde olmayan sözcüğü bulma; 'blackboard' hemen eleniyordu",
  "The teacher writes a model for a short talk:\n\n<b>1st sentence:</b> the person's job\n<b>2nd sentence:</b> what the person does at work\n\n<i>\"My father is a farmer. He grows tomatoes.\"</i>\n\n**Which talk follows the model?**",
  sec("C", "My mother is a teacher. She teaches maths.", [
    ("My mother is a teacher. She likes music.", "Mesleği söyler, ikinci cümlede işi değil zevki anlatır."),
    ("My mother teaches maths. She is a teacher.", "İki bilgiyi de verir ama modelin sırasını bozar."),
    ("My mother is a teacher. She is very tall.", "Mesleği söyler, ikinci cümlede dış görünüşü anlatır.")]),
  "Model iki basamaklıdır: önce meslek, sonra iş yerinde yapılan iş.", "is a teacher → meslek; teaches maths → yaptığı iş.", "Modele uyan konuşma C'dir."),
17: onar("B", "Babanın satırına bakmaz; II. cümle de doğrudur.", "Büyükannenin gazete okumadığını tabloda görmez.", "Üç cümleyi de doğru sayar, III'ü tabloyla karşılaştırmaz."),
18: onar("D", "Büyükbabanın cevabını Ali'nin aramasından önceye koyar.", "Teklif kabul edilirken karşı selamı atlar.", "Saat sorulmadan saati söyleyen kartı koyar."),
}
O = {
1: dict(karar="onar", kurgu="KG9", parts=[
  ("Write a question about the number of people in Ece's family.", "How many people are there in your family?", 2, (1, "\"How many people your family?\" gibi fiili eksik soru 1 puan alır.")),
  ("Write a question about a family member's job and a question about a family member's hobby.", "What does your father do? What is your sister's hobby?", 4, (2, "Meslek ya da hobi sorusundan yalnız biri doğruysa 2 puan.")),
  ("Can wants to ask Ece about her favourite school subject. Decide if this is a good idea for this interview and explain why.", "No, because the interview is about the family, not about school.", 3, (1, "\"No\" yazıp konunun aile olduğunu belirtmeyen cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG15", parts=[
  ("Write what Grandma does at 9 a.m.", "She goes to the market. / She goes shopping.", 2, (1, "Yalnız \"market\" yazıp cümle kurmayan cevap 1 puan alır.")),
  ("Tell Mina the best time to visit Grandma and explain why.", "Visit her at 4 p.m. because she is at home and free.", 4, (2, "Saati doğru yazıp büyükannenin boş olduğunu belirtmeyen cevap 2 puan alır.")),
  ("Mina says, \"I want to call her at 9 p.m.\" Write a polite answer to Mina and give a reason.", "Sorry, that's too late. She goes to bed at 9 p.m.", 4, (2, "Uygun olmadığını söyleyip uyku saatini belirtmeyen cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG7", parts=[
  ("Write three sentences about what the family members are doing.", "My father is playing chess with my grandfather. My mother is reading a book. Our cat is on the carpet.", 6, (4, "Üç karttan yalnız ikisi için doğru cümle varsa 4, biri için varsa 2 puan.")),
  ("Write how you feel on Sundays and explain why.", "I feel happy on Sundays because we are all together.", 4, (2, "Duyguyu yazıp nedenini yazmayan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG17", parts=[
  ("Write how you feel before and after a talk in class.", "I feel nervous before my talk, but I feel happy after it.", 4, (2, "Önceki ya da sonraki duygudan yalnız biri yazılmışsa 2 puan.")),
  ("Your friend speaks very fast in a talk. Explain why this is a problem and write one piece of advice.", "We can't understand the talk. Please speak slowly.", 4, (2, "Sorunu ya da öneriyi yazıp ötekini boş bırakan cevap 2 puan alır.")),
  ("Write one thing you want to do better in your next talk.", "I want to look at my friends.", 2, (1, "\"I want to be better\" gibi somut olmayan cevap 1 puan alır."))]),
}
