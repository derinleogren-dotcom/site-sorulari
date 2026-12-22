# İngilizce 8 · E8.3.W1
def N(kg, alan, neden, kok, harf, dogru, c, ilke, veri, sonuc, **k):
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **sec(harf, dogru, c), ilke=ilke, veri=veri, sonuc=sonuc, **({"gorsel": None} if "g" not in k else {}), **k)
def X(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **k)
    if cd: d["celdiriciler"] = cd
    return d
BT = []; BO = []
T = {
1: N("KG7", "kuru çiçekli kitap ayracı", "çay ve sandviç adımları komşu birimlerde de var",
  "Selin makes bookmarks with dried flowers for the school charity sale. She drew these notes first, and now she is writing the steps in full sentences.\n\n**Which text should Selin write?**",
  "C", "First, pick a small flower. Then, put it between two papers. After that, keep it under a heavy book for two weeks. Finally, glue it on a card.", [
    ("First, pick a small flower. Then, put it between two papers. After that, glue it on a card. Finally, keep it under a heavy book for two weeks.", "Son iki notun sırasını değiştirir; çiçek kurumadan yapıştırılır."),
    ("First, put a small flower between two papers. Then, pick it. After that, keep it under a heavy book for two weeks. Finally, glue it on a card.", "Üçüncü ve dördüncü notu denetler, ilk ikisinin sırasına bakmaz."),
    ("First, pick a small flower. Then, put it between two papers. After that, keep it under a heavy book for two days. Finally, glue it on a card.", "Sırayı doğru izler, 'two weeks' yerine 'two days' yazıldığını kaçırır.")],
  "Kısa notlar yazıya çevrilirken sıra da süre de korunur.", "Notlar: çiçeği kopar → iki kâğıt arası → ağır kitap, 2 hafta → karta yapıştır.", "Dört notu aynı sıra ve süreyle yazan metin C'dir.",
  uyaran="şema", gorsel_islev="Adımların sırası ve süresi yalnız Selin'in notlarındadır.",
  g=lambda y: K8.akis(y, ["pick a small flower", "between two papers", "heavy book · 2 weeks", "glue · card"], baslik="Dried flower bookmark")),
2: X("'Then' sıradaki adımı, 'Finally' son adımı bağlar.", "Üç adım var: yıka → kes → tarçınla ye; boşluk ortadaki adımdadır.", "Orta adıma 'Then' gelir.",
  dict(B="Kesme işini yıkamanın nedeni sanır; 'because' neden bildirir.", C="Boşluktan sonra bir adım daha geldiğini görmez.", D="İki adım arasında zıtlık olduğunu düşünür; işler art arda."),
  kok="Mert's apple snack recipe has a missing linker:\n\"First, wash the apples. ______, cut them into small pieces. After that, put some cinnamon on them and enjoy your snack.\"\n\n**Which linker completes Mert's recipe?**"),
3: N("KG17", "fidan dikme günü", "sandviç adımları L1 ve SP1'de de var",
  "Kaan is writing a leaflet for the tree-planting day, but one step is missing in his text:\n\"First, dig a deep hole. Next, put the young tree in the hole. ______ Finally, give the tree a lot of water.\"\n\n**Which sentence completes Kaan's text?**",
  "B", "After that, fill the hole with soil.", [
    ("After that, dig another deep hole.", "İlk adımı yineler; ağaç zaten çukura konmuştur."),
    ("Before that, choose a sunny place.", "Yer seçimi çukurdan öncedir; metnin başına gelmesi gerekirdi."),
    ("Finally, take a photo of the tree.", "'Finally' sözcüğünün sonraki cümlede kullanıldığını görmez.")],
  "Eksik cümle hem işin mantığına hem de çevresindeki bağlaçlara uymalıdır.", "Ağaç çukurda; sulamadan önce çukurun toprakla dolması gerekir. 'Finally' sonda kullanılmış.", "Boşluğa 'After that, fill the hole with soil.' gelir."),
4: X("'Finally' yalnız sürecin son adımında kullanılır.", "II'den sonra iki adım daha var: suyu süz, sosu ekle.", "II. cümledeki 'Finally' yerine 'Next' gelmelidir.",
  dict(A="'First' ile başlayan cümle gerçekten ilk adımdır; doğrudur.", C="'After that' ara adımları bağlar; burada yerindedir.", D="Son adımda 'Then' de kullanılabilir; asıl hata daha öndedir.")),
5: N("KG3", "granola karışımı", "SP1'deki kurabiye grafiğiyle aynı iş",
  "Class 8/B makes granola for the school kitchen. Ela is writing about the mixture, and she uses the pie chart in her text.\n\n**Which sentence can Ela write in her text?**",
  "A", "Half of the mixture is oats, and there is more honey than raisins.", [
    ("A quarter of the mixture is oats, and there is more honey than raisins.", "Dörtte birlik fındık dilimini yulafın dilimi sanır."),
    ("Half of the mixture is oats, and there are more raisins than honey.", "Yulafı doğru okur, en küçük iki dilimi karıştırır."),
    ("Half of the mixture is nuts, and there is more honey than raisins.", "En büyük dilimin hangi malzemeye ait olduğunu yanlış eşler.")],
  "Cümledeki iki yargı da grafikle ayrı ayrı doğrulanır.", "Yulaf %50 (yarısı), fındık %25, bal %15, kuru üzüm %10.", "Yulaf yarısıdır ve bal üzümden çoktur.",
  uyaran="grafik", gorsel_islev="Malzemelerin oranı yalnız daire grafiğindedir.",
  g=lambda y: K8.pasta(y, "Class 8/B granola mixture", ["oats", "nuts", "honey", "raisins"], [50, 25, 15, 10])),
6: N("KG17", "nane kurutma", "tohum–saksı sırası SP1'de de var", 
  "Defne wrote a short text about drying mint for a gardening magazine. The editor wants to add this sentence: \"Turn them over once a day.\"\n\nFirst, pick the mint early in the morning. (I) Next, wash the leaves in cold water. (II) After that, leave them on a clean cloth for five days. (III) Finally, put the dry leaves in a glass jar. (IV)\n\n**Where should the editor put the new sentence?**",
  "C", "III", [
    ("I", "'Them' sözcüğünü nane dallarına bağlar; henüz kurutma başlamadı."),
    ("II", "Yıkanan yaprakların çevrileceğini sanır; beş günlük bekleme sonradır."),
    ("IV", "Yaprakları kavanozda çevirmeyi düşünür; o sırada kurumuşlardır.")],
  "Eklenen cümle, hem 'them' sözcüğünün gösterdiği şeye hem de süreye uymalıdır.", "'Once a day' günlerce süren bir iş ister; beş gün süren tek adım bezde kurutmadır.", "Cümle, 'for five days' cümlesinden hemen sonra III'e gelir.", zorluk="orta"),
7: N("KG7", "kilim yapımı", "zeytinyağı süreci R1'de de var",
  "For the school magazine, Tuna visited a carpet workshop in Uşak and made these notes about the process.\n\n**Which text matches Tuna's notes?**",
  "B", "First, the wool is washed. Then, it is coloured with plants. After it is dried, the carpet is made by hand.", [
    ("First, the wool is washed. After it is dried, it is coloured with plants. Then, the carpet is made by hand.", "'After it is dried' yapısını atlar, boyama ile kurutmayı yer değiştirir."),
    ("Before the wool is washed, it is coloured with plants. Then, it is dried and the carpet is made by hand.", "'Before' sözcüğünün sırayı ters çevirdiğini fark etmez."),
    ("First, the wool is washed. Then, the carpet is made by hand. Finally, it is coloured with plants and dried.", "Dört işi de bulur, dokumanın en sonda olduğunu atlar.")],
  "'After/Before + cümle' yapısında hangi işin önce olduğu bağlaçtan anlaşılır.", "Notlar: yıka → bitkilerle boya → kurut → halıyı elde yap.", "Sırayı koruyan metin B'dir.",
  uyaran="şema", gorsel_islev="İşlerin sırası yalnız Tuna'nın notlarındadır.",
  g=lambda y: K8.akis(y, ["wash the wool", "colour it with plants", "dry the wool", "make the carpet by hand"], baslik="Carpet workshop · my notes", sutun=2, renk="kirmizi")),
8: X("Art arda gelen iki adım 'and' ile birleştirilir; 'before/after' kullanılırsa sıra değişebilir.", "Kart: 5. adım keki fırına koy, 6. adım kırk dakika bekle.", "Sırayı koruyan birleşik cümle D'dir.",
  **sec("D", "Put the cake in the oven and wait for forty minutes.", [
    ("Wait for forty minutes and put the cake in the oven.", "'And' bağlacını doğru seçer, adımların sırasını ters yazar."),
    ("Put the cake in the oven after you wait for forty minutes.", "'After' sözcüğünden sonraki işin önce yapıldığını bilmez."),
    ("Before you put the cake in the oven, wait for forty minutes.", "'Before' cümle başında olunca bekleme işinin öne geçtiğini atlar.")])),
9: N("KG9", "jöle tarifi", "SP1'deki 'ilk adım eksik' sorusunun aynısı",
  "Elif sent her jelly recipe to her cousin Mert. Two hours later, he writes to her again.\n\n**Which sentence should Elif add to her recipe?**",
  "B", "Leave it in the fridge for at least four hours.", [
    ("Mix the jelly powder with some hot water.", "Bu adım tarifte zaten var; sorunun nedenini aramaz."),
    ("Put the bowl on the table for two hours.", "Mert'in beklediği süreyi çözüm sanır; jöle bu sürede donmamış."),
    ("Add more hot water before you serve it.", "Sıvı jöleye su eklemenin durumu kötüleştireceğini düşünmez.")],
  "Okurun yaşadığı sorun, metinde eksik kalan bilgiyi gösterir.", "Tarif buzdolabını söylüyor ama ne kadar bekleneceğini söylemiyor; jöle iki saatte hâlâ sıvı.", "Eklenmesi gereken bilgi buzdolabında bekleme süresidir.",
  uyaran="belge", gorsel_islev="Tarif ve Mert'in sorunu yalnız telefon ekranındadır.",
  g=lambda y: K8.telefon(y, "Elif", [("sol", "Mix the jelly powder with hot water. Pour it into a bowl. Put it in the fridge. Then serve it with fruit.", "14:00"), ("sag", "Elif, I put it in the fridge two hours ago, but my jelly is still like water!", "16:05")], avatar_ad="elif")),
10: N("KG7", "dedenin sözlü tarifi", "emir kipi seçme işi SP1'de de var",
  "The cooking club changes grandparents' words into short recipe sentences. Grandpa Hasan says, \"I always turn off the heat first. Only after that do I put two spoons of honey in the milk.\"\n\n**Which recipe sentence has the same meaning?**",
  "A", "Turn off the heat, and then add two spoons of honey.", [
    ("Add two spoons of honey before you turn off the heat.", "'Before' ile sıranın tersine döndüğünü görmez."),
    ("Turn off the heat after you add two spoons of honey.", "'After that' ifadesini duyup 'after' geçen cümleyi seçer."),
    ("Add two spoons of honey, and then turn off the heat.", "İki işi doğru bulur, hangisinin önce olduğunu denetlemez.")],
  "Söz yazıya çevrilirken biçim değişir, işlerin sırası değişmez.", "Dede önce ocağı kapatıyor, balı ondan sonra ekliyor.", "Aynı sırayı emir kipiyle veren cümle A'dır.", zorluk="orta"),
11: N("KG8", "uçurtma yapımı", "patates tarifi SP1'de de var",
  "Ali's first text was: \"First, make a cross with two sticks. Then, cover it with paper. Then, let the glue dry. Then, tie the string.\" His teacher answers him in a message.\n\n**Which is the best new version of Ali's text?**",
  "C", "First, make a cross with two sticks. Then, cover it with paper. After the glue dries for an hour, tie the string.", [
    ("First, make a cross with two sticks. Then, cover it with paper. Then, wait for an hour and tie the string.", "Süreyi ekler, 'then' sözcüğünün yine iki kez kullanıldığını görmez."),
    ("First, make a cross with two sticks. Then, cover it with paper. After the glue dries, tie the string.", "Bağlaçları düzeltir, öğretmenin istediği süreyi yazmaz."),
    ("First, make a cross with two sticks. Then, tie the string. After an hour, cover it with paper.", "İki isteği yerine getirir ama adımların sırasını bozar.")],
  "Düzeltilen metin, öğretmenin iki isteğini karşılamalı ve sırayı korumalıdır.", "İstekler: 'then' en çok bir kez; yapıştırıcının kuruma süresi yazılacak.", "İki isteği karşılayıp sırayı koruyan metin C'dir.",
  uyaran="belge", gorsel_islev="Öğretmenin istekleri yalnız mesajdadır.",
  g=lambda y: K8.telefon(y, "Ms. Aydın", [("sol", "Good work, Ali! Your steps are in the right order.", "18:20"), ("sol", "Please change two things: use \"then\" only once, and write how long the glue needs.", "18:21"), ("sag", "Thank you! It needs an hour. I'm writing it again now.", "18:25")])),
12: X("Süreç yazısında her cümle bir adım anlatır; genel bilgi cümlesi akışı bozar.", "I, III ve IV karıştır → dök → çevir adımlarıdır; II ülkelerle ilgili bir bilgidir.", "Tariften çıkarılması gereken cümle II'dir.",
  dict(A="'First' ile başlayan cümle sürecin ilk adımıdır; metinde kalmalıdır.", C="'The mixture' ilk cümledeki karışımı gösterir; konuya bağlıdır.", D="'The other side' ifadesini konu dışı sanır; oysa pişirme adımıdır."),
  kok="A student's pancake recipe for the school website has one sentence that breaks the order of the steps:\n(I) First, mix the flour, eggs and milk. (II) People eat pancakes in many different countries. (III) Then, pour the mixture into a hot pan. (IV) Finally, turn the pancake and cook the other side.\n\n**Which sentence should be removed from the recipe?**"),
13: X("Karttaki numaralar cümledeki bağlaçlarla eşlenir.", "1 muz, 2 süt, 3 bal, 4 hazır içecek.", "2. ve 3. adım: önce bir bardak süt, sonra bir kaşık bal.",
  **sec("C", "After that, add a glass of milk and then a spoon of honey.", [
    ("After that, add a spoon of honey and then a glass of milk.", "Malzemeleri bulur, 2. ve 3. resmin sırasını ters yazar."),
    ("First, cut the banana and then add a glass of milk.", "Birinci ve ikinci adımı yazar; istenen 2 ve 3'tür."),
    ("Finally, add a spoon of honey and pour it into a glass.", "Üçüncü ve dördüncü adımı yazar; istenen 2 ve 3'tür.")])),
14: X("'Before' öncesini, 'when' anını, 'until' ise bir işin bitiş noktasını bildirir.", "El yıkama başlamadan önce; pirinç su kaynayınca; pişirme su bitene kadar.", "Doğru dizi Before – When – until'dir.",
  dict(A="'After you start' der; eller işe başlamadan yıkanır.", C="'Until' sözcüğünü cümle başında 'önce' anlamında kullanır.", D="Son boşlukta 'after' seçer; suyu bitmiş pilavı pişirmeye devam eder."),
  kok="Grandma's rice recipe is very old, and three words on the page have disappeared. Zeynep is writing it again for the family cookbook.\n\n**Which set completes Grandma's recipe?**",
  uyaran="belge", gorsel_islev="Tarif metni ve boşluklar yalnız eski sayfadadır.",
  g=lambda y: K8.sayfa(y, "Grandma's rice", "(1) ______ you start, wash your hands.\n(2) ______ the water boils, add the rice.\nCook it (3) ______ the water is gone.", tur="mektup")),
15: X("Metindeki yiyecek ve içecekler fotoğraftakilerle tek tek eşlenir.", "Fotoğraf: iki yumurta, ekmek, peynir, bir bardak süt.", "Dört yiyeceği de doğru anlatan metin A'dır.",
  **sec("A", "First, I boil two eggs. Then I cut some bread and cheese. Finally, I pour a glass of milk.", [
    ("First, I boil two eggs. Then I cut some bread and tomatoes. Finally, I pour a glass of milk.", "Peynir yerine domates yazıldığını fark etmez."),
    ("First, I boil an egg. Then I cut some bread and cheese. Finally, I pour a glass of milk.", "Yiyecekleri denetler, yumurtanın sayısına bakmaz."),
    ("First, I boil two eggs. Then I cut some bread and cheese. Finally, I make a cup of tea.", "Son cümledeki içeceği fotoğrafla karşılaştırmaz.")]),
  istem="A simple breakfast table seen from slightly above, morning light from a window. On the table: exactly two boiled eggs in two egg cups, a loaf of bread on a wooden board with three slices cut, one block of white cheese on a small plate, and one full glass of milk. Nothing else to eat or drink: no tomatoes, no olives, no tea, no juice. No people."),
16: N("KG2", "sütlacı daha çok kişiye uyarlama", "SP1'deki edilgen çift boşluk sorusunun aynısı",
  "Efe has a rice pudding recipe for four people, but he is writing it for eight people for the class booklet.\n\n**Which sentence should Efe write?**",
  "D", "Then, add two litres of milk and cook it for thirty minutes.", [
    ("Then, add one litre of milk and cook it for thirty minutes.", "Tarifi olduğu gibi kopyalar, kişi sayısının arttığını atlar."),
    ("Then, add two litres of milk and cook it for sixty minutes.", "Sütle birlikte süreyi de iki katına çıkarır, kart notunu okumaz."),
    ("Then, add one litre of milk and cook it for sixty minutes.", "Yalnız süreyi iki katına çıkarır, asıl değişmesi gereken sütü bırakır.")],
  "Kişi sayısı iki katına çıkınca malzeme de iki katına çıkar; pişme süresi karttaki nota göre değişmez.", "4 kişi: 1 litre süt, 30 dakika. 8 kişi: 1 × 2 = 2 litre; not: süre aynı kalır.", "Efe iki litre süt ve otuz dakika yazmalıdır.",
  uyaran="tablo", gorsel_islev="Miktar, süre ve sürenin değişmediği notu yalnız karttadır.",
  g=lambda y: K8.tablo(y, "Rice pudding · for 4 people", ["", ""], [["Milk", "1 litre"], ["Rice", "100 grams"], ["Sugar", "150 grams"], ["Cooking time", "30 minutes"]], ilk_gen=0.4, renk="sari", H=780, not_="Note: The cooking time is the same for more people.")),
17: X("Duyurudaki sıra, yer ve gün cümlede aynen korunmalıdır.", "1. adım: Oda 3'te kayıt. 2. adım: perşembe boş kavanoz.", "Üç bilgiyi de doğru veren cümle A'dır.",
  **sec("A", "First, sign up in Room 3. Then, bring an empty jar on Thursday.", [
    ("First, bring an empty jar on Thursday. Then, sign up in Room 3.", "Bilgileri doğru bulur, iki adımın sırasını değiştirir."),
    ("First, sign up on Thursday. Then, bring an empty jar to Room 3.", "Gün ile oda bilgisini yanlış adımlara yazar."),
    ("First, sign up in Room 3. Then, bring a jar of jam on Thursday.", "Reçelin okulda yapılacağını atlar, dolu kavanoz getirileceğini sanır.")])),
18: X("Kapanış cümlesi 'Finally' ile başlar ve hazır ürünün son işini anlatır.", "Karıştır → tuz → köpürene kadar çırp; ayran hazırdır, sıra servistedir.", "Metin 'Finally, pour it into glasses…' ile biter.",
  **sec("B", "Finally, pour it into glasses and enjoy your ayran!", [
    ("Finally, mix the yoghurt and water in a big bowl.", "'Finally' sözcüğüne güvenir, ilk adımın yinelendiğini görmez."),
    ("First, put the glasses in the fridge for an hour.", "Hazırlık işidir; 'First' metnin sonunda kullanılamaz."),
    ("Then, add a little more salt before it is foamy.", "Köpürtme adımı bitti; önceki aşamaya geri döner.")])),
19: X("Tablodaki ✓ işi yaptığını, ✗ yapmadığını gösterir; 'but' ikisini karşı karşıya getirir.", "Sebze yıkama ✓, sofra kurma ✓, fırın ✗, bulaşık ✗.", "Bu bilgilere uyan cümle D'dir.",
  **sec("D", "I wash the vegetables and set the table, but I don't use the oven.", [
    ("I wash the vegetables and use the oven, but I don't set the table.", "Sofra ile fırın sütunlarını birbirine karıştırır."),
    ("I set the table and wash the dishes, but I don't use the oven.", "Bulaşık sütunundaki çarpıyı tik gibi okur."),
    ("I use the oven and wash the dishes, but I don't set the table.", "Tik ile çarpının anlamını tersine çevirir.")])),
20: N("KG17", "şişeden kuş yemliği", "limonata metni SP1'de de var; tek anlamlı şık bakar bakmaz bulunuyordu", 
  "Arda's text for a writing competition has no first sentence:\n\"______ First, cut two small windows in the bottle. Next, put some seeds in it. After that, tie a string around the top. Finally, hang it on a tree and watch your visitors.\"\n\n**Which is the best first sentence for Arda's text?**",
  "C", "You can make a bird feeder from an old plastic bottle in ten minutes.", [
    ("You can buy a good bird feeder from a pet shop for your school garden.", "'Bird feeder' konusunu bulur; metnin satın almayı değil yapımı anlattığını atlar."),
    ("You can see a lot of different birds in our school garden in winter.", "'Visitors' sözcüğüne bakar, metnin kuşları tanıtmadığını görmez."),
    ("You can recycle old plastic bottles in the yellow bin at our school.", "'Bottle' sözcüğüne takılır; şişe burada geri dönüşüm kutusuna atılmıyor.")],
  "Giriş cümlesi, süreçte ne yapılacağını ve neyin kullanılacağını söyler.", "Şişe, tohum, ip ve ağaç birlikte kuş yemliği yapımını gösterir.", "Ürünü ve malzemeyi tanıtan giriş C'dir."),
}
O = {
1: dict(karar="onar", kurgu="KG7", parts=[
  ("Write the process in FOUR sentences. Use 'first', 'then', 'after that' and 'finally'.", "First, chop the peppers and tomatoes. Then, fry the peppers in oil. After that, add the tomatoes. Finally, break the eggs and stir.", 4, (2, "Dört adımı sırayla yazıp sıralama sözcüğü kullanmayan ya da iki adımı sözcükleriyle doğru yazan cevap 2 puan alır.")),
  ("Your friend doesn't like peppers. Rewrite the first TWO steps for your friend.", "First, chop the onions and tomatoes. Then, fry the onions in oil. (Biber çıkarılmış her uygun değişiklik kabul edilir.)", 3, (1, "Biberi yalnız bir adımdan çıkaran cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG4", parts=[
  ("Rewrite the text with at least FOUR linkers.", "First, wash the rice. Then, fry it in butter. After that, add hot water and salt. Next, cook it for fifteen minutes. Finally, wait for five minutes before you serve it.", 4, (2, "İki ya da üç bağlacı doğru yerde kullanan cevap 2 puan alır.")),
  ("Write a title for the text.", "How to Cook Rice (Pilav yapımını anlatan her başlık kabul edilir.)", 1, None),
  ("Ali says, \"You can add the water before you fry the rice.\" Explain why his idea is wrong.", "Because you can't fry wet rice in butter. / First you fry it, and then you boil it in water.", 2, (1, "\"The order is wrong\" yazıp suyun kavurmayı engellediğini söylemeyen cevap 1 puan alır."))]),
3: dict(karar="yenile", kurgu="KG17", baglam_alani="pamuktan tişörte", neden="SP1 O4 ile aynı buğday–un–ekmek resimleri",
  kok="Kerem prepares a poster about T-shirts for the science fair. He made these notes, and he also found this fact: \"One T-shirt needs about 2,700 litres of water.\"",
  parts=[
  ("Write ONE sentence for each note. Use the passive (is/are + V3) and linkers.", "First, the cotton is picked. Then, it is cleaned in the factory. After that, the cloth is made. Finally, the T-shirts are sewn / made.", 4, (2, "Dört notu doğru sırada yazıp edilgen yapıyı kuramayan ya da iki cümleyi tam doğru yazan cevap 2 puan alır.")),
  ("Join the first two notes in one sentence. Use 'after' or 'before'.", "After the cotton is picked, it is cleaned. / The cotton is picked before it is cleaned.", 2, (1, "Bağlacı doğru seçip iki işin sırasını ters kuran cevap 1 puan alır.")),
  ("Write ONE piece of advice for the readers of the poster. Use the fact about water in your reason.", "Wear your T-shirts for a long time because one T-shirt needs 2,700 litres of water.", 3, (1, "Öneri yazıp su bilgisine bağlamayan cevap 1 puan alır."))],
  uyaran="şema", gorsel_islev="Üretimin aşamaları ve sırası yalnız Kerem'in notlarındadır.",
  g=lambda y: K8.akis(y, ["pick the cotton (field)", "clean it (factory)", "make the cloth", "make the T-shirts"], baslik="From cotton to T-shirt", renk="yesil")),
4: dict(karar="onar", kurgu="KG15", parts=[
  ("Write at least FOUR steps for your classmates. Use linkers.", "First, fill in the form in the library. Then, give it to Ms Aydın. After that, bring an apron on Wednesday. Finally, come to the school kitchen at 3 p.m.", 4, (2, "Dört adımı bağlaçsız yazan ya da iki adımı bağlacıyla doğru yazan cevap 2 puan alır.")),
  ("Can comes to the school kitchen on Wednesday at 3 p.m. with his apron, but his name isn't on the list. Explain what he forgot to do.", "He forgot to fill in the form / to give the form to Ms Aydın.", 2, (1, "\"He forgot the club rules\" gibi formu belirtmeyen cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG17", parts=[
  ("Write a short paragraph (at least 5 sentences). Use at least FOUR different linkers (first, then, next, after that, finally, before, when).", "To plant a flower, first fill a pot with soil. Then, make a small hole. After that, put the seed in it. Next, water it. Finally, put the pot in a sunny place.", 6, (3, "Beş cümlesi doğru sırada olup ikiden az bağlaç kullanan ya da üç adımı bağlaçlarıyla yazan cevap 3 puan alır.")),
  ("Choose ONE step in your paragraph. Explain what happens if the reader forgets it.", "If you forget to water it, the seed doesn't grow. (Seçilen adımla tutarlı her sonuç kabul edilir.)", 2, (1, "Adımı seçip sonucunu yazmayan cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
import kart8 as _k8
def _portre(ad, cx, cy, d, zemin=None):   # kart8.avatar çocukların başını gözden kesiyordu
    if ad is None or ad.startswith("ikon:"): return _eski(ad, cx, cy, d, zemin)
    F_ = F; c = f"por_{ad}_{int(cx)}_{int(cy)}"
    return (F_.circle(cx, cy, d / 2, zemin or F_.P["acik_sari"], sw=2.5) + f'<clipPath id="{c}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{d / 2 - 2:.1f}"/></clipPath><g clip-path="url(#{c})">'
            + F_.K.kisi(ad, "on_duz", cx, cy + d * 1.62, d * 2.02) + "</g>" + F_.circle(cx, cy, d / 2, "none", sw=2.5))
_eski = getattr(_k8.avatar, "asil", _k8.avatar); _portre.asil = _eski; _k8.avatar = _portre
def _firin(x, y, w, h):   # fırın ve içinde kek kalıbı
    a, b = x + w / 2, y + h / 2
    return (F.rect(a - 170, b - 165, 340, 330, "#C9D3DC", rx=14, sw=4) + F.rect(a - 170, b - 165, 340, 70, "#8E9BA8", rx=14, sw=4) + "".join(F.circle(a + d, b - 130, 17, "#FFFFFF", sw=3) for d in (-110, -50, 50, 110))
            + F.rect(a - 120, b - 80, 240, 14, "#6B7580", rx=7, sw=2) + F.rect(a - 135, b - 45, 270, 180, "#F9C66B", rx=10, sw=4) + F.line(a - 135, b + 95, a + 135, b + 95, sw=4)
            + f'<path d="M{a-75},{b+40} Q{a},{b-25} {a+75},{b+40} Z" fill="#8A5A3B" stroke="#3A3A3A" stroke-width="3"/><path d="M{a-85},{b+40} L{a+85},{b+40} L{a+68},{b+93} L{a-68},{b+93} Z" fill="#9AA5AF" stroke="#3A3A3A" stroke-width="3"/>')
def _smoothie(x, y, w, h):   # muzlu sütlü içecek: açık sarı bardak, pipet, muz dilimi
    a, b = x + w / 2, y + h / 2
    return (F.line(a + 20, b + 60, a + 55, b - 135, sw=10, color="#4A7FC1") + f'<path d="M{a-62},{b-60} L{a+62},{b-60} L{a+48},{b+105} L{a-48},{b+105} Z" fill="#F8E7A6" stroke="#3A3A3A" stroke-width="3"/><path d="M{a-68},{b-100} L{a+68},{b-100} L{a+48},{b+108} L{a-48},{b+108} Z" fill="none" stroke="#3A3A3A" stroke-width="4"/>'
            + F.ellipse(a, b - 60, 62, 12, "#FFF6D6", sw=2.5) + F.circle(a - 62, b - 95, 28, "#FFF1B8", sw=3) + "".join(F.circle(a - 62 + i, b - 95 + j, 3, "#8A5A3B", sw=0.5) for i, j in ((-8, 4), (8, 4), (0, -8))))
T[8].update(gorsel_islev="Adımların sırası yalnız kart üzerindedir.", uyaran="resim",
  g=lambda y: F.paneller(y, [_firin, lambda x, y, w, h: F.K.ikon("kronometre")(x + w / 2, y + h / 2, 300)], sutun=2, alt_yazilar=["Step 5: Put the cake in the oven.", "Step 6: Wait for forty minutes."], H=460, boy=40))
T[13].update(gorsel_islev="Adımların sırası yalnız resimli karttadır.", uyaran="resim",
  g=lambda y: F.paneller(y, [lambda x, y, w, h: F.K.ikon("muz")(x + w / 2, y + h / 2, 230), lambda x, y, w, h: F.K.ikon("sut_bardak")(x + w / 2, y + h / 2, 230), lambda x, y, w, h: F.K.ikon("bal_kavanozu")(x + w / 2, y + h / 2, 230), _smoothie], sutun=4, alt_yazilar=["1", "2", "3", "4"], H=400, boy=42, arka="#F7F9FB"))
T[19].update(gorsel_islev="Defne'nin yaptığı ve yapmadığı işler yalnız tablodadır.", uyaran="tablo",
  g=lambda y: K8.tablo(y, "Defne's jobs in the kitchen", ["", "wash the vegetables", "set the table", "use the oven", "wash the dishes"], [["Defne", "OK", "OK", "X", "X"]], ilk_gen=0.18, renk="yesil", H=560))
