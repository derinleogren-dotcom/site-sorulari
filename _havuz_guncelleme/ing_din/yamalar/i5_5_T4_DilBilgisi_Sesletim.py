# İngilizce 5 · Tema 4 · Dil Bilgisi ve Sesletim
KN = {"KG1": "Karşılaştırma", "KG2": "Değişen ve değişmeyen", "KG3": "Çıkarım", "KG4": "Hatayı bulma", "KG5": "Koşul değişince", "KG6": "Sonuçtan başa", "KG7": "Temsil değiştirme",
      "KG8": "Ölçütlere göre karar", "KG9": "Gerekli bilgi", "KG10": "Çürüten örnek", "KG13": "Sınır koşulu", "KG14": "Kuralı uygulama", "KG15": "İki kaynağı birleştirme", "KG17": "Neden-sonuç", "KG18": "Kanıt seçme"}
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, beceri=alan, tip=KN[kurgu], neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran, baglam=True, kok_tipi="olumlu",
             belge=None, tablo=None, secenek_sutun=None, uzun_sikli=max(len(x) for x in s["secenekler"]) > 60)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    d.update(k); return d
def onar(harf, a, b, c, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [2, 9, 11, 13, 14, 16, 18, 20]
BO = [2, 3]
T = {
1: yen("KG15", "ev robotunun programı", "5 ve 15 ile aynı tek boşluk; sahnede gazete havada duruyordu",
  "Robi is a home robot. It helps the Aksoy family every day. Elif reads Robi's programme and writes a sentence about it.\n\n**Which sentence is correct?**",
  sec("B", "Robi washes the dishes at nine.", [
    ("Robi wash the dishes at nine.", "Saati doğru okur ama tekil özneyle fiile ek getirmez."),
    ("Robi washes the dishes at eleven.", "Fiili doğru yazar, çiçek sulama saatini bulaşık saati sanır."),
    ("Robi washs the dishes at nine.", "Saati doğru okur; -sh ile biten fiile yalnız -s ekler.")]),
  "Tekil 3. kişide fiil -s alır; -sh ile biten fiillere -es eklenir.", "Program: 9.00 wash the dishes. wash → washes.", "Hem programa hem dil bilgisine uyan cümle B'dir.",
  lambda y: K8.ekran(y, "ROBI · Every Day", [("7.00", "make breakfast"), ("9.00", "wash the dishes"), ("11.00", "water the flowers"), ("15.00", "clean the floor")], H=880), "belge", "Robotun saatleri ve işleri yalnız ekrandadır."),
3: onar("A", "'Doesn't'tan sonra fiile yeniden -s eklenebileceğini sanır.", "I. cümledeki 'doesn't works' hatasını fark etmez.", "Üç cümleyi de doğru sayar; 'doesn't'tan sonra fiil yalın olmalıdır."),
4: yen("KG17", "gece çalışan otobüs şoförü", "1. OYSS ile aynı aile işaret tablosu",
  "Kerem writes about his aunt:\n\n<i>\"My aunt is a bus driver. She works at night and comes home at six in the morning. So she ______ in the morning.\"</i>\n\n**Which of the following completes the text?**",
  sec("B", "usually sleeps", [
    ("usually sleep", "Anlamı doğru bulur ama 'she' ile fiile -s eklemez."),
    ("sleeps usually", "Fiili doğru yazar, sıklık zarfını fiilden sonraya koyar."),
    ("doesn't sleeps", "Olumsuz yapar ve 'doesn't'tan sonra -s ekini bırakır.")]),
  "Sıklık zarfı ana fiilden önce gelir ve 'she' ile fiil -s alır.", "Gece çalışan teyze sabah uyur: she + usually + sleeps.", "Boşluğa 'usually sleeps' gelir.", zorluk="orta"),
5: yen("KG6", "aile bilgi yarışması", "1 ve 15 ile aynı tek boşluklu mesaj",
  "Ada plays a family quiz on TV. She sees the answer first, and she must find the question.\n\n**Which question should Ada ask?**",
  sec("B", "Do your parents work in a school?", [
    ("Does your parents work in a school?", "'Parents' sözcüğünün çoğul olduğunu düşünmez."),
    ("Do your mother work in a school?", "Cevaptaki 'they' yerine tek kişiyi sorar."),
    ("Are your parents work in a school?", "Yardımcı fiil olarak 'do' yerine 'are' kullanır.")]),
  "Kısa cevaptaki özne ve yardımcı fiil sorudakiyle aynıdır.", "'Yes, they do.' → Do + çoğul özne (your parents) + yalın fiil.", "Doğru soru B'dir.",
  lambda y: K8.ekran(y, "FAMILY QUIZ", [("Answer", "Yes, they do. They are teachers."), ("Question", "_________________________ ?")], H=620), "belge", "Sorusu bulunacak cevap yalnız ekrandadır."),
6: onar("C", "Günü doğru bulur ama 'he' ile 'plays' yazmaz.", "Cümleyi doğru kurar, perşembe günkü futbolu satranç sanır.", "'Play' fiilinden önce gereksiz yere 'is' kullanır."),
7: onar("A", "'My parents' çoğul olduğu hâlde 'doesn't' yazar.", "Birinciyi doğru yazar, 'my aunt' ile fiile -s eklemez.", "İki cümlede de tekil ile çoğul öznenin fiilini karıştırır."),
8: yen("KG7", "bir haftalık iş çizelgesi", "18 ile aynı sözcük kartı sıralama",
  "Arda watches his dad for a week and makes a table. In his English book, <i>always</i> means seven days, <i>sometimes</i> means two or three days, and <i>never</i> means zero days.\n\n**Which sentence is correct?**",
  sec("A", "My dad always walks the dog.", [
    ("My dad walks always the dog.", "Zarfı doğru seçer ama fiilden sonraya koyar."),
    ("My dad always washes the car.", "İki günlük işi her gün yapılan iş sayar."),
    ("My dad never cook dinner.", "Zarfı doğru seçer ama 'cook' fiiline -s eklemez.")]),
  "Gün sayısı sıklık zarfına çevrilir; zarf fiilden önce yazılır, fiil -s alır.", "Köpek 7 gün → always; araba 2 gün → sometimes; yemek 0 gün → never cooks.", "Doğru cümle 'My dad always walks the dog.'dur.",
  lambda y: K8.tablo(y, "DAD'S WEEK", ["Activity", "How many days?"], [["walk the dog", "7"], ["wash the car", "2"], ["cook dinner", "0"]], ilk_gen=0.5, renk="turuncu", H=640), "tablo", "Gün sayıları yalnız tablodadır."),
10: yen("KG2", "'s ne anlama geliyor?", "9 ile aynı veri (yemek pişirme günleri) ikinci kez soruluyordu",
  "Ms. Kaya says, \"The letters <b>'s</b> can mean 'is', but they can also show that something belongs to a person.\" She writes three sentences.\n\nI. My mum's a nurse.\nII. My mum's car is red.\nIII. My mum's cooking now.\n\n**In which sentences does 's mean \"is\"?**",
  sec("C", "I and III", [
    ("I only", "'Is cooking' yapısının kısa yazılışını tanımaz."),
    ("II only", "Sahiplik bildiren 's'yi 'is' sanır; cümlede ayrıca 'is' vardır."),
    ("I, II and III", "Her 's'yi 'is' diye açar; 'My mum is car' anlamsızdır.")]),
  "'s'nin yerine 'is' konur; cümle anlamlı kalıyorsa kısaltmadır, yoksa sahiplik bildirir.", "My mum is a nurse ✓ · My mum is car ✗ · My mum is cooking ✓", "I ve III'te 's 'is' anlamına gelir."),
12: onar("A", "'Family' sözcüğünü ikinci heceyi vurgulayarak okur.", "'Grandmother' sözcüğünde vurgunun ilk hecede olduğunu bilmez.", "'Cousin' sözcüğünde vurgunun son hecede olduğunu sanır."),
15: yen("KG10", "kuralı bozan soru", "1 ve 5 ile aynı tek boşluklu mesaj",
  "Yusuf writes a rule about family questions:\n\n<i>\"I always use <b>Does</b> in questions about my family.\"</i>\n\nElif says, \"No, that isn't always correct.\" She writes a <b>correct</b> question to show this.\n\n**Which question does Elif write?**",
  sec("D", "Do your cousins live near you?", [
    ("Does your sister like music?", "Soru doğrudur ama 'Does' ile kurulmuş; Yusuf'un kuralını destekler."),
    ("Do your brother play chess?", "'Do' ile başlar ama 'your brother' tekildir; soru yanlıştır."),
    ("Does your uncle drive a taxi?", "Soru doğrudur ama kuralın bozulduğunu göstermez.")]),
  "Kuralı çürüten örnek hem doğru olmalı hem de 'Does' kullanmamalıdır; çoğul özneyle 'Do' gelir.", "your cousins = they → Do. Sister, brother, uncle tekildir → Does.", "Elif'in sorusu 'Do your cousins live near you?' sorusudur."),
17: onar("D", "II. sorudaki düşen tonlamayı yanlış sanır; 'What' sorusu düşerek biter.", "Evet/hayır sorusunun (III) düşen tonlamayla bittiğini sanır.", "Üç oku da doğru sayar; III. soru yükselen tonlama ister."),
19: yen("KG4", "cümle dönüştürme basamakları", "resimle ilgisi olmayan cümleler; dört öğrenci yorumu kalıbı",
  "Mina changes one sentence step by step. She makes a mistake in one step.\n\n**In which step is Mina's mistake?**",
  sec("C", "Step 3", [
    ("Step 1", "'Drives' fiilini hatalı sanır; 'my uncle' tekil olduğu için doğrudur."),
    ("Step 2", "'Doesn't'tan sonra fiilin yalın geldiğini bilmez; basamak doğrudur."),
    ("Step 4", "Kısa cevabın 'he does' ile bittiğini bilmez; basamak doğrudur.")]),
  "'Does' ile kurulan soruda ana fiil -s almaz.", "3. basamak: 'Does my uncle drives …?' → 'Does my uncle drive …?'", "Hata üçüncü basamaktadır.",
  lambda y: K8.akis(y, ["My uncle drives a taxi.", "My uncle doesn't drive a taxi.", "Does my uncle drives a taxi?", "Yes, he does."], baslik="Mina's steps: + / – / question / answer", sutun=2, renk="mor"), "şema", "Basamaklar yalnız şemadadır."),
}
O = {
1: dict(karar="onar", kurgu="KG7", parts=[
  ("Write what Mum does every day. Write one sentence.", "Mum cooks every day. / Mum reads every day.", 2, (1, "Etkinliği doğru bulup fiile -s eklemeyen cevap (\"Mum cook\") 1 puan alır.")),
  ("Write what Grandma doesn't do every day.", "Grandma doesn't ride a bike every day.", 3, (1, "Bisikleti doğru bulup 'don't ride' ya da 'doesn't rides' yazan cevap 1 puan alır.")),
  ("Ece says, \"Does Dad cooks every day?\" Explain her mistake and write the question correctly. You can explain in Turkish.", "'Does' kullanılınca fiil -s almaz: Does Dad cook every day?", 4, (2, "Doğru soruyu yazıp nedenini açıklamayan cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG1", parts=[
  ("Write a sentence about Mum. Use the number in the chart.", "Ali's mum cooks five days a week.", 2, (1, "Sayıyı doğru okuyup fiile -s eklemeyen cevap 1 puan alır.")),
  ("Write a negative sentence about Dad. Use 'doesn't'.", "Ali's dad doesn't cook every day.", 3, (1, "Bilgi doğru, yapı 'don't cook' ya da 'doesn't cooks' ise 1 puan.")),
  ("Compare Mum and Grandma in one sentence. Use 'but'.", "Mum cooks five days a week, but Grandma cooks three days a week.", 4, (2, "İki sayıyı doğru verip 'but' ile bağlamayan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG4", parts=[
  ("Write the first sentence of the e-mail correctly.", "My brother plays the guitar.", 2, None),
  ("Write the second and third sentences correctly.", "He practises every evening. My parents love his music.", 4, (2, "'practises' ya da 'love' düzeltmesinden yalnız biri doğruysa 2 puan.")),
  ("Yusuf asks, \"Why don't we write 'loves' with 'my parents'?\" Answer his question. You can write in Turkish.", "Because 'my parents' means 'they'. / Özne çoğuldur, -s yalnız he/she/it ile gelir.", 3, (1, "Yalnız \"It's wrong\" diyen, özneden söz etmeyen cevap 1 puan alır."))]),
}
