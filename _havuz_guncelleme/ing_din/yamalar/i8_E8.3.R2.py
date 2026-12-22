# İngilizce 8 · E8.3.R2 · bilinmeyen sözcüğün anlamını metinden çıkarma
BT = []
BO = []
T = {
1: dict(karar="onar", celdiriciler={"A": "Mutfakta yapılan ilk işin pişirmek olduğunu varsayar.", "C": "Sonraki cümledeki 'slice' fiilinin anlamını 'peel' için kullanır.", "D": "Notun sonundaki yoğurda koyma adımıyla karıştırır."},
  ilke="Bilinmeyen fiilin anlamı, hemen ardından gelen işten çıkarılır.", veri="'Peel the banana and throw the skin in the bin' deniyor; kabuk ayrılıp atılıyor.", sonuc="'Peel' kabuğunu soymak demektir."),
3: dict(karar="onar", celdiriciler={"A": "Serpme anlamını bulur, tarçının tadıyla ilgili ipucunu kullanmaz.", "B": "Tarçınla ilgili cümleyi okur, sütlacın atılmayıp sunulduğunu fark etmez.", "D": "Üç tanımı da metne uygulamadan doğru sayar."},
  ilke="Her tanım, sözcüğün cümledeki yerine konarak denenir.", veri="'Just a little' az miktar serpmeyi, 'too much can make it bitter' istenmeyen tadı gösteriyor; 'serve' sofraya sunmaktır.", sonuc="I ve II doğru, III yanlıştır."),
4: dict(karar="onar", istem="Four equal separate cards in one row on a white background, one kitchen object on each. First card: a metal kettle with a small teapot on top of it, on a stove. Second card: a wooden spoon. Third card: a metal fork. Fourth card: a long wooden bread peel for a stone oven. No people. Leave an empty white strip under each card.",
  celdiriciler={"B": "Çay yapraklarını eklemek için kullanılan kaşığı seçer.", "C": "Sözcüğü bilmediği için herhangi bir mutfak aracını işaretler.", "D": "'Stove' sözcüğünü fırınla karıştırıp fırın küreğini seçer."},
  ilke="Nesnenin ne işe yaradığı, onun ne olduğunu gösterir.", veri="'Kettle' suyla dolduruluyor, ocağa konuyor, içinde su kaynıyor; üstünde demlik var.", sonuc="Bu nesne A resmindeki çaydanlıktır."),
6: dict(karar="onar", **sec("A", "cut it into very small pieces", [
    ("put it in the oven for a while", "Son adımdaki 'bake' fiilinin anlamını ilk adıma taşır."),
    ("keep it in a very cold place", "Peynirin buzdolabında saklandığını düşünüp anlamı buradan kurar."),
    ("wash it with some cold water", "Tariflerin yıkamayla başladığını varsayar.")]),
  ilke="Bir adımın anlamı, sonraki adımın mümkün olmasına bakılarak bulunur.", veri="Peynir 2. adımda hamurun üzerine yayılıyor; bunun için küçük parçalar hâlinde olmalı.", sonuc="'Grate' rendelemek demektir."),
7: dict(karar="onar", celdiriciler={"A": "Yeşil çileklerin küçük olduğunu düşünüp boyut anlamı çıkarır.", "B": "Satıcı konuştuğu için sözcüğü fiyatla ilişkilendirir.", "D": "'Unripe' sözcüğünün bozulmuş anlamına geldiğini sanır."},
  ilke="Zıt anlamlı sözcük, anlam için güçlü bir ipucudur.", veri="'Ripe and sweet' ile 'green ones are unripe, don't eat them yet' karşılaştırılıyor.", sonuc="'Ripe' olgun, yenmeye hazır demektir."),
8: dict(karar="onar", celdiriciler={"A": "Buzdolabı dışında saklanan yiyecekleri seçer.", "B": "Tavuğu doğru bulur, şekerin sütunundaki çarpıyı görmez.", "C": "Sütü doğru bulur, pirincin sütunundaki çarpıyı görmez."},
  ilke="Tanım metinden, örnekler tablodan alınır.", veri="'Perishable' çabuk bozulan demektir; tabloda süt ✓, tavuk ✓, pirinç ✗, şeker ✗.", sonuc="Çabuk bozulan ikili süt ve tavuktur."),
11: dict(karar="onar", **sec("C", "the last day you can use the milk", [
    ("the day the milk comes to the shop", "Tarihi ürünün markete geldiği gün sanır."),
    ("the first day you can drink the milk", "'After this date' ifadesini 'bu tarihten başlayarak' diye anlar."),
    ("the day you should buy more milk", "Tarihi alışveriş günüyle karıştırır.")]),
  ilke="Etiketteki uyarı, sözcüğün anlamını açıklar.", veri="'Expiry date: 20 March' altında 'Do not drink after this date!' yazıyor.", sonuc="'Expiry date' son kullanma tarihidir."),
12: dict(karar="onar", celdiriciler={"B": "Antrenmandan dönmesine bakar; 'I haven't eaten' ipucunu kullanmaz.", "C": "Kahvaltı sözcüğünden Ali'nin tok olduğunu çıkarır.", "D": "Ünlem işaretini sevinç belirtisi sanır."},
  ilke="Sözcüğün anlamı, ardından gelen cümleyle açıklanır.", veri="Ali kahvaltıdan beri bir şey yememiş; annesi yemeğin hazır olduğunu söylüyor.", sonuc="'Starving' çok aç demektir."),
14: dict(karar="onar", celdiriciler={"A": "En çok oy alan yemeği sorulan yemek sanır.", "B": "Oy sayısı ortada olan yemeği tatsız diye yorumlar.", "D": "Grafikte az oy alan ikinci yemekte durur; metin çorbayı söylüyor."},
  ilke="Metindeki tanım ile grafikteki veri birlikte okunur.", veri="'It had no taste at all' ıspanak çorbası için söyleniyor; çorba yalnız 2 oy almış.", sonuc="Tatsız bulunan yemek ıspanak çorbasıdır."),
15: dict(karar="onar", kok="A travel guide explains how baklava is made:\n\"Baklava is made with very thin layers of dough. Cooks brush each layer with melted butter, add crushed walnuts, and then pour sweet syrup over it after baking.\"\n\n**What do 'layers', 'crushed' and 'syrup' probably mean in this text?**",
  **sec("B", "flat sheets – broken into pieces – thick sweet liquid", [
    ("small balls – cooked in water – thick sweet liquid", "Son sözcüğü bulur; 'very thin' ve ceviz ipuçlarını kullanmaz."),
    ("flat sheets – washed in water – cold salty water", "İlk sözcüğü bulur, 'sweet' ipucuna rağmen tuzlu su der."),
    ("large plates – broken into pieces – melted butter", "İkinci sözcüğü bulur, şerbeti önceki cümledeki tereyağı sanır.")]),
  ilke="Her sözcüğün anlamı kendi cümlesindeki ipucuyla denenir.", veri="'Very thin … of dough' ince yaprak; cevizler parçalanmış; 'sweet' ve 'pour' tatlı sıvı.", sonuc="Üç anlamı da doğru veren seçenek B'dir."),
16: dict(karar="onar", istem="Two equal panels side by side with a thin border. Left panel: a golden fresh loaf of bread on a wooden board with a little steam. Right panel: the same loaf on the same board a week later, dull, dry and cracked, with hard crumbs around it. No mould, no people. Leave an empty white strip under each panel.",
  celdiriciler={"B": "Birinci resimdeki taze ekmeği anlatan anlamı seçer.", "C": "Bir hafta beklemeyi değerlenmek diye yorumlar.", "D": "Ekmeğin nerede yapıldığının anlatıldığını sanır."},
  ilke="Tire işaretinden sonra gelen açıklama, sözcüğü tanımlar.", veri="'It is hard and dry because it is a week old' deniyor; birinci resimde ekmek taze.", sonuc="'Stale' bayat demektir."),
18: dict(karar="onar", **sec("B", "vegetables in salty water and vinegar", [
    ("vegetables in hot oil and tomato sauce", "Sebzeleri doğru bulur, kavanoza konan sıvıyı karıştırır."),
    ("fruit in a jar with sugar and lemon", "Kavanoz sözcüğünden reçel anlamı çıkarır."),
    ("fresh salad with olive oil and salt", "Salatalık ve biberi görünce salata sanır; iki hafta beklendiğini atlar.")]),
  ilke="Bir yiyeceğin yapılışı, adının anlamını gösterir.", veri="Salatalık ve biber tuzlu su ve sirkeyle kavanoza konuyor, iki hafta bekletiliyor.", sonuc="'Pickles' turşu demektir."),
19: dict(karar="onar", **sec("D", "bring things together", [
    ("throw things away", "Tezgâhı boşaltmak gerektiğini düşünür, tersini anlar."),
    ("cook things quickly", "Tava sıcakken yapılacak işi 'gather' sanır."),
    ("buy things online", "Malzeme sözcüğünden alışveriş anlamı çıkarır.")]),
  ilke="Bir işin sonucu, o işi anlatan fiilin anlamını gösterir.", veri="Bütün malzemeler tezgâhta olunca pişirirken bir şey aramak gerekmiyor.", sonuc="'Gather' bir araya getirmek demektir."),
20: dict(karar="onar", **sec("A", "made it lighter with a liquid", [
    ("made it hotter on the cooker", "Çorba sözcüğünden ısıtma anlamı çıkarır."),
    ("made it saltier than before", "'Too salty' ifadesini yapılan işin sonucu sanır."),
    ("poured it away into the sink", "Su ve çorbayı görünce dökmek anlamını seçer.")]),
  ilke="Sorun ile çözüm arasındaki ilişki, fiilin anlamını verir.", veri="Çorba çok tuzlu; annesi içine su katıyor.", sonuc="'Diluted' su katıp hafifletti demektir."),
2: dict(karar="yenile", kurgu="KG8", baglam_alani="sözlük maddesi", neden="1 ile aynı mutfak notu ve aynı soru cümlesi", zorluk="orta", belge=None,
  kok="Can is reading a recipe: \"Season the chicken before you put it in the oven.\" He knows the word 'season', but he can't understand this sentence, so he opens a dictionary.\n\n**Which meaning of 'season' does Can need?**",
  **sec("D", "Meaning 4", [
    ("Meaning 1", "Sözcüğün bildiği anlamını (mevsim) tarife uygular."),
    ("Meaning 2", "Tarifteki sözcüğün eylem olduğunu fark etmez, isim anlamı seçer."),
    ("Meaning 3", "Eylem olduğunu bulur; bu anlam tavuk değil odun için kullanılıyor.")]),
  ilke="Çok anlamlı bir sözcüğün anlamı, cümledeki göreviyle ve yanındaki sözcükle seçilir.", veri="'Season the chicken' bir eylem; tavuk fırından önce tuz ve baharatla hazırlanır.", sonuc="Uygun anlam 4 numaradır.",
  uyaran="belge", gorsel_islev="Sözcüğün dört anlamı yalnız sözlüktedir.", g=lambda y: K8.tablo(y, "season", ["", "Meaning"], [["1 (noun)", "one of the four parts of the year"], ["2 (noun)", "the months when people play a sport"], ["3 (verb)", "to dry wood before you use it"], ["4 (verb)", "to add salt or spices to food"]], ilk_gen=0.25, renk="mavi", H=780)),
5: dict(karar="yenile", kurgu="KG18", baglam_alani="yoğurma ipucu", neden="kolay eş anlam sorusu; anlam değil ipucu soruluyor", zorluk="orta",
  kok="Eda doesn't know the word 'knead'. She reads this part of a recipe and tries to guess its meaning:\n\"Put the dough on a clean table. Knead it for ten minutes: push it with your hands, fold it and push it again. Then cover it and wait for an hour.\"\n\n**Which part of the text helps Eda most?**",
  **sec("B", "push it with your hands, fold it", [
    ("put the dough on a clean table", "İşin nerede yapıldığını söyleyen bölümü ipucu sanır."),
    ("cover it and wait for an hour", "'Knead' adımından sonra gelen işi onun açıklaması sanır."),
    ("it … for ten minutes", "Sürenin, işin nasıl yapıldığını anlatmadığını fark etmez.")]),
  ilke="En güçlü ipucu, işin nasıl yapıldığını anlatan bölümdür.", veri="İki noktadan sonra 'push it with your hands, fold it and push it again' geliyor.", sonuc="Yoğurmak fiilini bu bölüm açıklıyor."),
9: dict(karar="yenile", kurgu="KG15", baglam_alani="mutfak eşyası mağazası", neden="resimde görünen önlüğün tanımını bulmak; doğru şık öteki şıklardan çok uzundu", zorluk="orta",
  kok="Kemal is going to cook köfte outside for his family. He says, \"I need something to turn the hot köfte. I don't want to burn my fingers.\" He looks at the website of a kitchen shop, but he doesn't know the names of the tools.\n\n**Which tool should Kemal buy?**",
  **sec("D", "tongs", [
    ("whisk", "'Quickly' sözcüğüne bakar; bu araç karıştırmak içindir."),
    ("ladle", "Sıcak yemekle ilgili ilk aracı seçer; o çorba taşır."),
    ("sieve", "Suyu süzen aracı yiyecek tutan araç sanır.")]),
  ilke="Aracın adı bilinmese de açıklaması, ihtiyaca uyup uymadığını gösterir.", veri="Kemal sıcak köfteyi parmağını yakmadan çevirmek istiyor; 'holds hot food like two long fingers' bunu anlatıyor.", sonuc="İhtiyacı olan araç 'tongs'tur.",
  uyaran="tablo", gorsel_islev="Araçların ne işe yaradığı yalnız sitededir.", g=lambda y: K8.tablo(y, "Kitchen tools", ["Tool", "What does it do?"], [["whisk", "It mixes eggs and milk quickly."], ["ladle", "It carries soup from the pot to your bowl."], ["sieve", "The water goes through it, and the food stays."], ["tongs", "They hold hot food like two long fingers."]], ilk_gen=0.24, renk="turuncu", H=780)),
10: dict(karar="yenile", kurgu="KG14", baglam_alani="İngilizce köşesinde sözcük kuralı", neden="aynı 'X ne demek' sorusu", zorluk="zor",
  kok="There is a word rule on the wall of the English classroom:\noversleep = sleep too long\novereat = eat too much\noverpay = pay too much\nBurak reads the rule. Then his sister sends him a message: \"Sorry, I overcooked the pasta.\"\n\n**What happened to the pasta?**",
  **sec("B", "It stayed on the heat for too long.", [
    ("It didn't stay on the heat enough.", "Kuraldaki 'too long / too much' anlamını tersine çevirir."),
    ("It was enough for a lot of people.", "'Too much' ifadesini yemeğin miktarı için kullanır."),
    ("It was cooked again the next day.", "'Over' ekini 'yeniden' anlamına gelen bir ekle karıştırır.")]),
  ilke="Örneklerden çıkan kural yeni sözcüğe uygulanır.", veri="Üç örnekte de 'over-' eylemin gereğinden fazla yapıldığını bildiriyor.", sonuc="'Overcook' gereğinden uzun pişirmek demektir."),
13: dict(karar="yenile", kurgu="KG4", baglam_alani="sözcük tahmin defteri", neden="olumsuz kök; doğru şık metne açıkça tersti", zorluk="orta", uyaran="tablo", gorsel=None,
  kok="Eylül writes new words in her notebook. She reads a sentence, guesses the meaning and writes it next to the word. One of her guesses is wrong.\nchill – \"Chill the juice in the fridge.\" – make cold\nmash – \"Mash the potatoes with a fork until they are soft.\" – press\nspicy – \"The sauce is so spicy! I need some water.\" – hot in taste\nraw – \"Don't eat raw chicken. Cook it well first.\" – very old\n\n**Which guess should Eylül change?**",
  **sec("D", "the guess for 'raw'", [
    ("the guess for 'chill'", "'Fridge' ipucunun soğutmayı gösterdiğini fark etmez."),
    ("the guess for 'mash'", "Çatalla yumuşatmanın ezmek olduğunu göremez."),
    ("the guess for 'spicy'", "'Hot' sözcüğünü yalnız sıcaklık anlamında bilir.")]),
  ilke="Tahmin, sözcüğün yerine konup cümlenin anlamlı kalıp kalmadığına bakılır.", veri="'Cook it well first' tavuğun pişmemiş olduğunu gösteriyor; eski bir tavuk pişirilerek düzelmez.", sonuc="'Raw' için yazılan 'very old' yanlıştır; anlamı 'çiğ'dir."),
17: dict(karar="yenile", kurgu="KG3", baglam_alani="havuç cipsi yorumu", neden="1'deki 'slice' ile aynı sözcük, aynı soru cümlesi", zorluk="kolay",
  kok="Asya tried a new snack and wrote about it on a food page.\n\n**How does Asya describe the chips with the word 'crunchy'?**",
  **sec("C", "They are hard and noisy when you eat them.", [
    ("They are soft and quiet when you eat them.", "'Not soft like cooked carrots' sözünü tersine anlar."),
    ("They are sweet and cold when you eat them.", "Havucun tadını sözcüğün anlamı sanır."),
    ("They are oily and hot when you eat them.", "Cips sözcüğünden kızartma düşünür; fırında yapılmışlar.")]),
  ilke="Bir sıfatın anlamı, verilen örnek ve zıtlıktan çıkarılır.", veri="Kardeşi öteki odadan sesi duyuyor; cipsler pişmiş havuç gibi yumuşak değil.", sonuc="'Crunchy' çıtır çıtır, sert ve ses çıkaran demektir.",
  uyaran="belge", gorsel_islev="Asya'nın yorumu yalnız gönderidedir.", g=lambda y: K8.sosyal(y, "Asya", "elif", "I made carrot chips in the oven today. They are so crunchy! My brother heard me from the next room. They are not soft like cooked carrots at all.", begeni="18 likes", yorumlar=[("Bora", "Can I try some tomorrow?")], zaman="Food page · today")),
}
O = {
1: dict(karar="onar", kurgu="KG18", parts=[
  ("Guess the meaning of \"drain\". Write it in English and give ONE clue from the note.", "It means \"take the water out\". The clue is \"The water goes out\".", 3, (2, "Anlamı doğru yazıp ipucu göstermeyen cevap 2 puan; yalnız ipucunu yazan cevap 1 puan alır.")),
  ("Explain what a \"colander\" is to a friend. Don't use a Turkish word.", "It is a big bowl with small holes. The water goes through the holes, and the food stays.", 2, (1, "Yalnız \"a bowl\" yazıp delikleri söylemeyen cevap 1 puan alır.")),
  ("Write ONE more food that you can put in a colander and explain why.", "Salad, because I want to take the water out after I wash it.", 2, (1, "Yalnız yiyeceğin adını yazan cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the meanings of \"rolled out\", \"tiny\" and \"pinched\" in your own words.", "made flat and thin / very small / pressed together with fingers", 3, (1, "Bir sözcüğü doğru açıklayan cevap 1, iki sözcüğü doğru açıklayan cevap 2 puan alır.")),
  ("Explain how the text helped you guess \"tiny\".", "They put only a small amount of meat on each square, so the squares must be small.", 2, (1, "İpucu sözleri (\"small amount\") yazıp anlamla ilgisini kurmayan cevap 1 puan alır.")),
  ("Write your own sentence with \"tiny\". The reader must understand its meaning from your sentence.", "The kitten is so tiny that it can sleep in my hand.", 2, (1, "Doğru ama anlamı göstermeyen bir cümle (\"I have a tiny cat\") 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG18", parts=[
  ("Guess the meaning of \"scrumptious\" and write TWO clues from the chat.", "It means \"very delicious\". Zeynep ate three pieces, and she wants the recipe.", 3, (2, "Anlamı ve bir ipucunu yazan cevap 2, yalnız anlamı ya da yalnız ipuçlarını yazan cevap 1 puan alır.")),
  ("Zeynep's brother didn't like the cake. Write his message with a word that means the opposite.", "I think the cake was awful. I couldn't finish it.", 2, (1, "Yalnız zıt anlamlı sözcüğü yazan ya da \"not scrumptious\" kullanan cevap 1 puan alır."))]),
4: dict(karar="yenile", kurgu="KG14", baglam_alani="uydurma sözcük oyunu", neden="iki resimde sulu ve kuru yiyecek; sözcüklerin tanımı metinde hazır duruyordu",
  kok="The English club plays a game called \"Secret Word\". One student chooses a real verb and writes \"zorp\" in place of it. The others read the sentences and guess the verb. It is Tarık's turn.",
  parts=[
  ("Guess the meaning of \"zorp\" and write TWO clues from Tarık's sentences.", "It means \"cut\" or \"chop\". The clues are the knife and the small pieces.", 3, (2, "Anlamı ve bir ipucunu yazan cevap 2, yalnız anlamı yazan cevap 1 puan alır.")),
  ("Decide if this sentence is possible: \"I zorp the milk in a glass.\" Explain your decision.", "It isn't possible, because you can't cut milk with a knife.", 2, (1, "Yalnız \"It isn't possible\" yazan cevap 1 puan alır.")),
  ("It is your turn. Write TWO sentences with \"zorp\" for the verb \"boil\". Your friends must guess the verb.", "I zorp the water before I make tea. When the water zorps, you can see bubbles in it.", 3, (2, "İki cümle yazıp fiili yalnız birinde anlaşılır kılan cevap 2, tek uygun cümle yazan cevap 1 puan alır."))],
  uyaran="belge", gorsel_islev="Tarık'ın cümleleri yalnız oyun kartındadır.", g=lambda y: K8.sayfa(y, "SECRET WORD · Tarık's card", "1. I zorp the onions with a sharp knife.\n2. My eyes hurt when I zorp them.\n3. After I zorp them, I put the small pieces in the pan.", tur="not")),
5: dict(karar="onar", kurgu="KG18", parts=[
  ("Write the meanings of \"store\", \"waste\" and \"thrifty\" in your own words.", "keep / use badly and throw away / careful, using everything", 3, (1, "Bir sözcüğü doğru açıklayan cevap 1, iki sözcüğü doğru açıklayan cevap 2 puan alır.")),
  ("Your friend says, \"'Store' means 'shop' here.\" Explain why this is wrong in this text.", "It is a verb here. We can't \"shop\" bread in a cloth bag; we keep it there.", 2, (1, "Yalnız doğru anlamı (\"keep\") yazıp metinle ilgisini kurmayan cevap 1 puan alır.")),
  ("Suggest ONE more tip for a thrifty cook and give a reason.", "Make soup from old vegetables, because they are still good to eat.", 2, (1, "Neden göstermeden bir öneri yazan cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
import kart8 as _k8
def _portre(ad, cx, cy, d, zemin=None):   # kart8.avatar çocukların başını gözden kesiyordu
    if ad is None or ad.startswith("ikon:"): return _eski(ad, cx, cy, d, zemin)
    F_ = F; c = f"por_{ad}_{int(cx)}_{int(cy)}"
    return (F_.circle(cx, cy, d / 2, zemin or F_.P["acik_sari"], sw=2.5) + f'<clipPath id="{c}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{d / 2 - 2:.1f}"/></clipPath><g clip-path="url(#{c})">'
            + F_.K.kisi(ad, "on_duz", cx, cy + d * 1.62, d * 2.02) + "</g>" + F_.circle(cx, cy, d / 2, "none", sw=2.5))
_eski = getattr(_k8.avatar, "asil", _k8.avatar); _portre.asil = _eski; _k8.avatar = _portre
T[18].update(gorsel_islev="Turşunun yapılışı yalnız blog yazısındadır.", uyaran="belge",
  g=lambda y: K8.sayfa(y, "Pickle time again!", "Every autumn, my family makes pickles. We put cucumbers and peppers in jars with salty water and vinegar, then wait for two weeks. In winter, we eat them with our meals.", tarih="October", tur="blog"))
