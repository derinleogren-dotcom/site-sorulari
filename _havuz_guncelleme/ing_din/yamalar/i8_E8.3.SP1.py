# İngilizce 8 · E8.3.SP1
def N(kg, alan, neden, kok, harf, dogru, c, ilke, veri, sonuc, **k):
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **sec(harf, dogru, c), ilke=ilke, veri=veri, sonuc=sonuc, **({"gorsel": None} if "g" not in k else {}), **k)
def X(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **k)
    if cd: d["celdiriciler"] = cd
    return d
BT = []; BO = []
T = {
1: X("Anlatım, karttaki adımların sırasını ve malzemelerini aynen izlemelidir.", "Kart: ekmek → tereyağı → peynir → domates ve kapatma.", "Dört adımı bu sırayla anlatan tek seçenek D'dir.",
  **sec("D", "First, I take two slices of bread. Then I put butter and cheese on one slice. Finally, I add tomatoes and close it.", [
    ("First, I take two slices of bread. Then I put cheese and butter on one slice. Finally, I close it and add tomatoes.", "Malzemeleri doğru bulur, domatesin kapatmadan önce konduğunu atlar."),
    ("First, I take two slices of bread. Then I put tomatoes on one slice. Finally, I add butter and cheese and close it.", "Yalnız ilk adımı ve 'close' sözcüğünü denetler, ortadaki sırayı ters çevirir."),
    ("First, I take two slices of bread. Then I put butter and cheese on one slice. Finally, I close it and put it in the oven.", "Sandviçi tostla karıştırır; kartta domates var, fırın yoktur.")])),
2: N("KG15", "mutfakta küçük yanık", "çay tarifi ve bağlaç seçme sette tekrar ediyor",
  "Ece burned her finger in the kitchen. She started to hold it under cool water at 12.00. The school nurse has this card on her wall. Now it is 12.10, and the nurse tells Ece what to do.\n\n**What does the nurse say?**",
  "B", "Keep your finger under cool water for ten more minutes.", [
    ("Cover your finger with a clean cloth now.", "İkinci adıma geçer; suyun altında yirmi dakika dolmadığını hesaplamaz."),
    ("Put some ice on your finger for ten minutes.", "Soğuk suyla buzu aynı sayar; kart buz konmamasını söylüyor."),
    ("Dry your finger and go back to the kitchen.", "On dakikayı yeterli sanır ve kapatma adımını da atlar.")],
  "Bir süreçte sonraki adıma ancak önceki adımın süresi dolunca geçilir.", "Kart: yirmi dakika su. 12.00'den 12.10'a on dakika geçti.", "On dakika daha su altında tutması gerekir.",
  uyaran="belge", gorsel_islev="Adımların süresi ve sırası yalnız hemşirenin kartındadır.",
  g=lambda y: K8.ekran(y, "SMALL BURNS", [["Step 1", "Hold the burn under cool water for 20 minutes."], ["Step 2", "Cover it with a clean cloth."], ["Step 3", "Tell an adult about it."]], alt="Never put ice on a burn.", tur="tahta", H=760)),
3: X("Eksik adım, bir önceki ve bir sonraki adımı birbirine bağlayan iştir.", "2. adımda mısır tencerede, 4. adımda patlamış mısır kâsede; arada mısırın patlaması gerekir.", "Kapağı kapatıp patlama bitene kadar beklenir.",
  **sec("C", "Cover the pot and wait until the popping stops.", [
    ("Put the corn in the pot with some more oil.", "İkinci adımı yineler; mısır zaten tencerededir."),
    ("Add some salt and eat it from the bowl.", "Kâse ve tuz dördüncü adımdadır; sırayı bir adım öne alır."),
    ("Wash the pot and put it on the table.", "Yemek sonrası işi pişirme sürecinin adımı sanır.")])),
4: X("Anlatılan yemek, malzemesi ve pişirme yöntemi birlikte aranarak bulunur.", "Mercimek, soğan, havuç; suda haşlanıyor, 'blend' ediliyor, limonla sıcak sunuluyor.", "Bu özelliklerin hepsi A'daki çorbada vardır.",
  dict(B="Sebze adlarını görüp salatayı seçer; salata haşlanıp ezilmez.", C="'Half an hour' süresini kekin pişme süresi sanır; kek suda haşlanmaz.", D="'Boil' sözcüğünden makarnaya gider; mercimek ve 'blend' bilgisini atlar.")),
5: N("KG4", "çamaşır makinesi", "saçma adımı bulma işi ipucusuz çözülüyordu",
  "Kerem describes how he uses the washing machine, but his clothes come out wet and still dirty:\n(I) First, I separate the white and coloured clothes. (II) Then I put one group into the machine. (III) After that, I press the start button. (IV) Next, I add the powder and choose the temperature.\n\n**Which step should Kerem move to the end of the process?**",
  "C", "III", [
    ("I", "Ayırma işini son adım sanır; giysiler makineye girmeden ayrılmalıdır."),
    ("II", "Giysileri en son koymayı düşünür; makine o zaman boş çalışır."),
    ("IV", "Zaten sonda duran adımı seçer; deterjan makine başlamadan konmalıdır.")],
  "Bir süreçte makineyi başlatmak, bütün hazırlık adımlarından sonra gelir.", "Kerem III'te başlatıyor, deterjanı ve sıcaklığı IV'te ayarlıyor; giysiler bu yüzden kirli çıkıyor.", "'Press the start button' adımı sona alınmalıdır."),
6: X("Grafikteki her sütun kendi malzemesinin gramını gösterir; cümledeki bütün miktarlar tek tek denetlenir.", "Un 300 g, tereyağı 150 g, şeker 100 g.", "Üç miktarı da doğru söyleyen cümle C'dir.",
  **sec("C", "We need 300 grams of flour, 150 grams of butter and 100 grams of sugar.", [
    ("We need 300 grams of sugar, 150 grams of butter and 100 grams of flour.", "Un ile şekerin sütunlarını yer değiştirerek okur."),
    ("We need 300 grams of flour, 150 grams of butter and 150 grams of sugar.", "Tereyağı ile şeker sütunlarını aynı yükseklikte sanır."),
    ("We need 150 grams of flour, 300 grams of butter and 100 grams of sugar.", "İlk iki sütunun değerlerini birbirine karıştırır.")])),
7: X("Süreç anlatılırken işi yapan önemli değilse edilgen yapı kullanılır: am/is/are + V3.", "Özne 'cocoa beans' çoğuldur; çekirdekler toplamaz, toplanır ve kurutulur.", "Boşluklara 'are picked' ve 'are dried' gelir.",
  dict(A="Etken fiil kullanır; çekirdekler kendileri toplama işi yapmış olur.", C="Şimdiki zamanı seçer; çekirdekler yine işi yapan özne olur.", D="V3'ü bilir ama 'are' yardımcı fiilini unutur.")),
8: X("Eksik ilk adım, ikinci adımdan önce yapılması gereken hazırlıktır.", "2. adımda sebzeler tencereye giriyor; ondan önce yıkanıp doğranmaları gerekir.", "Annenin sözü 'First, I wash and chop the vegetables.' olmalıdır.",
  **sec("A", "First, I wash and chop the vegetables.", [
    ("First, I boil them for thirty minutes.", "Karttaki üçüncü adımı ilk adım diye okur."),
    ("First, I pour the soup into bowls.", "Çorba henüz pişmedi; servis adımını başa alır."),
    ("First, I put some water in the pot.", "Su ikinci adımda geçiyor; aynı adımı yineler.")])),
9: N("KG17", "cam geri dönüşümü", "ayran sıralaması L1 ve R1'de de var",
  "Zeynep describes the life of a glass bottle for the school's environment club, but her sentence cards are mixed up.\na) There, it is washed and broken into small pieces.\nb) Finally, the hot glass gets a new shape.\nc) First, you put the empty bottle in the glass bin.\nd) Next, a lorry takes it to the factory.\n\n**Which is the correct order of Zeynep's cards?**",
  "B", "c – d – a – b", [
    ("c – a – d – b", "'There' sözcüğünün fabrikayı gösterdiğini fark etmez, yıkamayı öne alır."),
    ("d – c – a – b", "Kamyonun kutudan önce geldiğini düşünür, 'First' ipucunu atlar."),
    ("c – d – b – a", "Fabrikadan hemen sonra yeni şişeyi bekler, 'Finally' ipucunu atlar.")],
  "Sıralama sözcükleri (First, Next, Finally) ile yer gösteren 'There' sözcüğü birlikte izlenir.", "'There' ancak fabrikadan söz edildikten sonra gelebilir: d → a.", "Doğru sıra c – d – a – b'dir."),
10: X("Mesajlardaki her adım, seçeneklerdeki yöntem ve süreyle karşılaştırılır.", "Kes → zeytinyağı, tuz, biber ekle → kırk dakika fırında pişir ('bake').", "Elif patatesleri kırk dakika fırında pişiriyor.",
  **sec("C", "She bakes the potatoes for forty minutes.", [("She fries the potatoes in hot olive oil.", "Yağ geçtiği için 'fry' sanır; mesajda 'bake' yazıyor."), ("She doesn't add any salt to the potatoes.", "Yalnız zeytinyağını görür, aynı mesajdaki tuzu atlar."), ("She boils the potatoes before she bakes them.", "Patatesin önce haşlandığını varsayar; mesajda böyle bir adım yok.")])),
11: X("Resimlerin sırası, anlatımdaki First – Then – Finally sırasıyla aynı olmalıdır.", "I: saksı, II: tohum, III: sulama kabı.", "Saksıyı doldurma, tohumu ekme ve sulama sırasını D verir.",
  **sec("D", "First, I fill a pot with soil. Then I plant the seed. Finally, I water it.", [
    ("First, I plant the seed. Then I fill a pot with soil. Finally, I water it.", "Sulamanın yerini bilir, I. ve II. resmin sırasını ters çevirir."),
    ("First, I fill a pot with soil. Then I water it. Finally, I plant the seed.", "Saksıyı doğru başlatır, II. ve III. resmi yer değiştirir."),
    ("First, I water the pot. Then I fill it with soil. Finally, I plant the seed.", "Sulama kabını ilk resim sanıp bütün sırayı kaydırır.")]),
  istem="Three equal panels in a row with thin borders, showing the hands and forearms of the same 13-year-old boy in a blue jumper at a wooden garden table. Panel 1: he fills an empty clay pot with dark soil using a small shovel; no seed and no plant visible. Panel 2: he puts one brown seed into a small hole in the soil of the pot. Panel 3: he waters the same pot with a green watering can; there is still no sprout. Leave an empty white strip under each panel."),
12: X("Talimat veren cümle, öznesiz ve yalın fiille (emir kipi) başlar.", "Karttaki öteki adımlar da yalın fiille başlıyor: Boil, Put, Wait.", "3. adım 'Pour the boiling water…' olmalıdır.",
  dict(B="'He/she' öznesi varmış gibi fiile -s ekler.", C="Mastarı ('to pour') emir kipi sanır.", D="-ing ekini alan fiilin talimat verdiğini düşünür.")),
13: N("KG9", "ebru atölyesi", "konu dışı 'favourite colour' cümlesi bakar bakmaz bulunuyordu",
  "At a marbling (ebru) workshop, Selin describes the process to the visitors with the help of this card. The visitors ask her some questions.\n\n**Which question can Selin NOT answer with the card?**",
  "D", "How long does the paper take to dry?", [
    ("What do I need to put in the tray first?", "Birinci adımdaki 'thick water' bilgisini okumaz."),
    ("How long does the paper stay on the water?", "Dördüncü adımdaki on saniyeyi kuruma süresiyle karıştırır."),
    ("What can I use to make the patterns?", "Üçüncü adımdaki 'thin stick' ifadesini gözden kaçırır.")],
  "Her soru karttaki bir adımla eşlenir; karşılığı bulunmayan soru yanıtsız kalır.", "Kartta ilk malzeme, desen aracı ve kâğıdın suda kalma süresi var; kuruma süresi yok.", "Selin kuruma süresini karta bakarak söyleyemez.",
  uyaran="belge", gorsel_islev="Hangi bilginin verildiği yalnız atölye kartından görülür.",
  g=lambda y: K8.afis(y, "MARBLING IN FIVE STEPS", [(None, "1. Fill the tray with thick water."), (None, "2. Drop some paint on the water."), (None, "3. Make patterns with a thin stick."), (None, "4. Put the paper on the water for ten seconds."), (None, "5. Lift the paper and leave it to dry.")], renk="mor", kenar="kagit")),
14: X("Malzeme cümlesindeki her miktar resim altındaki bilgiyle tutmalıdır.", "2 eggs, 1 glass of milk, some flour.", "Üç malzemeyi doğru miktarla veren cümle B'dir.",
  **sec("B", "We need two eggs, a glass of milk and some flour.", [
    ("We need two eggs, two glasses of milk and some flour.", "Yumurtanın sayısını süt için de kullanır."),
    ("We need an egg, a glass of milk and some flour.", "'A glass' ifadesine bakıp yumurtayı da bir tane sanır."),
    ("We need two eggs, a glass of water and some flour.", "Bardaktaki sütü su sanır, etiketi okumaz.")])),
15: N("KG8", "soğan kabuğuyla kumaş boyama", "limonata L1 ve W1'de de var; çeldiriciler süreç bile anlatmıyordu",
  "In the art class, students describe how to colour a white cloth with onion skins. Ms. Aydın checks their descriptions with this list.\n\n**Which description has everything on Ms. Aydın's list?**",
  "C", "First, boil the onion skins for an hour. Then put the cloth in the water. Finally, wash the cloth and dry it.", [
    ("First, boil the onion skins in a pot. Then put the cloth in the water. Finally, wash the cloth and dry it.", "Sırayı ve bağlaçları denetler, süre bilgisinin olmadığını görmez."),
    ("Boil the onion skins for an hour. Put the cloth in the water and wait. Finally, wash the cloth and dry it.", "Süreyi bulur, yalnız bir sıralama sözcüğü kullanıldığını saymaz."),
    ("First, wash the cloth and dry it. Then put it in the water. Finally, boil the onion skins for an hour.", "Üç sözcüğü ve süreyi bulur, adımların sırasının bozulduğunu görmez.")],
  "Listedeki üç ölçüt birlikte aranır: doğru sıra, üç sıralama sözcüğü, bir süre bilgisi.", "C: First–Then–Finally; 'for an hour'; kaynat → kumaşı koy → yıka ve kurut.", "Üç ölçütü birden karşılayan anlatım C'dir.",
  uyaran="belge", gorsel_islev="Ölçütler yalnız öğretmenin listesindedir.",
  g=lambda y: K8.sayfa(y, "A good description", "1. The steps are in the right order.\n2. There are at least three sequence words.\n3. It tells how long one step takes.", tur="not")),
16: X("Resme uyan cümle, resimdeki yer, araç ve işle birlikte tutmalıdır.", "Dede zeytin ağacının yanında, yerde hasat sepeti var; mutfak ya da fabrika yok.", "Anlatılan iş zeytinleri toplayıp sepete koymaktır.",
  **sec("A", "We pick the olives from the trees and put them in baskets.", [
    ("We wash the olives and put them in jars with salty water.", "Zeytinin sonraki aşamasını anlatır; resimde kavanoz ve su yok."),
    ("We take the olives to the factory and make olive oil.", "Zeytinden yağ yapıldığını bilir, resmin bahçede geçtiğine bakmaz."),
    ("We plant young olive trees and water them every day.", "Ağaçları görüp dikim sanır; sepet ve olgun zeytinleri atlar.")]),
  istem="An olive grove on a hill in an Aegean village in autumn. An old man with a grey moustache, a flat cap and a brown waistcoat stands beside an olive tree and picks dark olives with his right hand; his left hand holds a branch. Two wicker baskets stand on the ground, one full of olives and one half full. Stone village houses in the far background. No jars, no factory, no water, no other people."),
17: N("KG1", "domates kurutma", "First–Then–Finally boşlukları 3 soruda tekrar ediyor",
  "Burak's family dries tomatoes in two different ways. This year Burak says, \"We cut the tomatoes, put them on a tray and add some salt. They are ready before dinner on the same day!\"\n\n**Which sentence is correct about the way that Burak describes?**",
  "C", "It is faster than the other way, but it needs electricity.", [
    ("It is slower than the other way, but it is free.", "Güneşte kurutmayı seçer; 'on the same day' ipucunu atlar."),
    ("It is faster than the other way, and it is free.", "Hızını doğru bulur, fırının elektrik istediğini görmez."),
    ("It is slower than the other way, and it needs electricity.", "Fırını doğru seçer, beş gün ile beş saati karıştırır.")],
  "Anlatımdaki süre ipucu tablodaki yönteme götürür; sonra iki yöntem iki ölçütle karşılaştırılır.", "'Same day' → fırın: 5 saat, elektrik. Güneş: 5 gün, ücretsiz.", "Fırın daha hızlıdır ama elektrik gerektirir.",
  uyaran="tablo", gorsel_islev="Yöntemlerin süresi ve gideri yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "Two ways to dry tomatoes", ["", "in the sun", "in the oven"], [["Time", "5 days", "5 hours"], ["Energy", "free (sunlight)", "electricity"], ["Place", "balcony or garden", "kitchen"]], renk="kirmizi", H=760)),
18: X("Tarifte birden çok sayı vardır; 'bake for' ifadesinden sonra pişme süresi gelir.", "Kart: 180 °C sıcaklık, 40 dakika süre, 3 yumurta.", "Kek kırk dakika pişirilir.",
  **sec("B", "forty minutes", [("fourteen minutes", "'Forty' ile 'fourteen' sayılarını karıştırır."), ("three minutes", "Yumurta sayısını pişme süresi sanır."), ("a hundred and eighty minutes", "Fırın sıcaklığı olan 180'i dakika diye okur.")])),
19: X("Her öncül, Arda'nın iletisindeki ilgili cümleyle ayrı ayrı sınanır.", "Meyveler: muz ve çilek (iki tür). 'I don't add sugar'. 'I blend it for one minute'.", "I ve III doğru; şeker eklemediği için II yanlıştır.",
  dict(A="I'i doğru bulur, son cümledeki bir dakikayı denetlemez.", B="'Sweet' sözcüğünü görüp şeker eklediğini sanır, III'ü atlar.", C="III'ü bulur, 'don't add sugar' olumsuzluğunu gözden kaçırır.")),
20: X("Başlık, malzemelerin ve işlemlerin birlikte gösterdiği ürünü adlandırır.", "Un, su, tuz ve maya; iki saat dinlenen hamur; şekil verip 220 derecede pişirme.", "Bu süreç ekmek yapımıdır.",
  **sec("A", "How to Make Bread", [("How to Make Pancakes", "Unu görüp krep sanır; krep tavada pişer ve maya istemez."), ("How to Make Yoghurt", "'Leave for two hours' ifadesini yoğurt mayalama süresi sanır."), ("How to Make Pasta", "Un, su ve tuzu makarnaya bağlar; maya ve fırını atlar.")])),
}
O = {
1: dict(karar="onar", kurgu="KG7", parts=[
  ("Describe the process in FOUR sentences. Use 'first', 'then', 'after that' and 'finally'.", "First, wash the fruit. Then, peel the bananas and oranges. After that, chop them into pieces. Finally, put them in a bowl and add honey.", 4, (2, "Dört adımı doğru sırada yazıp sıralama sözcüğü kullanmayan ya da iki adımı sözcükleriyle doğru yazan cevap 2 puan alır.")),
  ("Explain why you wash the fruit before you peel and chop it. Write one sentence.", "Because the fruit is dirty / we don't want to eat dirty fruit. (Temizlik ya da sağlıkla ilgili her gerekçe kabul edilir.)", 2, (1, "\"It is healthy\" yazıp yıkama ile bağını kurmayan cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG15", parts=[
  ("Describe the ingredients for 4 people in ONE sentence. Write the amounts.", "We need 250 grams of flour, 500 ml of milk and 2 eggs.", 3, (2, "Grafikteki un ve süt miktarlarını yazıp metindeki yumurtayı unutan cevap 2 puan alır.")),
  ("Calculate the amount of flour and the number of eggs for 8 people.", "500 grams of flour and 4 eggs (250 × 2, 2 × 2).", 2, (1, "Un ya da yumurtadan yalnız birini iki katına çıkaran cevap 1 puan alır.")),
  ("Describe how to cook the pancakes in TWO steps.", "First, mix everything in a bowl. Then, fry the mixture in a hot pan.", 2, (1, "Yalnız karıştırma ya da yalnız pişirme adımını yazan cevap 1 puan alır."))]),
3: dict(karar="yenile", kurgu="KG4", baglam_alani="yün kazak yıkama", neden="çay tarifi T12 ve L1'de de var",
  kok="Kerem's grandmother knitted a wool jumper for him. It has a care label. Kerem describes how he washed it: \"First, I put the jumper in very hot water. Then, I washed it gently with my hands. Finally, I hung it in the sun to dry.\"",
  parts=[
  ("Write Kerem's TWO mistakes. Use the label.", "He used very hot water, and he hung the jumper in the sun.", 4, (2, "İki hatadan yalnız birini yazan cevap 2 puan alır.")),
  ("Describe the correct process in THREE sentences. Use 'first', 'then' and 'finally'.", "First, put the jumper in cold water. Then, wash it gently with your hands. Finally, dry it flat in the shade.", 3, (2, "Etiketteki üç adımdan ikisini doğru yazan ya da üç adımı sıralama sözcüğü olmadan yazan cevap 2 puan alır.")),
  ("Kerem's jumper is very small now. Explain which mistake caused this problem.", "The very hot water. / Wool gets smaller in hot water.", 2, (1, "\"Because he washed it wrong\" yazıp sıcak suyu belirtmeyen cevap 1 puan alır."))],
  uyaran="belge", gorsel_islev="Doğru su sıcaklığı ve kurutma biçimi yalnız etikettedir.",
  g=lambda y: K8.tablo(y, "100% WOOL · Care label", ["", ""], [["Washing", "by hand, in cold water"], ["Drying", "flat, in the shade"], ["Ironing", "low heat"]], ilk_gen=0.32, renk="gri", H=640)),
4: dict(karar="onar", kurgu="KG17", parts=[
  ("Describe each picture in one sentence. Use the passive (is/are + V3) at least once.", "The wheat is grown in the fields. Flour is made in the mill. The bread is baked in the oven.", 6, (4, "Üç resmi doğru anlatıp edilgen yapı kullanmayan ya da yalnız iki resmi doğru anlatan cevap 4 puan alır.")),
  ("Explain why picture III can't come before picture II. Write one sentence.", "Because we need flour to make bread, and flour is made in the mill.", 3, (1, "\"Bread is the last step\" yazıp una gerek duyulduğunu belirtmeyen cevap 1 puan alır."))],
  istem="Three equal panels in a row with thin borders. Panel 1: a golden wheat field with a combine harvester cutting the wheat, no people. Panel 2: inside a stone village mill, wheat grains go into a millstone from the top and white flour falls into an open cloth sack. Panel 3: a baker in a white hat puts four round loaves of dough into a brick oven with a long wooden shovel. Leave an empty white strip under each panel. No signs on the walls."),
5: dict(karar="onar", kurgu="KG17", parts=[
  ("Choose a simple recipe. Write its name and at least THREE ingredients.", "Menemen: eggs, tomatoes, peppers, oil. (Her gerçek ve basit tarif kabul edilir.)", 2, (1, "Yemeğin adını yazıp üçten az malzeme veren cevap 1 puan alır.")),
  ("Describe how to make it in at least FIVE steps. Use sequence words.", "First, chop the peppers and tomatoes. Then, fry the peppers. After that, add the tomatoes and cook them for ten minutes. Next, break the eggs into the pan. Finally, serve it with bread.", 6, (3, "Üç ya da dört adımı doğru sırada anlatan ya da beş adımı sıralama sözcüğü olmadan yazan cevap 3 puan alır.")),
  ("Write ONE safety tip for students who will cook this recipe. Give a reason.", "Be careful with the knife because it is sharp. / Ask an adult for help because the oil is hot.", 2, (1, "Uyarı yazıp neden belirtmeyen cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
def _un(x, y, w, h):   # un paketi ve önünde un yığını
    a, b = x + w / 2, y + h / 2
    return (f'<path d="M{a-75},{b-95} L{a+75},{b-95} L{a+88},{b+105} L{a-88},{b+105} Z" fill="#E8D3AE" stroke="#3A3A3A" stroke-width="3"/>' + F.rect(a - 80, b - 125, 160, 34, "#D9BE8F", rx=6, sw=3)
            + F.rect(a - 55, b - 55, 110, 80, "#FFFFFF", rx=8, sw=2) + "".join(f'<ellipse cx="{a+s*13}" cy="{b-32+i*17}" rx="11" ry="6" transform="rotate({-s*35} {a+s*13} {b-32+i*17})" fill="#E5A93B" stroke="#3A3A3A" stroke-width="1.5"/>' for i in range(3) for s in (-1, 1))
            + f'<path d="M{a-10},{b+118} Q{a+30},{b+50} {a+75},{b+72} Q{a+120},{b+85} {a+150},{b+118} Z" fill="#FFFFFF" stroke="#3A3A3A" stroke-width="3"/>')
T[6].update(gorsel_islev="Malzemelerin gramı yalnız grafiktedir.", uyaran="grafik",
  g=lambda y: K8.cubuk(y, "Grandma's cookies · ingredients", ["flour", "butter", "sugar"], [300, 150, 100], 300, 50, y_adi="Grams", renk="turuncu", H=900))
T[14].update(gorsel_islev="Malzemelerin miktarı yalnız resimlerdedir.", uyaran="resim",
  g=lambda y: F.paneller(y, [lambda x, y, w, h: F.K.ikon("yumurta_ikili")(x + w / 2, y + h / 2, 230), lambda x, y, w, h: F.K.ikon("sut_bardak")(x + w / 2, y + h / 2, 250), _un], sutun=3, alt_yazilar=["2 eggs", "1 glass of milk", "some flour"], H=440, boy=40, arka="#F7F9FB"))
