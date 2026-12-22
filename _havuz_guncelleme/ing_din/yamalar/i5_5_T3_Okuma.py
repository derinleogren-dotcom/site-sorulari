# İngilizce 5 · Tema 3 · Okuma
KN = {"KG1": "Karşılaştırma", "KG2": "Değişen ve değişmeyen", "KG3": "Çıkarım", "KG4": "Hatayı bulma", "KG5": "Koşul değişince", "KG6": "Sonuçtan başa", "KG7": "Temsil değiştirme",
      "KG8": "Ölçütlere göre karar", "KG9": "Gerekli bilgi", "KG10": "Çürüten örnek", "KG13": "Sınır koşulu", "KG14": "Kuralı uygulama", "KG15": "İki kaynağı birleştirme", "KG17": "Neden-sonuç", "KG18": "Kanıt seçme"}
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, beceri=alan, tip=KN[kurgu], neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran, baglam=True, kok_tipi="olumlu",
             belge=None, tablo=None, secenek_sutun=None, uzun_sikli=max(len(x) for x in s["secenekler"]) > 60)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    d.update(k); return d
def onar(harf, a, b, c, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [1, 2, 3, 5, 16]
BO = [1, 4]
T = {
4: yen("KG15", "yüzme havuzu kuralları", "Dinleme T14 ile aynı 'What time do you get up on Sundays?' mesajı",
  "Can goes to the swimming pool for the first time. In his bag, there is a towel, a swimsuit and a pair of trainers. He reads the sign at the door.\n\n**What does Can still need?**",
  sec("A", "a swimming cap", [
    ("a swimsuit", "Tabelada görür; Can'ın çantasında zaten mayo olduğunu atlar."),
    ("a towel", "Yüzmeden sonra gerekeceğini düşünür; havlu çantada vardır."),
    ("a pair of shoes", "'Shoes' sözcüğünü görür, önündeki 'No' sözcüğünü atlar.")]),
  "Tabelada istenenler, çantada bulunanlarla karşılaştırılır.", "Tabela: mayo ve bone gerekir, ayakkabı yasak. Çanta: havlu, mayo, spor ayakkabı.", "Can'ın eksik eşyası bonedir.",
  lambda y: K8.afis(y, "CITY SWIMMING POOL", [(None, "Wear a swimsuit and a swimming cap."), (None, "Wash your feet first."), (None, "No shoes near the water!")], H=760, kenar="kagit"), "afiş", "Havuzda neyin gerektiği yalnız tabeladadır.", zorluk="orta"),
6: yen("KG4", "itfaiyecinin günü", "metin ile görsel aynı bilgiyi veriyordu; saatli şerit tekrar",
  "The school newspaper has this text:\n\n<i>\"Mr. Taş is a firefighter. He gets up at six. He starts work at eight. At work, he wears a yellow helmet and big black boots. He goes home at five.\"</i>\n\nThere is an information box next to the text, but one line in the box is wrong.\n\n**What is wrong in the box?**",
  sec("A", "the time he gets up", [
    ("the time he starts work", "Metindeki ilk saati iş saatiyle eşler; kutudaki 8.00 doğrudur."),
    ("the colour of his boots", "Kaskın rengi olan sarıyı botlara da verir."),
    ("the time he goes home", "Kutudaki 5.00'i sabah saati sanır; bilgi metinle aynıdır.")]),
  "Kutudaki her satır metindeki karşılığıyla denetlenir.", "Metin: kalkış 6.00, iş 8.00, siyah bot, eve dönüş 5.00. Kutuda kalkış 7.00.", "Yanlış satır kalkış saatidir.",
  lambda y: K8.tablo(y, "A FIREFIGHTER'S DAY", ["", ""], [["Gets up", "7.00"], ["Starts work", "8.00"], ["Boots", "black"], ["Goes home", "5.00"]], ilk_gen=0.4, renk="kirmizi", H=720), "tablo", "Kutudaki bilgiler yalnız görseldedir."),
7: onar("A", "En erken kalkanı bulurken 6.30 ile 7.00'yi ters karşılaştırır.", "Kerem'in satırındaki 'by bus' bilgisini araba sanır.", "Sütunların yerini karıştırır; arabayla gideni en erken kalkan yapar."),
8: onar("B", "Sabahı öğleden sonradan sonraya koyar; zaman ifadelerine bakmaz.", "Bisiklet resmi ile uyku resminin yerini değiştirir.", "Akşam cümlesiyle başlar; resimlerin sırasını tersinden okur.",
  istem="Three equal panels in a row with thin borders, the same 11-year-old girl in each (brown hair in two bunches, pink dress). Panel 1: morning light in the window, she brushes her teeth at a bathroom sink. Panel 2: she rides a bike in a park with a helmet on, bright afternoon sun. Panel 3: she sleeps in her bed, dark room, moon and stars in the window. Leave an empty white strip under each panel. Do not show any clocks."),
9: onar("D", "Otobüs (10) sütununu yürüyenlerin (14) sütunundan yüksek sanır.", "Altı öğrencilik araba sütununu en yüksek, en yüksek sütunu en alçak okur.", "En çok gideni doğru bulur; araba (6) ile bisikleti (4) karıştırır."),
10: onar("B", "7.30'un 7.00'den daha erken olduğunu düşünür.", "Yusuf'un her gün kahvaltı ettiğini atlar, Elif'i doğru sayar.", "Ali ve Ece'yi doğru bulur, Can'ın karşılaştırmasını saatlerle denetlemez."),
11: onar("D", "'Don't wear sandals' cümlesindeki olumsuzluğu görmez.", "Akşam havanın soğuk olabileceğini söyleyen cümleyi atlar.", "'Bring a hat' yönergesini okumadan 2. cümleyi yanlış sayar."),
12: yen("KG17", "eksik neden cümlesi", "penguen cümlesi tek bakışta bulunuyordu",
  "Pelin writes in her diary, but one sentence is missing.\n\n**Which sentence completes Pelin's diary?**",
  sec("C", "Our first lesson is PE.", [
    ("Our first lesson is art.", "Eşofman ve spor ayakkabının resim dersiyle ilgisini kuramaz."),
    ("My uniform is very old.", "Formayı da çantasına koyduğunu, yani giyeceğini atlar."),
    ("I get up late on Mondays.", "Geç kalkmanın giysi seçimini açıklamadığını fark etmez.")]),
  "Boşluğa, sonraki 'So' cümlesinin nedenini veren bilgi gelir.", "So I wear my tracksuit and trainers → beden eğitimi dersi. Forma öteki dersler için çantada.", "Eksik cümle 'Our first lesson is PE.'dir.",
  lambda y: K8.sayfa(y, "Monday", "I like Mondays! ____________________ So I wear my tracksuit and my trainers to school. I put my school uniform in my bag for the other lessons.", tur="gunluk", boy=44), "belge", "Boşluktan sonraki sonuç cümlesi yalnız günlüktedir."),
13: yen("KG8", "yaz kampında oda arkadaşı", "4. OYSS ile aynı metin; şıkların üçü saçmaydı",
  "Can is going to a summer camp. He writes on the camp form:\n\n<i>\"I go to bed at half past nine, and I get up at seven. I want a roommate with the same hours. I can't sleep in a noisy room.\"</i>\n\nThe camp leader reads the cards of four boys.\n\n**Who is the best roommate for Can?**",
  sec("C", "Rüzgar", [
    ("Ege", "Kalkış saatine bakar; Ege bir buçuk saat geç yatar."),
    ("Arda", "Yatış saatine bakar; Arda iki saat geç kalkar."),
    ("Tuna", "Saatler uyar ama gece davul çalmak odayı gürültülü yapar.")]),
  "Yatma saati, kalkma saati ve sessizlik koşulu birlikte aranır.", "9.30 ve 7.00 olanlar Rüzgar ile Tuna; Tuna gece davul çalıyor.", "En uygun oda arkadaşı Rüzgar'dır.",
  lambda y: K8.tablo(y, "Boys in Camp Group 2", ["Name", "Goes to bed", "Gets up", "At night"], [["Ege", "11.00", "7.00", "reads books"], ["Arda", "9.30", "9.00", "reads books"], ["Rüzgar", "9.30", "7.00", "draws pictures"], ["Tuna", "9.30", "7.00", "plays the drums"]], ilk_gen=0.2, renk="yesil", H=800), "tablo", "Dört çocuğun saatleri ve alışkanlıkları yalnız tablodadır."),
14: onar("B", "Çorap ele değil ayağa giyilir; 'hands' sözcüğünü atlar.", "Bere başa giyilir; yalnız 'warm' ipucuna bakar.", "Güneş gözlüğü göze takılır; 'snowy' ve 'hands' ipuçlarını atlar."),
15: yen("KG3", "mağaza kat rehberi", "resimdeki dört giysiyi sayma; tek bakışta bulunuyordu",
  "Nil is going on a winter holiday. Her feet are cold because her old boots are very small. She also needs something warm for her neck. She reads the guide in the shop.\n\n**Which floors should Nil visit?**",
  sec("B", "the ground floor and the second floor", [
    ("the ground floor and the first floor", "Botu bulur ama kışlık atkıyı yazlık giysi katında arar."),
    ("the first floor and the second floor", "Atkıyı bulur, botların zemin katta olduğunu görmez."),
    ("the second floor and the third floor", "Atkıyı bulur, tatil sözcüğünü oyuncakla ilişkilendirir.")]),
  "Metindeki ihtiyaçlar önce giysi adına, sonra rehberdeki kata çevrilir.", "Ayak → boots, zemin kat. Boyun → scarf, ikinci kat.", "Nil zemin kata ve ikinci kata gitmelidir.",
  lambda y: K8.tablo(y, "SHOP GUIDE", ["", ""], [["Third floor", "toys and games"], ["Second floor", "coats, scarves, gloves"], ["First floor", "T-shirts, shorts, swimsuits"], ["Ground floor", "shoes and boots"]], ilk_gen=0.32, H=720), "tablo", "Hangi katta ne satıldığı yalnız rehberdedir.", zorluk="orta"),
17: yen("KG5", "kış saati duyurusu", "sahne süs; cevap 'sun hat' eşleştirmesiyle bulunuyordu",
  "Ece's school bus always comes at a quarter to eight. On the first day of January, she reads this news on the school website.\n\n**What time does Ece's bus come now?**",
  sec("D", "at a quarter past eight", [
    ("at a quarter past seven", "Yarım saat ekleyeceğine çıkarır; 'later' sözcüğünü ters anlar."),
    ("at a quarter to eight", "Eski saati yazar; duyurudaki değişikliği uygulamaz."),
    ("at eight o'clock", "'Half an hour' ifadesini on beş dakika sanır.")]),
  "Duyurudaki değişiklik eski saate uygulanır.", "Eski saat 7.45; 'half an hour later' = 30 dakika sonra.", "Servis artık 8.15'te gelir.",
  lambda y: F.belge(y, "WINTER HOURS", "From today, the lessons start at nine o'clock.\nThe school buses come half an hour later too.\nPlease wear warm clothes at the bus stop!", ust="School website · News", boy=42), "belge", "Servis saatindeki değişiklik yalnız duyurudadır.", zorluk="zor"),
18: onar("B", "I'i doğru bulur, hafta sonu öğleden sonraki futbolu görmez.", "Hafta içi satırındaki servisi hafta sonu satırında sanır.", "Üç cümleyi de doğru sayar; hafta sonu sabahı servis değil bisiklet vardır."),
19: onar("C", "'I'm fine' cevabını, 'How are you?' sorusundan önceye koyar.", "Mektuba hitapla değil hâl hatır sorusuyla başlar.", "'Love, Defne' kapanışını mektubun ortasına koyar."),
20: yen("KG18", "dergide çalışkan büyükanne", "şemsiyeli çocuk resminden konu bulma; şıkların üçü konu dışı",
  "A magazine has a text about Hatice Hanım. The title of the text is <i>\"An Active Grandmother\"</i>.\n\n**Which sentence supports the title?**",
  sec("A", "She walks for an hour every morning.", [
    ("She has got white hair and blue eyes.", "Dış görünüşü anlatır; hareketli olduğunu göstermez."),
    ("She wears a long skirt and a scarf.", "Giysilerini anlatır; 'active' sözcüğüyle ilgisi yoktur."),
    ("She drinks tea with her friends at five.", "Bir rutindir ama hareket gerektirmez; her rutini kanıt sayar.")]),
  "Başlığı destekleyen cümle, 'active' (hareketli) sözcüğünü örnekler.", "Metindeki dört bilgiden yalnız her sabah bir saat yürümek hareketli olduğunu gösterir.", "Başlığı 'She walks for an hour every morning.' cümlesi destekler.",
  lambda y: K8.sayfa(y, "An Active Grandmother", "Hatice Hanım is seventy-five years old. She has got white hair and blue eyes. She wears a long skirt and a scarf. She walks for an hour every morning. She drinks tea with her friends at five.", tur="dergi", boy=42), "metin", "Metnin tamamı yalnız dergi sayfasındadır.", zorluk="orta"),
}
O = {
2: dict(karar="onar", kurgu="KG15", parts=[
  ("Write the name of the student who goes to school on foot and the time Ali goes to bed.", "Ece; at ten o'clock (22.00)", 4, (2, "İki bilgiden yalnız biri doğruysa 2 puan.")),
  ("Write two sentences about Kerem's day.", "Kerem gets up at seven. He goes to school by bus.", 4, (2, "Kerem hakkında yalnız bir doğru cümle varsa 2 puan.")),
  ("The nurse says, \"Ten hours of sleep is good for you.\" Does Ali sleep ten hours? Explain with the times in the table.", "No. He goes to bed at 22.00 and gets up at 7.30. He sleeps nine and a half hours.", 4, (2, "\"No\" yazıp iki saatten yalnız birini kullanan cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG7", parts=[
  ("Write a title for the pictures.", "Ece's Saturday / A Busy Saturday", 2, (1, "Konuya uygun ama günü ya da kişiyi belirtmeyen tek sözcük (\"Day\") 1 puan alır.")),
  ("Write one sentence for each picture (I, II, III).", "She brushes her teeth in the morning. She rides her bike in the afternoon. She goes to bed in the evening.", 6, (4, "İki resim için doğru cümle 4, bir resim için doğru cümle 2 puan alır.")),
  ("Ece wants to draw one more picture between II and III. Write what she can do then.", "She has dinner with her family.", 2, (1, "Akşamüstüne uymayan bir rutini (\"She gets up\") doğru cümleyle yazan cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG1", parts=[
  ("Write how many students go to school by bus.", "Ten students.", 2, None),
  ("Write one sentence to compare 'by car' and 'by bike'.", "More students go to school by car than by bike.", 3, (1, "Sayıları (6 ve 4) doğru yazıp karşılaştırma cümlesi kurmayan cevap 1 puan alır.")),
  ("Most students in 5/A walk to school. Write one reason for this.", "Their homes are near the school. / Walking is good for you.", 3, (1, "Yalnız \"on foot\" yazıp neden belirtmeyen cevap 1 puan alır."))]),
}
