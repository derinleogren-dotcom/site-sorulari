# İngilizce 5 · Tema 3 · Yazma
KN = {"KG1": "Karşılaştırma", "KG2": "Değişen ve değişmeyen", "KG3": "Çıkarım", "KG4": "Hatayı bulma", "KG5": "Koşul değişince", "KG6": "Sonuçtan başa", "KG7": "Temsil değiştirme",
      "KG8": "Ölçütlere göre karar", "KG9": "Gerekli bilgi", "KG10": "Çürüten örnek", "KG13": "Sınır koşulu", "KG14": "Kuralı uygulama", "KG15": "İki kaynağı birleştirme", "KG17": "Neden-sonuç", "KG18": "Kanıt seçme"}
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, beceri=alan, tip=KN[kurgu], neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran, baglam=True, kok_tipi="olumlu",
             belge=None, tablo=None, secenek_sutun=None, uzun_sikli=max(len(x) for x in s["secenekler"]) > 60)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    d.update(k); return d
def onar(harf, a, b, c, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [4, 5, 7, 12, 19]
BO = [1]
T = {
1: yen("KG9", "kayıp ceket ilanı", "13 ile aynı kişi ve aynı betimleme; şıkların üçü başka kişilere aitti",
  "Elif can't find her jacket at school. She writes a notice and puts it on the board. A friend reads it and says, \"I've got your jacket! But I don't know what to do now.\"\n\n**What should Elif add to her notice?**",
  sec("C", "her class", [
    ("the colour of the jacket", "Ceketin rengi ilanda yazılıdır; satırı okumadan eksik sanır."),
    ("the size of the jacket", "Beden de ilanda vardır; 'small' sözcüğünü gözden kaçırır."),
    ("the number of the pockets", "İlandaki 'two pockets' bilgisini görmez, eksik sayar.")]),
  "Kayıp ilanında eşyanın özellikleri ve sahibine nasıl ulaşılacağı bulunur.", "İlanda renk, beden ve cep sayısı var; Elif'in sınıfı ya da numarası yok.", "Elif sınıfını eklemelidir.",
  lambda y: K8.sayfa(y, "LOST!", "I can't find my jacket. It's green, and it's small. It has got two pockets. Please help me! Elif", tur="not", boy=46), "belge", "İlanda nelerin yazıldığı yalnız görseldedir.", zorluk="orta"),
2: onar("A", "Saatleri görür, 'First, Then, After that' sözcüklerini fark etmez.", "Başlıktaki 'Morning' sözcüğünü hafta sonu sanır.", "Üçünü de doğru sayar; metin hafta sonunu değil sabahı anlatır."),
3: yen("KG17", "çantadaki şemsiye", "2, 4 ve 15 ile aynı saatli rutin şeridi",
  "It's raining this morning. Mert writes a note for his mum before he leaves home:\n\n<i>\"Dear Mum, my raincoat is dirty, ______ I'm taking your blue umbrella. See you at five! Mert\"</i>\n\n**Which word completes Mert's note?**",
  sec("B", "so", [
    ("because", "Neden ile sonucun yerini değiştirir; şemsiye almak sonuçtur."),
    ("but", "İki cümle arasında karşıtlık arar; ikincisi birincinin sonucudur."),
    ("or", "İki seçenek sunulduğunu sanır; Mert kararını vermiştir.")]),
  "'So' bir nedenin sonucunu, 'because' ise nedenini bağlar.", "Neden: yağmurluk kirli. Sonuç: şemsiyeyi alıyor.", "Boşluğa 'so' gelir.", zorluk="orta"),
6: yen("KG7", "basketbol kulübü formu", "1, 10, 12 ve 13 ile aynı 'fotoğrafı betimle' işi",
  "Nehir joins the school basketball club. She fills in a form with words. For the club page, she needs a full sentence.\n\n**Which sentence is correct for the club page?**",
  sec("D", "Nehir has got curly hair and brown eyes.", [
    ("Nehir is curly hair and brown eyes.", "Bilgiyi doğru alır ama 'has got' yerine 'is' yazar."),
    ("Nehir have got curly hair and brown eyes.", "Bilgiyi doğru alır ama tekil özneyle 'have' yazar."),
    ("Nehir has got brown hair and curly eyes.", "Cümleyi doğru kurar, saç ile gözün bilgilerini yer değiştirir.")]),
  "Formdaki sözcükler, bilgileri değiştirmeden 'has got' ile cümleye çevrilir.", "Form: Hair – curly; Eyes – brown. Özne tekil: Nehir has got …", "Bilgisi de dil bilgisi de doğru cümle D'dir.",
  lambda y: K8.tablo(y, "BASKETBALL CLUB · Form", ["", ""], [["Name", "Nehir Uslu"], ["Hair", "curly"], ["Eyes", "brown"], ["Training", "Tuesday, 5 p.m."]], ilk_gen=0.34, renk="turuncu", H=720), "form", "Nehir'in özellikleri yalnız formdadır."),
8: onar("A", "Kazak (%25) dilimini en büyük, ceket (%20) dilimini en küçük sanır.", "%15'lik elbise dilimini grafiğin yarısı sanır.", "Ceket (%20) ile tişört (%40) dilimlerini ters karşılaştırır."),
9: onar("D", "Saç ve giysi anlatan metni günlük rutin sanır.", "'I have got' yapısını hatalı sanır, Kerem'e katılır.", "Ali ve Can'ı doğru bulur ama 'I' ile 'has' kullanılacağını sanır."),
10: yen("KG4", "yazım ve noktalama denetimi", "1, 6 ve 13 ile aynı 'fotoğrafı betimle' işi",
  "Arda writes four sentences in his notebook. Then he checks the capital letters, the full stops and the spelling. Only one line has got no mistakes.\n\n**Which line is correct?**",
  sec("D", "Line 4", [
    ("Line 1", "Cümle başındaki küçük 'i' harfini fark etmez."),
    ("Line 2", "Cümlenin sonunda nokta olmadığını fark etmez."),
    ("Line 3", "Gün adının büyük harfle başladığını bilmez: Monday.")]),
  "Cümle büyük harfle başlar, 'I' ve gün adları büyük yazılır, sona nokta konur.", "1: 'i' küçük. 2: nokta yok. 3: 'monday' küçük. 4: hepsi doğru.", "Hatasız satır dördüncüdür.",
  lambda y: F.belge(y, "Arda's notebook", "1  i wear a uniform at school.\n2  My sister gets up at seven\n3  On monday I wear my trainers.\n4  We have lunch at twelve.", boy=46), "belge", "Yazım hataları yalnız defter sayfasındadır."),
11: yen("KG18", "destekleyici cümle", "dört giysiden kışlığı bulma; tek bakışta bulunuyordu",
  "Ali writes a paragraph. The first sentence is:\n\n<i>\"Winter mornings are difficult for me.\"</i>\n\nNow he needs a sentence which gives a reason for this.\n\n**Which sentence should Ali write next?**",
  sec("B", "It's dark and cold when I get up.", [
    ("I go to the mountains in winter.", "'Winter' sözcüğünü görür; tatil, sabahın zorluğunu açıklamaz."),
    ("I have breakfast every morning.", "'Morning' sözcüğünü görür; kahvaltı bir zorluk değildir."),
    ("My mum gets up before me.", "Kalkma işini görür; annesinin rutini Ali'nin zorluğunu anlatmaz.")]),
  "Paragrafın ikinci cümlesi ilk cümledeki düşüncenin nedenini vermelidir.", "'Difficult' olmasının nedeni: kalkınca karanlık ve soğuk olması.", "Uygun cümle 'It's dark and cold when I get up.'tır.", zorluk="orta"),
13: onar("A", "Günlük rutinini yazar; Tom onu istasyonda bununla tanıyamaz.", "Defne'nin saçını ve ceketini yazar; resimdeki Can'a uymaz.", "Ders ve arkadaş bilgisi verir; bunlar dışarıdan görülmez."),
14: onar("A", "Büyükannenin 'Pink!' tepkisiyle çelişen renkler yazar.", "Giysi sorusuna yatma saatiyle cevap verir.", "Giysi sorusuna saç biçimiyle cevap verir."),
15: onar("D", "Metinde hiçbir giysi anlatılmaz; futbol görünce forma düşünür.", "Metin Ali'yi anlatır, bir arkadaşından söz etmez.", "Metin pazarı değil pazartesiyi, dinlenmeyi değil yoğunluğu anlatır.",
  veri="Metin 'On Mondays' ile başlar, okul, futbol ve ödevi sıralar, 'I'm very busy!' ile biter."),
16: yen("KG13", "sekiz sözcüklük pano", "saçma şıktan (el yazısı) bulunuyordu",
  "Tomorrow is Friday, and 5/C has got PE. Defne writes a reminder on the electronic board. It must say the <b>day</b> and the <b>clothes</b>. The board takes <b>eight words or fewer</b>.\n\n**Which reminder is suitable for the board?**",
  sec("B", "PE on Friday! Wear your trainers and T-shirts.", [
    ("Please wear your trainers and T-shirts for PE on Friday.", "Gün ve giysi var ama on sözcük; sınırı aşar."),
    ("We have got PE on Friday. Don't forget!", "Sekiz sözcüktür ve günü söyler ama giysi yoktur."),
    ("Wear your trainers and T-shirts for PE!", "Kısadır ve giysiyi söyler ama günü yazmayı unutur.")]),
  "Hatırlatma üç koşulu birden sağlamalıdır: gün, giysi ve en çok sekiz sözcük.", "A 10 sözcük; B 8 sözcük, gün ve giysi var; C giysisiz; D günsüz.", "Panoya uygun yazı B'dir.", zorluk="zor"),
17: yen("KG2", "ilk taslak ve ikinci taslak", "tabloda işaret okuma; İngilizce gerektirmiyordu",
  "Kerem's teacher reads his first text and gives him some advice. Then Kerem writes his text again.\n\n**What is new in Kerem's second text?**",
  sec("A", "times and order words", [
    ("clothes and colour words", "'Text 2' uzadığı için betimleme eklendiğini sanır."),
    ("names of new activities", "Eklenen sözcükleri etkinlik sanır; üç etkinlik iki metinde de aynıdır."),
    ("names of family members", "Kerem'in ailesinden söz ettiğini varsayar; metinde kişi yoktur.")]),
  "İki metin satır satır karşılaştırılır; ortak olanlar ayrılınca eklenenler kalır.", "Aynı kalan: get up, have breakfast, go to school. Eklenen: at seven, at eight, first, then, after that.", "Kerem saat ve sıra sözcükleri eklemiştir.",
  lambda y: F.kartlar(y, [dict(ad="Text 1", satirlar=["I get up.", "I have breakfast.", "I go to school."]), dict(ad="Text 2", satirlar=["First, I get up at seven.", "Then, I have breakfast.", "After that, I go to school at eight."])], sutun=2, boy=38, ikon_boy=10), "belge", "İki metin yalnız görseldedir."),
18: onar("C", "Karttaki sırayı olduğu gibi okur; 'wearing I'm' yazar.", "'Wearing' sözcüğünü giysinin arkasına koyar.", "'Today' ile başlar ama 'wearing'i 'I'm'den önce yazar."),
20: yen("KG6", "okur yorumundan düzeltmeye", "şıkların üçü saçmaydı (çöpe at, kopyala)",
  "Ece writes about her morning. Her friend reads the text and leaves this comment:\n\n<i>\"I like your text, but I don't understand it well. Do you have breakfast before or after your shower?\"</i>\n\n**What should Ece do?**",
  sec("C", "Add 'first', 'then' and 'after that' to the text.", [
    ("Add the names of the food she eats at breakfast.", "'Breakfast' sözcüğüne takılır; okur yemeği sormuyor."),
    ("Add the colours of the clothes she wears.", "Metni uzatmayı yeterli sanır; okurun sorusu sırayla ilgilidir."),
    ("Add the names of the people in her family.", "Yeni bilgi eklemeyi düşünür; işlerin sırası yine belirsiz kalır.")]),
  "Düzeltme, okurun anlamadığı noktayı gidermelidir.", "Okur 'before or after' diye soruyor; metinde işlerin sırası belli değil.", "Ece sıra sözcükleri eklemelidir."),
}
O = {
2: dict(karar="onar", kurgu="KG7", parts=[
  ("Write a paragraph about Kerem's day. Use 'first', 'then', 'after that' and the times.", "First, Kerem gets up at seven. Then, he goes to school at eight. After that, he does his homework at four. He goes to bed at half past nine.", 8, (4, "Dört etkinlik yazılıp saatler ya da sıra sözcükleri hiç kullanılmamışsa 4; yalnız iki etkinlik doğru cümleyle yazılmışsa 3 puan.")),
  ("Kerem has got football practice at five. Write one sentence and put it in the correct place. Write the sentence before it too.", "He does his homework at four. Then, he plays football at five.", 2, (1, "Futbol cümlesini yazıp ödevden sonra geldiğini göstermeyen cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG14", parts=[
  ("Write two words that Elif uses to show order.", "first, then, after that (ikisi)", 2, (1, "Sıra sözcüklerinden yalnız birini yazan cevap 1 puan alır.")),
  ("Write about your evening like Elif. Write three sentences with order words.", "First, I have dinner. Then, I do my homework. After that, I go to bed at ten.", 6, (4, "İki doğru cümle 4, bir doğru cümle 2 puan; üç doğru cümlede sıra sözcüğü hiç yoksa 3 puan."))]),
4: dict(karar="onar", kurgu="KG15", parts=[
  ("Write a message to Tom. Answer his two questions about you. Write three sentences.", "Hi Tom! I'm tall, and I've got short black hair. I'm wearing a green jacket and jeans tomorrow.", 6, (3, "Tom'un iki sorusundan yalnız birini (görünüş ya da giysi) cevaplayan mesaj 3 puan alır.")),
  ("Tom also writes, \"I'm wearing a blue coat.\" There are many people at the station. Write one question to learn more about Tom.", "What colour is your hair? / Are you tall? / Have you got glasses?", 2, (1, "Tom'u tanımaya yarayan soruyu sorar ama yardımcı fiili atlarsa (\"You tall?\") 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG4", parts=[
  ("Find two mistakes and write the correct sentences.", "I am wearing a red jacket. I like my red trainers.", 6, (3, "'a red jacket' ya da büyük harfli 'I like' düzeltmelerinden yalnız biri doğruysa 3 puan.")),
  ("Defne wants to add her eyes to the text. Her eyes are green. Write the sentence.", "I have got green eyes. / My eyes are green.", 2, (1, "Yalnız \"green eyes\" yazıp cümle kurmayan cevap 1 puan alır."))]),
}
