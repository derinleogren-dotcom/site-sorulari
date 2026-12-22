# İngilizce 5 · Tema 3 · Konuşma
KN = {"KG1": "Karşılaştırma", "KG2": "Değişen ve değişmeyen", "KG3": "Çıkarım", "KG4": "Hatayı bulma", "KG5": "Koşul değişince", "KG6": "Sonuçtan başa", "KG7": "Temsil değiştirme",
      "KG8": "Ölçütlere göre karar", "KG9": "Gerekli bilgi", "KG10": "Çürüten örnek", "KG13": "Sınır koşulu", "KG14": "Kuralı uygulama", "KG15": "İki kaynağı birleştirme", "KG17": "Neden-sonuç", "KG18": "Kanıt seçme"}
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, beceri=alan, tip=KN[kurgu], neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran, baglam=True, kok_tipi="olumlu",
             belge=None, tablo=None, secenek_sutun=None, uzun_sikli=max(len(x) for x in s["secenekler"]) > 60)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    d.update(k); return d
def onar(harf, a, b, c, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [3, 5, 8, 9, 14, 15, 18]
BO = [1, 4]
T = {
1: onar("A", "Notlarda giysi resmi yok; yalnız saatler ve günlük işler var.", "Notlarda bir kişi betimlenmiyor; bütün resimler Ali'nin işleridir.", "Yalnız sandviç resmine bakar, öteki üç notu hesaba katmaz.",
  veri="Saatler; diş fırçası, okul servisi, sandviç ve yatak resimleri bir günün işlerini sırayla gösterir.", sonuc="Ali günlük rutinini anlatacak."),
2: yen("KG6", "büyükanneyle telefon", "doğru şık öteki şıklardan çok uzundu; süs arka plan",
  "Ece has got a new English teacher. Grandma wants to know about her and calls Ece. One of Grandma's questions is missing.\n\n<i>Ece: \"We've got a new teacher, Grandma!\"\nGrandma: \"Really? ______\"\nEce: \"She's tall, and she's got curly hair and glasses.\"</i>\n\n**What does Grandma ask?**",
  sec("C", "What does she look like?", [
    ("What does she wear at school?", "'Glasses' sözcüğünü giysi sanır; cevap boy ve saçı anlatır."),
    ("What does she do at school?", "'Teacher' sözcüğüne bakıp işini sorar; cevap iş bildirmez."),
    ("What does she like at school?", "'Look like' ile 'like' yapılarını karıştırır.")]),
  "Eksik soru, verilen cevabın türünden bulunur; dış görünüş 'What does … look like?' ile sorulur.", "Cevap: uzun boylu, kıvırcık saçlı, gözlüklü.", "Büyükanne 'What does she look like?' diye sorar."),
4: yen("KG8", "konuşma görevi afişi", "6, 7 ve 11 ile aynı 'fotoğrafı betimle' işi",
  "The students in 5/A prepare a short talk. The rules are on the poster. Four students write their talks.\n\n**Whose talk follows all the rules?**",
  sec("B", "Emre: \"I get up at seven. I wash my face. I wear a blue jumper.\"", [
    ("Ada: \"I get up at seven. I wear a white shirt and black shoes.\"", "Saat ve giysi var ama cümle sayısı üç değil, ikidir."),
    ("Can: \"I get up early. I wash my face. I wear my black trousers.\"", "'Early' sözcüğünü saat sayar; saat söylenmemiştir."),
    ("Nil: \"I get up at eight. I wash my face. I have some breakfast.\"", "Üç cümle ve saat var ama giysi sözcüğü yoktur.")]),
  "Konuşma üç koşula birden uymalıdır; her koşul ayrı ayrı denetlenir.", "Kurallar: üç cümle, bir saat, bir giysi. Emre: üç cümle, 'at seven', 'jumper'.", "Bütün kurallara uyan konuşma Emre'nindir.",
  lambda y: K8.afis(y, "MY MORNING · 30-second talk", [(None, "Say three sentences."), (None, "Say one time (for example: at six)."), (None, "Say one clothes word.")], H=760), "afiş", "Konuşmanın kuralları yalnız afiştedir.", zorluk="zor"),
6: yen("KG2", "yeni botlar", "4, 7 ve 11 ile aynı 'fotoğrafı betimle' işi",
  "It's a snowy day. Mina meets Defne at the school door and says, \"Your new boots are great!\"\n\n**What is the best answer?**",
  sec("B", "Thank you! They're very warm.", [
    ("Thank you! It's very warm.", "'Boots' çoğul olduğu hâlde 'it' kullanır."),
    ("You're welcome! They're new.", "'You're welcome' teşekküre verilen yanıttır; övgüye uymaz."),
    ("Yes, I do. They're my boots.", "Övgü cümlesini 'Do you …?' sorusu sanır.")]),
  "Övgüye 'Thank you' ile cevap verilir; çoğul adın yerini 'they' tutar.", "Your new boots are great! → övgü; boots → they.", "Uygun cevap 'Thank you! They're very warm.' cevabıdır.", zorluk="orta"),
7: onar("A", "Defne ile Emre'nin cümlelerini birbirinin yerine yazar.", "Defne'nin uzun kızıl saçını kısa siyah saç sanır.", "Emre'ye Defne'nin kırmızı ceketini giydirir."),
10: onar("D", "Emre'nin notlarında giysi yok; Ece'nin yorumunu doğru sayar.", "Can'ı doğru bulur ama kıyafetten söz edildiğini sanır.", "Emre'nin yatma saatini söylemediğini, yani Defne'nin yorumunu atlar."),
11: yen("KG4", "canavar tanıtımı", "4, 6 ve 7 ile aynı 'fotoğrafı betimle' işi",
  "Ece draws a monster and writes a card about it. Then she practises her talk:\n\n(1) My monster has got one big eye.\n(2) It has got three arms.\n(3) It has got short green hair.\n(4) It is wearing yellow boots.\n\nHer brother listens and looks at the card.\n\n**Which sentence should Ece correct?**",
  sec("C", "Sentence 3", [
    ("Sentence 1", "Kartta 'eyes: one, big' yazar; cümle doğrudur."),
    ("Sentence 2", "Üç kollu canavarı yanlış sanır; kartta kol sayısı üçtür."),
    ("Sentence 4", "Kartta ayakkabı için 'yellow boots' yazar; cümle doğrudur.")]),
  "Konuşmadaki her cümle karttaki ilgili satırla karşılaştırılır.", "Kartta saç 'long, green'; konuşmada 'short green hair'.", "Düzeltilecek cümle üçüncüdür.",
  lambda y: K8.tablo(y, "MY MONSTER", ["", ""], [["Eyes", "one, big"], ["Arms", "three"], ["Hair", "long, green"], ["Shoes", "yellow boots"]], ilk_gen=0.3, renk="yesil", H=760), "tablo", "Canavarın özellikleri yalnız karttadır.",
  istem="A friendly funny cartoon monster standing on plain white background, full body, front view. It has exactly one big eye in the middle of its face, exactly three arms (two on its right side, one on its left side), long green hair down to its waist, and yellow boots on its two feet. Purple body. No writing, no other characters, no background objects."),
12: yen("KG15", "giysi mağazasında alışveriş", "Dinleme T12 ile aynı 'I get up at seven' uymayan satır sorusu",
  "Emre is in a clothes shop. His mum's note says:\n\n<i>\"Please buy a jumper for your sister. Size: small. She doesn't like black.\"</i>\n\nEmre reads the list on the wall and speaks to the shop assistant.\n\n**What should Emre say?**",
  sec("C", "Can I have a small blue jumper, please?", [
    ("Can I have a small black jumper, please?", "Beden doğru ama kardeşinin siyahı sevmediğini atlar."),
    ("Can I have a large green jumper, please?", "Rengi uygun bulur, notta istenen bedene bakmaz."),
    ("Can I have a small green jumper, please?", "Notla uyumlu ama mağazada yeşil kazağın küçük bedeni yoktur.")]),
  "İstek hem nottaki koşullara hem mağazadaki bedenlere uymalıdır.", "Not: small, siyah değil. Liste: mavi S ve M, siyah S ve L, yeşil M ve L.", "Uygun kazak küçük beden mavi kazaktır.",
  lambda y: K8.tablo(y, "JUMPERS", ["Colour", "Small", "Medium", "Large"], [["black", "yes", "no", "yes"], ["blue", "yes", "yes", "no"], ["green", "no", "yes", "yes"]], ilk_gen=0.22, renk="mor", H=680), "tablo", "Hangi rengin hangi bedende olduğu yalnız listededir."),
13: yen("KG1", "iki konuşma denemesi", "şıkların üçü tek bakışta eleniyordu; doğru şık en uzundu",
  "Selin gives the same talk on Monday and on Friday. Her friends give her points from 1 to 5. Selin wants to work on the skill with <b>lower</b> points on Friday.\n\n**What should Selin practise?**",
  sec("D", "speaking slowly", [
    ("speaking loudly", "Bu becerinin puanı cuma günü 2'den 4'e çıkmıştır."),
    ("looking at her friends", "Pazartesi en düşük puana bakar; cuma günü puan yükselmiştir."),
    ("using time words", "İki günde de 3 olan puanı düşmüş sayar.")]),
  "Her beceri için iki günün puanı karşılaştırılır ve düşen puan bulunur.", "Loudly 2→4, slowly 4→2, looking 1→3, time words 3→3.", "Puanı düşen tek beceri yavaş konuşmadır.",
  lambda y: K8.cift_cubuk(y, "Selin's talk", ["speaking loudly", "speaking slowly", "looking at friends", "using time words"], ["Monday", "Friday"], [[2, 4, 1, 3], [4, 2, 3, 3]], 5, 1, y_adi="Points"), "grafik", "İki günün puanları yalnız grafiktedir."),
16: onar("C", "En iyi arkadaşın boyunu anlatırken 'tall' sözcüğü gerekir.", "En iyi arkadaşın saçını anlatırken 'curly' sözcüğü gerekir.", "Arkadaşın gözlük takıyorsa betimlemede 'glasses' sözcüğü gerekir.",
  ilke="Bir kişiyi betimlerken boy, saç ve gözlük gibi görünüş sözcükleri kullanılır.", veri="tall boyu, curly saçı, glasses gözlüğü anlatır; kitchen ise evdeki bir odadır.", sonuc="Betimlemede gerekmeyen sözcük 'kitchen'dır."),
17: yen("KG9", "eşinle röportaj formu", "tabloda işaret okuma; İngilizce gerektirmiyordu",
  "Zeynep interviews her partner, Duru, about her day. She writes the answers on a form, but one line is still empty.\n\n**Which question should Zeynep ask now?**",
  sec("A", "What time do you have lunch?", [
    ("What do you have for lunch?", "Satırı doğru bulur ama saati değil, yemeği sorar."),
    ("Where do you have lunch?", "Satırı doğru bulur ama saati değil, yeri sorar."),
    ("What time do you go to bed?", "Doğru soru kalıbıdır ama yatma saati formda yazılıdır.")]),
  "Soru, formdaki boş satırı ve o satıra yazılacak bilgi türünü (saat) istemelidir.", "Dolu satırların hepsinde saat var; boş satır 'Lunch'.", "Sorulması gereken soru öğle yemeğinin saatidir.",
  lambda y: K8.tablo(y, "DURU'S DAY", ["", ""], [["Gets up", "at 7.00"], ["Goes to school", "at 8.15"], ["Lunch", "________"], ["Goes to bed", "at 9.30"]], ilk_gen=0.4, renk="turuncu", H=760), "form", "Hangi satırın boş olduğu yalnız formda görülür."),
19: yen("KG3", "eşya kartlarından konu", "1 ile aynı 'resimden konuyu bul' işi; şıklar konu dışı",
  "Before a talk, each student gets a box with three things in it. The things give a clue about the topic. This is Pelin's box.\n\n**What is Pelin going to talk about?**",
  sec("D", "how she washes in the morning", [
    ("what she wears in the morning", "Havluyu giysi sanır; kutuda giysi yoktur."),
    ("what she eats in the morning", "Diş fırçasını kahvaltıyla ilişkilendirir; kutuda yiyecek yoktur."),
    ("how she goes to school in the morning", "'Morning' sözcüğüne bakar; kutuda ulaşım eşyası yoktur.")]),
  "Üç eşyanın ortak kullanım alanı konuyu verir.", "Sabun, havlu ve diş fırçası sabah temizliğinde kullanılır.", "Pelin sabah nasıl yıkandığını anlatacak.",
  lambda y: F.izgara(y, ["sabun", "havlu", "dis_fircasi"], None, sutun=3), "resim", "Kutudaki eşyalar yalnız görseldedir."),
20: onar("B", "Atkı ile montu görür, eldiven resmini gözden kaçırır.", "Bot resmini sandalet sanır ve II. cümleyi doğru sayar.", "Üç cümleyi de doğru sayar; notlarda sandalet resmi yoktur.",
  veri="Notlarda mont, atkı, eldiven ve bot var; sandalet yok.", sonuc="Ece I ve III. cümleleri söyleyebilir."),
}
O = {
2: dict(karar="onar", kurgu="KG9", parts=[
  ("Choose one person. Write three yes/no questions to find him.", "Is he wearing a T-shirt? Is it blue? Has he got short hair?", 6, (4, "Üç sorudan ikisi doğruysa 4, yalnız biri doğruysa 2 puan.")),
  ("Your friend asks, \"Is he a boy?\" Explain why this question doesn't help in this game.", "Because all the people on the cards are boys.", 4, (1, "\"It is a bad question\" yazıp dört kişinin de erkek olduğunu belirtmeyen cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG17", parts=[
  ("Write three sentences for Ece's talk 'My Winter Clothes'. Use her notes.", "In winter I wear a coat. I wear a scarf and gloves. I wear boots.", 6, (4, "Notlardaki giysilerle kurulmuş iki doğru cümle 4, bir doğru cümle 2 puan alır.")),
  ("Ece's friend says, \"I wear sandals in the snow.\" Write what Ece says. Give a reason.", "Don't wear sandals in the snow. Your feet get cold.", 4, (2, "Uyarıyı yazıp nedenini (soğuk, kar) yazmayan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG8", parts=[
  ("Write one good thing about Emre's talk.", "He used times. / He talked about his day in order.", 3, (1, "Yalnız \"It is good\" yazan, konuşmadan örnek vermeyen cevap 1 puan alır.")),
  ("Emre doesn't talk about his evening. Write two sentences that he can add.", "I have dinner at seven. I go to bed at half past nine.", 4, (2, "Akşamla ilgili yalnız bir doğru cümle varsa 2 puan."))]),
}
