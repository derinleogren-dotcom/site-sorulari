# İngilizce 8 · E8.3.L1 · süreç anlatımının ana fikri (dinleme dökümleri)
BT = []
BO = []
T = {
2: dict(karar="onar", istem="Four equal panels in a 2 by 2 grid with thin borders, one item on a wooden table in each. Top left: a tall glass of orange juice with ice cubes, a straw and an orange slice. Top right: a bowl of thick yellow soup with steam and a spoon. Bottom left: a double teapot and two small tulip-shaped glasses of dark tea. Bottom right: a glass bowl of green salad with tomato and cucumber. No people. Leave an empty white strip under each panel.",
  celdiriciler={"B": "'Spoon' sözcüğüne takılıp kaşıkla içilen çorbayı seçer.", "C": "Bardakta sunulan sıcak içeceği düşünür; Emre soğuk su ve buz kullanıyor.", "D": "'Mix' fiilini salata karıştırmak diye anlar."},
  ilke="Sürecin sonunda ortaya çıkan ürün, malzeme ve sunuş ayrıntılarından bulunur.", veri="Portakal suyu, bal, soğuk su, buz, bardak ve pipet geçiyor.", sonuc="Soğuk portakallı içecek A resmindedir."),
3: dict(karar="onar", istem="Four equal separate cards in one row on a white background, one item on each. First card: a slice of white cheese. Second card: two slices of plain bread. Third card: a finished closed sandwich with cheese and tomato. Fourth card: a block of butter with a butter knife. No people, no hands. Leave an empty white strip under each card.",
  celdiriciler={"A": "Resimleri verildikleri sırayla kabul eder.", "B": "Tereyağından önce peynir konduğunu sanır; 'Next' sözünü atlar.", "C": "Tereyağını ilk adım sanır; önce ekmek alınıyor."},
  ilke="'First, Next, After that, Finally' sözcükleri adımların sırasını verir.", veri="Ekmek II, tereyağı IV, peynir I, kapalı sandviç III.", sonuc="Sıra II – IV – I – III olur."),
4: dict(karar="onar", celdiriciler={"A": "Programı çay alışverişiyle ilgili sanır; satın alma anlatılmıyor.", "C": "Çayla ilgili bildiği başka bir konuyu konuşmaya ekler.", "D": "'Turkish' sözcüğünden tarih anlatıldığını çıkarır."},
  ilke="Ana fikir, adımların hepsini kapsayan cümledir.", veri="Su kaynatma, çay yapraklarını koyma, su dökme, on beş dakika bekleme ve sunma anlatılıyor.", sonuc="Konu, Türk çayının nasıl hazırlandığıdır."),
6: dict(karar="onar", celdiriciler={"A": "'Cold water' sözünü sıcak su diye anlar, öteki öncüllere bakmaz.", "B": "Yoğurt ve tuzu doğru bulur, suyun sıcaklığını kaçırır.", "D": "Üç cümlede de geçen sözcükleri görünce hepsini doğru sayar."},
  ilke="Her öncül konuşmayla tek tek karşılaştırılır.", veri="Soğuk su ekleniyor (I yanlış); yoğurt ve tuz var (II); 'Serve it cold' deniyor (III).", sonuc="II ve III doğrudur."),
7: dict(karar="onar", celdiriciler={"A": "Panodaki birinci adımı eksik sanır.", "B": "Makarnayı ekleme adımının ikinci kutuda olduğunu görmez.", "C": "Üçüncü kutuya son adımı yazar; o adım dördüncü kutudadır."},
  ilke="Boş kutu, konuşmada olup panoda olmayan adımdır.", veri="Panoda su kaynatma, makarna ekleme, sos ve peynir var; 'drain the water' yok.", sonuc="Eksik adım suyun süzülmesidir."),
8: dict(karar="onar", **sec("B", "It is important to read a recipe carefully.", [
    ("It is a good idea to put salt in cookies.", "Hata olarak anlatılan ayrıntıyı öneri sanır."),
    ("It is easier to buy cookies than to bake them.", "Zeynep'in başarısız olmasından vazgeçtiği sonucunu çıkarır."),
    ("It is quicker to cook without a recipe.", "Tarife dikkat etmemesini bilinçli bir yöntem sanır.")]),
  ilke="Ana mesaj, konuşmacının yaşadığı olaydan çıkardığı derstir.", veri="Tarifi dikkatli okumadığı için şeker yerine tuz koymuş; bir dahaki sefere adımları izleyecek.", sonuc="Mesaj, tarifi dikkatle okumanın önemidir."),
9: dict(karar="onar", celdiriciler={"A": "'Bananas' sözcüğünün soyma adımında geçtiğini kaçırır.", "B": "'Oranges' sözcüğünün soyma adımında geçtiğini kaçırır.", "C": "Bal meyve olmadığı için kullanılmadığını düşünür."},
  ilke="Raftaki her malzeme, yönergede geçiyor mu diye denetlenir.", veri="Yönergede muz, portakal ve bal var; havuçtan söz edilmiyor.", sonuc="Kullanılmayan malzeme havuçtur."),
11: dict(karar="onar", celdiriciler={"A": "En uzun çubuğun yanlış olduğunu varsayar; un 300 gramdır.", "B": "Sos miktarını peynirinkiyle karıştırır; sos 150 gramdır.", "D": "En kısa çubuğu eksik çizilmiş sanır; zeytin 50 gramdır."},
  ilke="Her çubuk, öğretmenin söylediği miktarla karşılaştırılır.", veri="Konuşmada peynir 200 gram, grafikte 100 gram; ötekiler aynı.", sonuc="Yanlış çizilen çubuk peynirdir."),
12: dict(karar="onar", istem="A bright family kitchen on a Sunday morning. A 13-year-old boy with short curly black hair and glasses stands at the cooker with a small pot of water, holding an egg. His mother with dark hair in an orange jumper sets the table in the background. Two eggs and a loaf of bread on the counter. No cake, no potatoes, no shopping bags. Leave the upper third of the picture empty for speech bubbles.",
  celdiriciler={"A": "Yumurtayı görünce kek yapılacağını varsayar.", "C": "'Boil' ile 'fry' fiillerini karıştırır; patates de geçmiyor.", "D": "Yumurta sözcüğünden alışveriş yapılacağını düşünür."},
  ilke="Konuşmacının amacı, sorduğu sorudan çıkarılır.", veri="Can yumurtaların ne kadar haşlanacağını soruyor, annesi süreyi söylüyor.", sonuc="Can kahvaltı için yumurta haşlayacak."),
14: dict(karar="onar", **sec("A", "To ask students to bring some ingredients", [
    ("To teach students the recipe for aşure", "'Aşure' sözcüğünden tarif verildiğini çıkarır; adım anlatılmıyor."),
    ("To sell some aşure to the neighbours", "'Share' sözcüğünü satmak diye anlar."),
    ("To find new members for the cooking club", "Kulübün adını duyunca üye arandığını sanır.")]),
  ilke="Duyurunun amacı, dinleyenlerden istenen şeyde görülür.", veri="'Bring some dried beans, wheat or dried fruit on Friday' deniyor.", sonuc="Amaç, öğrencilerden malzeme istemektir."),
15: dict(karar="onar", **sec("D", "You fill the peppers with rice and cook them in a pot.", [
    ("You cut the peppers into pieces and fry them in oil.", "Zeytinyağını duyunca biberlerin kızartıldığını sanır."),
    ("You boil the rice and serve it with raw peppers.", "Pirinç ile biberin ayrı hazırlandığını düşünür."),
    ("You put the peppers and rice in the oven for an hour.", "Pişirme yerini ve süresini karıştırır; tencerede kırk dakika deniyor.")]),
  ilke="İyi bir özet, sürecin ana adımlarını doğru sırayla verir.", veri="İç hazırlanıyor, biberler dolduruluyor, tencerede yavaşça pişiriliyor.", sonuc="Ana adımları veren cümle D'dir."),
17: dict(karar="onar", celdiriciler={"B": "İlk boşluğa bakar; ikinci boşlukta yeni bir adım gerektiğini görmez.", "C": "Son adımı doğru bulur, Sara'nın önce yardımı reddettiğini atlar.", "D": "Patlamış mısırla ilgili her cümlenin uyduğunu sanır."},
  ilke="'And then?' sorusu, anlatılan sürecin bir sonraki adımını ister.", veri="İlk adım yağı ısıtıp mısırı eklemek; ardından kapağı kapatıp beklemek gelir.", sonuc="İki adımı sırayla veren seçenek A'dır."),
18: dict(karar="onar", celdiriciler={"A": "'Before you start cooking' ile başlayan ilk öneriyi atlar.", "B": "'Read the whole recipe' cümlesini başka sözcüklerle görünce tanımaz.", "C": "'Never leave' ile 'Don't leave' ifadelerinin aynı uyarı olduğunu fark etmez."},
  ilke="Her şık, posterdeki önerilerle anlamca eşlenir.", veri="Posterde el yıkama, tarifi okuma, malzemeleri hazırlama ve fırını bırakmama var.", sonuc="Bıçakla ilgili öneri posterde yoktur."),
19: dict(karar="onar", istem="A cosy kitchen in the afternoon. A mother with dark hair in an orange jumper points at a sink full of used bowls and wooden spoons; a 13-year-old girl with a dark ponytail and a blue jumper stands next to her. A cake tin is inside the closed oven with its light on. A round wall clock without numerals. No finished cake on the table. Leave the upper left quarter empty for a speech bubble.",
  celdiriciler={"A": "Fırın sözcüğünü duyar, kırk dakika bekleneceğini hesaba katmaz.", "B": "Kek yapımıyla ilgili bir iş seçer; un almaktan söz edilmiyor.", "D": "Son adımı hemen yapılacak iş sanır; kek daha pişmedi."},
  ilke="Bir sonraki iş, 'while we wait' sözünden sonra söylenen iştir.", veri="Kek kırk dakika pişecek; annesi beklerken kâse ve kaşıkları yıkamayı öneriyor.", sonuc="Kullandıkları eşyaları temizleyecekler."),
1: dict(karar="yenile", kurgu="KG15", baglam_alani="kamp mutfağı görevleri", neden="tarif şeridinden yemek adı bulma; 5 ve 20 ile aynı iş", zorluk="kolay",
  kok="At a summer camp, each team cooks a different dish. The camp leader is talking to one of the teams:\n\"First, wash the potatoes, but don't peel them. Then put them in the oven and wait for an hour. Finally, cut them open and add some butter.\"\n\n**Which team is the camp leader talking to?**",
  **sec("C", "The Green team", [
    ("The Red team", "Potatoes sözcüğünü çorba malzemesi sanır; su ve tencere geçmiyor."),
    ("The Blue team", "Yalnız 'cut' fiiline bakar; meyveden söz edilmiyor."),
    ("The Yellow team", "Patatesi doğru yakalar, fırın ve tereyağı ayrıntısını atlar.")]),
  ilke="Konuşmadaki malzeme ve pişirme yolu, panodaki yemeklerle eşlenir.", veri="Patates, fırında bir saat, tereyağı: fırında patates.", sonuc="Bu yemeği Yeşil takım yapıyor.",
  uyaran="tablo", gorsel_islev="Takımların yemekleri yalnız panodadır.", g=lambda y: K8.tablo(y, "Camp kitchen: today's dishes", ["Team", "Dish"], [["Red", "vegetable soup"], ["Blue", "fruit salad"], ["Green", "baked potatoes"], ["Yellow", "cold potato salad"]], ilk_gen=0.3, renk="yesil", H=760)),
5: dict(karar="yenile", kurgu="KG8", baglam_alani="yurt mutfağı kuralı", neden="malzemeden yemek adı bulma; 1 ve 20 ile aynı iş", zorluk="orta", belge=None,
  kok="Nil is staying in a school dormitory this weekend. She listens to four short recipes on a food channel, but first she has to check the notice in the kitchen.\n\n**Which recipe can Nil make this weekend?**",
  **sec("A", "\"Pour hot water on the oats, wait for five minutes and add honey.\"", [
    ("\"Fry the mushrooms in butter and put them on some toasted bread.\"", "Tost makinesinin açık olduğunu görür, kızartma için ocak gerektiğini atlar."),
    ("\"Mix the yoghurt with cocoa and bake it for twenty minutes.\"", "Yoğurdu buzdolabıyla eşler, 'bake' fiilinin fırın istediğini unutur."),
    ("\"Cook the rice on low heat and keep it in the fridge.\"", "Buzdolabına bakar; pirincin önce ocakta pişmesi gerekir.")]),
  ilke="Her tarifin gerektirdiği araç, kullanılabilen araçlarla karşılaştırılır.", veri="Açık olanlar su ısıtıcısı, tost makinesi ve buzdolabı; fırın ve ocak kapalı.", sonuc="Yalnız sıcak su isteyen yulaf tarifi yapılabilir.",
  uyaran="belge", gorsel_islev="Hangi araçların kullanılabildiği yalnız duyurudadır.", g=lambda y: K8.afis(y, "DORMITORY KITCHEN", [(None, "You can use the kettle, the toaster and the fridge."), (None, "The oven and the cooker are closed until Monday.")], alt="Please leave the kitchen clean.", renk="mavi", H=620)),
10: dict(karar="yenile", kurgu="KG17", baglam_alani="nane kurutma sesli mesajı", neden="ilk adımı söylemek tek adımdı, çeldiriciler konu dışıydı", zorluk="orta",
  kok="Grandpa sends Mina a voice message about something he does in his garden every June. Mina's phone turns the message into a text, but it can't write one part because of the noise.\n\n**What did Grandpa probably say in the missing part?**",
  **sec("A", "we leave them in the sun for a few days", [
    ("we boil them in a big pot with some sugar", "Reçel yapımıyla karıştırır; kuru yaprak kaynatmayla elde edilmez."),
    ("we put them in cold water for a few days", "Yıkama adımını sürdürür; yapraklar suda kurumaz."),
    ("we cut them and mix them with some salad", "Naneyi hemen yenecek bir yiyecek sanır, sonraki adımları okumaz.")]),
  ilke="Eksik halka, önceki ve sonraki adımı birbirine bağlamalıdır.", veri="Önce yapraklar yıkanıyor (ıslak); sonra 'When they are dry' deniyor.", sonuc="Arada yaprakları kurutan bir adım olmalıdır.",
  uyaran="belge", gorsel_islev="Konuşmanın dökümü ve eksik bölüm yalnız görseldedir.", g=lambda y: K8.sayfa(y, "Voice message from Grandpa", "\"Hello, Mina! We pick the mint in June. First, we wash the leaves carefully. Then ______ (noise). When they are dry, we crush them with our hands and keep them in a jar. We use them in soups all winter.\"", tur="mektup")),
13: dict(karar="yenile", kurgu="KG1", baglam_alani="iki kuzenin patatesi", neden="tek sözcük tanımı; R2 biriminin işi", zorluk="orta",
  kok="Two cousins describe their favourite snack in a cooking podcast. A student writes down what they say.\n\n**What is different in the two descriptions?**",
  **sec("C", "The way they cook the potatoes", [
    ("The way they cut the potatoes", "'Slice' fiilinin iki anlatımda da geçtiğini fark etmez."),
    ("The time they cook the potatoes", "Farklı yöntemlerin farklı süre isteyeceğini varsayar; ikisi de yirmi dakika."),
    ("The thing they put on the potatoes", "Yağ ile tuzu karıştırır; ikisi de tuz ekliyor.")]),
  ilke="İki süreç adım adım karşılaştırılır; ortak adımlar elenir.", veri="İkisi de dilimliyor, tuz ekliyor, 20 dakika pişiriyor; Sude kızgın yağda, Arda fırında.", sonuc="Fark pişirme yöntemidir.",
  uyaran="belge", gorsel_islev="İki anlatım yalnız kartlardadır.", g=lambda y: K8.kartlar(y, [("Sude", "elif", "I slice the potatoes and add some salt. Then I cook them in hot oil for twenty minutes."), ("Arda", "can", "I slice the potatoes and add some salt. Then I cook them in the oven for twenty minutes.")], sutun=2, etiket=False, boy=38)),
16: dict(karar="yenile", kurgu="KG5", baglam_alani="soğuk mutfakta hamur", neden="şerit + sayı karşılaştırma; 1 ve 7 ile aynı şablon", zorluk="zor",
  kok="A baker answers questions on the radio:\n\"Put your dough in a warm place and wait. In a warm kitchen, it becomes twice as big in an hour. In a cold kitchen, it needs much more time.\"\nCeyda makes bread at home and takes notes about her dough.\n\n**What should Ceyda do today, according to the baker?**",
  **sec("B", "Wait longer before she bakes the dough", [
    ("Put the dough in the oven immediately", "Bir saatlik süreyi her mutfak için geçerli sayar."),
    ("Add some cold water to the dough", "Hamurun küçük kalmasını su eksikliğine bağlar; fırıncı bunu söylemiyor."),
    ("Keep the dough in the fridge for an hour", "Soğuğun süreyi uzattığını tersine çevirir.")]),
  ilke="Fırıncının kuralı, notlardaki yeni koşula uygulanır.", veri="Pazar mutfak 24 °C ve hamur bir saatte iki kat; bugün 14 °C ve hamur hâlâ küçük.", sonuc="Mutfak soğuk olduğu için daha uzun beklemelidir.",
  uyaran="tablo", gorsel_islev="Mutfağın sıcaklığı ve hamurun durumu yalnız notlardadır.", g=lambda y: K8.tablo(y, "Ceyda's bread notes", ["", "Sunday", "Today"], [["Kitchen", "24 °C", "14 °C"], ["Time", "1 hour", "1 hour"], ["Dough", "twice as big", "still small"]], ilk_gen=0.3, renk="sari", H=640)),
20: dict(karar="yenile", kurgu="KG18", baglam_alani="bayat ekmek bölümü yorumları", neden="başlık bulma; 4'teki ana fikirle aynı iş", zorluk="orta",
  kok="A food podcaster says in her new episode:\n\"Is your bread two days old? It isn't rubbish! Cut it into small pieces and add some olive oil. Bake them for ten minutes and put them in your soup. I haven't thrown away any bread this year!\"\nFour listeners write what they have learned from the episode.\n\n**Which listener has understood the main idea?**",
  **sec("B", "\"Now I know how to use old bread at home.\"", [
    ("\"Now I know how to bake fresh bread at home.\"", "'Bread' ve 'bake' sözcüklerini birleştirip ekmek yapımı anlatıldığını sanır."),
    ("\"Now I know how to make a soup with olive oil.\"", "Çorbayı asıl konu sanır; o yalnız ekmeğin sunulduğu yerdir."),
    ("\"Now I know how to keep my bread fresh.\"", "Ekmeğin bayatlamasını önleme yolu anlatıldığını düşünür.")]),
  ilke="Ana fikir, anlatılan adımların hangi amaca hizmet ettiğidir.", veri="İki günlük ekmek kesiliyor, fırınlanıyor, çorbaya konuyor; yıl boyunca hiç atılmamış.", sonuc="Bölüm bayat ekmeği değerlendirmeyi anlatıyor."),
}
O = {
1: dict(karar="yenile", kurgu="KG4", baglam_alani="sıcak çikolata notları", neden="karışık resim sıralama; testteki 3 ile aynı iş",
  kok="Onur is listening to a recipe on the school radio:\n\"It's cold today, so let's make hot chocolate! Warm the milk slowly, but don't boil it. Add two spoons of cocoa and one spoon of sugar. Stir it well. Finally, put some cinnamon on top.\"\nHe takes notes while he is listening.",
  parts=[
  ("Find the TWO mistakes in Onur's notes and correct them.", "Warm the milk; don't boil it. / Add one spoon of sugar, not three.", 4, (2, "Bir yanlışı bulup düzelten ya da iki yanlışı da gösterip düzeltmeyen cevap 2 puan alır.")),
  ("Explain in ONE sentence what the speaker is describing.", "She is describing how to make hot chocolate.", 2, (1, "Yalnız \"hot chocolate\" yazan, yapım sürecini belirtmeyen cevap 1 puan alır.")),
  ("Onur's little brother doesn't like cinnamon. Suggest a different last step for him.", "Put some small pieces of chocolate on top.", 2, (1, "Yalnız \"Don't put cinnamon\" yazıp yeni bir adım önermeyen cevap 1 puan alır."))],
  uyaran="belge", gorsel_islev="Düzeltilecek yanlışlar yalnız Onur'un notlarındadır.", g=lambda y: K8.sayfa(y, "Onur's notes", "1. Boil the milk.\n2. Add two spoons of cocoa.\n3. Add three spoons of sugar.\n4. Stir it well.\n5. Put some cinnamon on top.", tur="not")),
2: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the FOUR ingredients of the dish.", "tomatoes, green pepper, olive oil, eggs", 2, (1, "İki ya da üç malzemeyi doğru yazan cevap 1 puan alır.")),
  ("Explain which vegetable goes into the pan first and how the chef cooks it.", "The green pepper goes first. The chef fries it in olive oil for two minutes.", 2, (1, "Yalnız sebzeyi ya da yalnız \"fry\" fiilini yazan cevap 1 puan alır.")),
  ("Your friend has no tomatoes at home. Decide if this is a problem and write ONE reason.", "It's a problem, because tomatoes are one of the main ingredients of menemen.", 2, (1, "Kararını yazıp neden göstermeyen cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the main idea of Selin's talk in ONE sentence.", "Selin learned to make lemonade, and waiting is the most important part.", 2, (1, "Yalnız limonata yapmayı öğrendiğini ya da yalnız beklemenin önemini yazan cevap 1 puan alır.")),
  ("Explain why you think lemonade must stay in the fridge for two hours.", "Because it tastes better when it is cold.", 2, (1, "\"To wait\" gibi konuşmayı yineleyen ama neden bildirmeyen cevap 1 puan alır.")),
  ("Selin's friends are coming at four o'clock. Write the latest time she must put the lemonade in the fridge and show how you know.", "At two o'clock, because it needs two hours.", 2, (1, "Yalnız saati yazıp iki saatlik süreyi belirtmeyen cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG15", parts=[
  ("Check the two bars in Ayşe's graph. Explain if they are correct for 2 people.", "Both are correct. Rice is 200 grams and butter is 25 grams, half of the amounts for 4 people.", 2, (1, "Yalnız bir çubuğu miktarıyla denetleyen cevap 1 puan alır.")),
  ("Ayşe wants to cook for 8 people. Write how much rice and how much butter she needs.", "She needs 800 grams of rice and 100 grams of butter.", 2, (1, "Yalnız bir miktarı doğru yazan cevap 1 puan alır.")),
  ("Write the first TWO steps of cooking rice. Use \"First\" and \"Then\".", "First, wash the rice. Then, melt the butter in a pot.", 2, (1, "Bir adımı doğru yazan ya da adımları sıralama sözcüğü olmadan yazan cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG17", parts=[
  ("Write the process of making tarhana in THREE short steps. Put them in the correct order.", "mix the ingredients → leave the mixture for some days → dry it in the sun", 3, (1, "Bir adımı doğru yerde yazan cevap 1, iki adımı doğru yerde yazan cevap 2 puan alır.")),
  ("Explain why families make tarhana in summer, not in winter.", "Because they need the sun to dry it.", 2, (1, "\"Because summer is hot\" gibi kurutma adımıyla ilgisini kurmayan cevap 1 puan alır.")),
  ("Compare tarhana with fresh yoghurt. Decide which one you can keep longer and write ONE reason.", "You can keep tarhana longer because it is dry.", 2, (1, "Yalnız \"tarhana\" yazıp neden göstermeyen cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
import kart8 as _k8
def _portre(ad, cx, cy, d, zemin=None):   # kart8.avatar çocukların başını gözden kesiyordu
    if ad is None or ad.startswith("ikon:"): return _eski(ad, cx, cy, d, zemin)
    F_ = F; c = f"por_{ad}_{int(cx)}_{int(cy)}"
    return (F_.circle(cx, cy, d / 2, zemin or F_.P["acik_sari"], sw=2.5) + f'<clipPath id="{c}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{d / 2 - 2:.1f}"/></clipPath><g clip-path="url(#{c})">'
            + F_.K.kisi(ad, "on_duz", cx, cy + d * 1.62, d * 2.02) + "</g>" + F_.circle(cx, cy, d / 2, "none", sw=2.5))
_eski = getattr(_k8.avatar, "asil", _k8.avatar); _portre.asil = _eski; _k8.avatar = _portre
