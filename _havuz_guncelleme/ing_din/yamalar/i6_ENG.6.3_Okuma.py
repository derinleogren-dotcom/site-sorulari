# İngilizce 6 · ENG.6.3_Okuma
def R(c, ilke, veri, sonuc, **k): return dict(karar="onar", **(c if "secenekler" in c else {"celdiriciler": c}), ilke=ilke, veri=veri, sonuc=sonuc, **k)
def N(kg, alan, neden, kok, s, ilke, veri, sonuc, **k):
    if "g" not in k and not k.pop("kal", 0): k["gorsel"] = None
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, **k)
def P(kg, parts, **k): return dict(karar="onar", kurgu=kg, parts=parts, **k)
def Y(kg, alan, neden, kok, parts, **k):
    if "g" not in k and not k.pop("kal", 0): k["gorsel"] = None
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, parts=parts, **k)
BT = []
BO = []
def kisi(ad): return lambda x, y, w, h: F.K.kisi(ad, "on_duz", x + w / 2, y + h - 10, h * .84)
T = {
1: R(sec("B", "She is short and has got long curly hair.", [("She is tall and has got long curly hair.", "'I'm not very tall' cümlesindeki 'not' sözcüğünü atlar."), ("She is short and has got long straight hair.", "'Curly' ile 'straight' sözcüklerinin anlamını karıştırır."), ("She is short and has got big blue eyes.", "'Brown eyes' bilgisini okumaz, boyu doğru bulmakla yetinir.")]),
  "'What does she look like?' görünüş sorar; boy, saç ve göz bilgisi metinden okunur.", "Metin: 'not very tall', 'long curly hair', 'brown eyes'.", "Kısa boylu ve uzun kıvırcık saçlı olduğunu söyleyen B doğrudur.", kurgu="KG7"),
2: N("KG17", "elden ele geçen bilezik", "1 ile aynı metin ikinci kez kullanılmıştı",
  "Ece finds an old bracelet in a box. There is a paper with it in her sister's handwriting.\n\n**Whose bracelet is it now?**",
  sec("C", "It's her mum's.", [("It's her grandma's.", "Bileziği bayramlarda takan kişiyi bugünkü sahibi sanır."), ("It's her great-grandma's.", "Bileziği ilk alan kişiyi seçer, sonrasını okumaz."), ("It's her cousin's.", "'Borrows' sözcüğünü 'alır, sahip olur' sanır; kuzen yalnız ödünç alıyor.")]),
  "Eşyanın el değiştirme sırası izlenir; 'now' bugünkü sahibi gösterir.", "Büyük nine aldı → nineye verdi → şimdi annenin; kuzen yalnız ödünç alıyor (borrow).", "Bilezik şimdi Ece ile kardeşinin annesinindir.",
  uyaran="belge", gorsel_islev="Bileziğin öyküsü yalnız kâğıtta yazar.",
  g=lambda y: F.belge(y, "Our Family's Bracelet", "My great-grandma bought this bracelet in Mardin. She gave it to my grandma. Grandma wore it on every Eid al-Fitr. Now it is my mum's. My cousin sometimes borrows it for weddings, but she always brings it back.", boy=38)),
3: R(sec("A", "Staying healthy", [("Cooking healthy food", "Yalnız 4. maddeyi okuyup yemeği ana konu sanır."), ("Brushing your teeth", "Yalnız ilk maddeyi afişin konusu sanır."), ("Sleeping well", "Bir ayrıntıyı (3. madde) bütün afişe yayar.")]),
  "Ana konu, bütün maddeleri kapsayan düşüncedir; tek madde ayrıntıdır.", "Diş, el temizliği, uyku, beslenme ve spor maddelerinin ortak yanı sağlıktır; başlık da 'Healthy Body' diyor.", "Afişin konusu sağlıklı kalmaktır.", kurgu="KG3"),
4: N("KG8", "basketbol takımı tanıtımı", "3 ile aynı sağlık kartı; soru tek sayı okumaktı",
  "The coach reads about his three players in the school magazine. He needs the fastest player for the running game and the tallest player for the jumping game.\n\n**Which players should the coach choose?**",
  sec("B", "running: Mert – jumping: Deniz", [("running: Arda – jumping: Mert", "'Faster than Arda' ifadesinde hızlı olanın Arda olduğunu sanır."), ("running: Deniz – jumping: Mert", "İki oyuncuyu doğru bulur ama oyunlarını yer değiştirir."), ("running: Mert – jumping: Arda", "'Taller than Mert' bilgisini yeterli sayar; en uzun oyuncu Deniz'dir.")]),
  "'The tallest' ve karşılaştırma cümleleri birleştirilerek her özellikte birinci bulunur.", "Deniz en uzun. Arda, Deniz'den hızlı; Mert, Arda'dan hızlı → en hızlı Mert.", "Koşu için Mert, sıçrama için Deniz seçilir.",
  uyaran="belge", gorsel_islev="Oyuncuların karşılaştırmaları yalnız dergi sayfasındadır.",
  g=lambda y: K8.sayfa(y, "Our Basketball Team", "Deniz has got very long legs. He is the tallest player in the team. Arda is taller than Mert, and he is faster than Deniz. Mert is the shortest player, but he is faster than Arda.", tur="dergi")),
5: R({"A": "Önlük renklerini karıştırıp yeşil önlüğü doktora verir.", "B": "'Moustache' bilgisine bakar; 2. kişinin önlüğü yoktur.", "C": "A kişisini doğru bulur, B için 'white coat' ayrıntısını kontrol etmez."},
  "Her tarifteki giysi ayrıntısı bir resimle eşlenir.", "A: bıyık ve yeşil önlük → 3. B: beyaz önlük, hastalara yardım → 1.", "Doğru eşleşme A – 3, B – 1'dir.", kurgu="KG7"),
6: R({"A": "En uzun sütunu seçer; bu 'kind' özelliğidir.", "B": "'Second' sözcüğünü 'clever' için okur; ikinci olan 'funny'dir.", "C": "'Fewer than' yönünü ters çevirir; 'honest' daha çok oy almıştır."},
  "'Most', 'second' ve 'fewer than' sözcükleri sütunların sırasını verir.", "kind I, funny II; clever sayısı honest'tan az → honest III, clever IV.", "'Clever' özelliğini IV. sütun gösterir.", kurgu="KG15"),
7: R(sec("B", "The writer's clothes", [("The writer's furniture", "'Wardrobe' sözcüğünü mobilya konusu sanır; başlık içindekileri soruyor."), ("The writer's school bag", "'What's in my …' kalıbını okul çantasıyla tamamlar."), ("The writer's hobbies", "Renkli giysileri bir uğraş olarak yorumlar.")]),
  "Başlık ve resim, okumadan önce konuyu tahmin ettirir.", "'Wardrobe' gardırop demektir; resimde elbise, kazak, mont ve etek var.", "Yazı büyük olasılıkla yazarın giysileri hakkındadır.", kurgu="KG3",
  istem="A big open wooden wardrobe in a child's bedroom, seen from the front. Inside on hangers from left to right: a pink dress with white dots, an orange jumper, a red winter coat and a green skirt. Two folded T-shirts on the shelf and one pair of red trainers on the floor of the wardrobe. No people, no other furniture, no books or toys."),
8: R(sec("C", "Yusuf has got a stomachache.", [("Yusuf is at home this morning.", "'I can't come to school' cümlesinden evde olduğunu çıkaramaz."), ("Yusuf's head hurts today.", "'Headache' ile 'head hurts' ifadelerinin aynı anlamda olduğunu bilmez."), ("Yusuf has got a cold.", "Mesajdaki 'I've got a cold' cümlesini gözden kaçırır.")]),
  "Metne uymayan cümle, mesajda geçmeyen ya da onunla çelişen bilgiyi taşır.", "Mesaj: okula gelemiyor, soğuk algınlığı, burun akması, baş ağrısı.", "Karın ağrısından söz edilmediği için C yanlıştır.", kurgu="KG7"),
9: R(sec("D", "Because she is generous and helpful.", [("Because she is tall and has got blue eyes.", "Görünüş bilgisini sevme nedeni sanır; 'because' sözcüğünü izlemez."), ("Because she lives in a beautiful city.", "'She lives in Izmir' cümlesini neden gibi yorumlar."), ("Because she is visiting them this week.", "Mektubun yazılma nedenini sevme nedeniyle karıştırır.")]),
  "Neden, 'because' sözcüğünden sonra verilir.", "'I like her because she is generous and helpful. She always shares her books with me.'", "Ayşe kuzenini cömert ve yardımsever olduğu için seviyor.", kurgu="KG18"),
10: R(sec("D", "She sounds kind! My brother is generous too; he shares his toys.", [("Izmir is a big city. How do you go there from your village?", "E-postadaki bir ayrıntıya takılır, kuzenin kişiliğine değinmez."), ("Your cousin lives in Izmir, and she always shares her books.", "Okuduğunu yineler; kendi yaşamından bir şey eklemez."), ("My brother has got a new bike, and he rides it every day.", "Kendi yaşamından söz eder ama e-postayla bağ kurmaz.")]),
  "İyi bir yanıt hem okunana tepki verir hem kendi yaşamıyla bağ kurar.", "Ayşe'nin nedeni: kuzeni cömert ve kitaplarını paylaşıyor.", "'She sounds kind!' tepki, 'My brother is generous too' bağdır; D uygundur.", kurgu="KG8",
  kok="Ece has just read Ayşe's e-mail about her generous cousin, who always shares her books. Ms Kaya says: \"In your reply, react to your friend's idea and add an example from your own life.\"\n\n**Which reply follows Ms Kaya's advice?**"),
11: R({"B": "Kerem'in satırını kontrol etmeden işaretler; kısa ve siyah bilgisi metinle aynıdır.", "C": "'Long' bilgisini Yusuf'la karıştırır; Ece'nin saçı metinde de uzundur.", "D": "'Black' rengini Ece'nin rengiyle karşılaştırır; satır metinle aynıdır."},
  "Her satır, metindeki aynı kişiye ait cümleyle karşılaştırılır.", "Metin: 'Yusuf has got short brown hair.' Tablo: Yusuf – long – brown.", "Uzunluk bilgisi yanlış olan satır Yusuf'un satırıdır.", kurgu="KG4"),
12: N("KG9", "dergi içindekiler sayfası", "Şıklar A, B, C tabela harfleriyle karışıyordu; soru tek sözcükle çözülüyordu",
  "Ece's family has just moved to a new town. Ece hasn't got any friends there, and she finds it hard to talk to new people. She looks quickly at the contents page of a magazine.\n\n**Which page should Ece read first?**",
  sec("C", "page 14", [("page 4", "'Tidy' sözcüğünü olumlu bulup seçer; yazı oda düzeni hakkındadır."), ("page 9", "Taşınma bilgisine bakıp yeni ayakkabı gerektiğini düşünür."), ("page 20", "'Friend' sözcüğünü görür; yazı arkadaşa takı yapmayı anlatır.")]),
  "Hızlı okumada başlıklar okurun gereksinimiyle karşılaştırılır.", "Ece'nin sorunu yeni insanlarla konuşamamak, yani çekingenlik (shy).", "'Shy? Ten Easy Ways to Start Talking' yazısı 14. sayfadadır.",
  uyaran="belge", gorsel_islev="Yazı başlıkları ve sayfa numaraları yalnız içindekiler sayfasındadır.",
  g=lambda y: F.tablo(y, "YOUNG LIFE · Contents", ["Page", "Title"], [["4", "Tidy Room, Tidy Head"], ["9", "New Trainers for Big Feet"], ["14", "Shy? Ten Easy Ways to Start Talking"], ["20", "Make a Bracelet for Your Best Friend"]], boy=38, ilk_gen=260, renk="#C9503F")),
13: R(sec("C", "an airport", [("grey hair", "Bir ninenin görünüşünü anlatan ifadeyi konu dışı sanır."), ("a necklace", "Takının bir kişi betimlemesinde geçebileceğini düşünmez."), ("patient", "'Patient' sözcüğünü 'hasta' diye anlar; burada sabırlı demektir.")]),
  "Başlık, metinde görünüş, eşya ve kişilik sözcükleri geçeceğini gösterir.", "grey hair görünüş, a necklace takı, patient kişiliktir; an airport bir yerdir.", "Metinde geçmesi en az beklenen söz 'an airport'tur.", kurgu="KG9"),
14: R({"B": "'Taller' ile 'shorter' bilgilerini iki kız arasında yer değiştirir.", "C": "Uğraşları ters eşler; resim yapmayı seven Elif'tir.", "D": "'Best friends' sözünden her yönleriyle aynı olduklarını çıkarır."},
  "'Both' ortak özelliği, 'but' farkı gösterir.", "İkisi de dürüst ve nazik; Defne sporcu, Elif resim yapmayı seviyor.", "Ortak özelliği ve farkı doğru veren cümle A'dır.", kurgu="KG2"),
15: R(sec("D", "We should be polite to everybody.", [("We should change our friends often.", "'His friends leave him' olayını kitabın verdiği öğüt sanır."), ("Rude people never have a problem.", "Olayların sonucunu ters okur; Tom arkadaşlarını kaybediyor."), ("Magic books are the best books.", "Kitabın adındaki 'Magic' sözcüğüne takılır.")]),
  "Görüş, 'I think …' ile başlayan satırda aranır ve başka sözcüklerle söylenebilir.", "Kartta: 'I think we should always be polite to others.'", "Kerem'in görüşü herkese kibar davranmamız gerektiğidir.", kurgu="KG7"),
16: N("KG15", "internet mağazası beden rehberi", "İki fiyatı toplama işi; okuma değil hesap ölçüyordu",
  "Elif is 150 cm tall. She wants to order a jumper from an online shop. She reads the size guide and the note under it.\n\n**Which size should Elif order?**",
  sec("A", "S", [("M", "Boyunu tabloda doğru bulur, alttaki notu okumaz."), ("L", "Nottaki 'smaller' sözcüğünü 'daha büyük' diye anlar."), ("XL", "'This jumper is very big' cümlesini en büyük beden diye yorumlar.")]),
  "Tablodan bulunan beden, nottaki uyarıya göre değiştirilir.", "150 cm → M. Not: 'Choose one size smaller.' → M'den bir küçük S.", "Elif S beden istemelidir.",
  uyaran="tablo", gorsel_islev="Beden aralıkları ve uyarı notu yalnız rehberdedir.",
  g=lambda y: F.tablo(y, "Size Guide · Woolly Jumper", ["Size", "Your height"], [["S", "139 – 146 cm"], ["M", "147 – 154 cm"], ["L", "155 – 162 cm"], ["XL", "163 – 170 cm"]], boy=38, renk="#3E8E7E", not_="This jumper is very big. Choose one size smaller than your usual size.")),
17: R({"A": "Nottaki hiçbir giysiyi havayla ilişkilendirmez; eldiven sıcakta giyilmez.", "C": "Şemsiyeyi rüzgâr için sanır, 'gloves' sözcüğünü atlar.", "D": "Botu yürüyüş için düşünür; kuru havada şemsiye gerekmez."},
  "Giysi ve eşyalar, havanın nasıl olduğunu gösteren ipuçlarıdır.", "umbrella yağmuru, boots ıslak yeri, gloves soğuğu gösterir.", "Hava büyük olasılıkla yağmurlu ve soğuktur.", kurgu="KG3"),
18: R(sec("A", "Appearance can be different from personality.", [("People with serious faces are never funny.", "Yazının tersini söyler; ciddi görünen arkadaş çok komik çıkıyor."), ("A good book has got a beautiful cover.", "Atasözünü gerçek anlamıyla, kitap kapağı hakkında sanır."), ("It is easy to be the funniest girl in class.", "'The funniest girl' ayrıntısını ana düşünce sanır.")]),
  "Başlıktaki deyim, insanı dış görünüşüne göre yargılamamayı anlatır.", "'looked serious' görünüş, 'the funniest girl' kişiliktir; 'but' ikisinin farklı olduğunu gösterir.", "Ana düşünce, görünüşün kişilikten farklı olabileceğidir.", kurgu="KG7"),
19: R(sec("D", "Try to look friendlier to new people.", [("Stop reading blogs about shy people.", "Yorumu yazının beğenilmediği biçiminde anlar."), ("Wait for other people to speak first.", "'Say hello first' ifadesinde ilk konuşacak kişiyi ters çevirir."), ("Ask people why they are unfriendly.", "'Unfriendly' sözcüğünü başkaları için söylenmiş sanır.")]),
  "Okur, okuduğundan kendisi için bir karar çıkarır; bu karar 'Now I'll …' ile başlar.", "'I'll smile more and say hello first.' Gülümsemek ve selam vermek kişiyi daha cana yakın gösterir.", "Okur daha cana yakın görünmeye çalışacaktır.", kurgu="KG7"),
20: N("KG8", "eski sınıf fotoğrafı", "Şıklar resim harfleriyle karışıyordu; iki resim arasındaki tek farkla çözülüyordu",
  "Ece finds an old class photo on her uncle's blog. Under the photo, he writes: <i>\"Can you find me? I haven't got glasses, and my T-shirt isn't blue. The boy with the striped T-shirt is my best friend, not me!\"</i>\n\n**Which boy is Ece's uncle?**",
  sec("B", "Boy 2", [("Boy 1", "'Striped' sözcüğünü okur, bu çocuğun arkadaşı olduğunu atlar."), ("Boy 3", "'Glasses' cümlesindeki 'haven't got' olumsuzluğunu kaçırır."), ("Boy 4", "Mavi tişörtü görür, 'isn't blue' ifadesini ters anlar.")]),
  "Metindeki her olumsuz ipucu bir çocuğu eler.", "Gözlüklü: 3. Mavi tişörtlü: 4. Çizgili tişörtlü: 1, dayının arkadaşı.", "Geriye kalan 2 numaralı çocuk dayıdır.",
  uyaran="resim", gorsel_islev="Çocukların görünüşü yalnız fotoğraftadır.",
  g=lambda y: F.paneller(y, [kisi("emre"), kisi("ali"), kisi("can"), kisi("kerem")], sutun=4, etiketler=["1", "2", "3", "4"], H=640)),
}
O = {
1: P("KG18", [
  ("Write two things about his appearance.", "He has got white hair. He has got a short beard. / He wears glasses.", 4, (2, "Doğru yazılan her görünüş bilgisi 2 puandır.")),
  ("Write two adjectives about his personality.", "patient, wise", 2, (1, "Doğru yazılan her kişilik sıfatı 1 puandır.")),
  ("Kerem forgot to give an example for \"patient\". Write one sentence that he can add.", "He listens to all my questions. / He never gets angry when I am late.", 3, (1, "\"He is very patient\" gibi yalnız sıfatı yineleyen cevap 1 puan alır."))]),
2: P("KG8", [
  ("Write the cheapest thing and its price.", "The socks. They are 50 TL.", 2, (1, "Yalnız ürünü ya da yalnız fiyatı yazan cevap 1 puan alır.")),
  ("Defne needs two things for school. Write which two things she can buy with 300 TL. Explain with the prices.", "She can buy the jeans and the socks because 250 + 50 = 300 TL.", 4, (2, "Doğru iki ürünü yazıp fiyatlarla açıklamayan cevap 2 puan alır."))]),
3: Y("KG8", "okul kulübü başvuru yazıları", "Öğretmenin tahtaya yazdığı iki betimlemeyi tabloya aktarma işi 11 ile aynı",
  "The school garden club needs one new member. The work is slow: the students water the plants every day and wait for weeks to see a flower. Two students write to the club:\n\nBora: <i>\"I'm very active and funny. I like quick games. I get bored when I wait.\"</i>\nNaz: <i>\"I'm quiet and organised. I never forget my jobs. I've got a cactus, and I take care of it every week.\"</i>",
  [("Write two adjectives for Bora and two adjectives for Naz from their texts.", "Bora: active, funny. Naz: quiet, organised.", 4, (2, "Doğru yazılan her sıfat 1 puandır; bir öğrencinin iki sıfatını yazan cevap 2 puan alır.")),
   ("Choose the better member for the garden club. Give two reasons from the texts.", "Naz, because she never forgets her jobs and she takes care of her cactus every week.", 4, (2, "Naz'ı seçip metinden yalnız bir gerekçe gösteren cevap 2 puan alır."))]),
4: P("KG17", [
  ("Write how the friend looked on the first day and what she is really like.", "She looked serious, but she is funny.", 2, (1, "Yalnız ilk izlenimi ya da yalnız gerçek kişiliği yazan cevap 1 puan alır.")),
  ("Explain what helped Ayşe to learn about her friend's real personality.", "They worked together, and her friend told funny stories.", 3, (1, "\"Time\" ya da \"school\" gibi metindeki olayı göstermeyen cevap 1 puan alır.")),
  ("Write about a person who surprised you. Use \"looked\" and \"but\" (2 sentences).", "My neighbour looked strict, but he is very kind. He helps everyone in our building.", 4, (2, "Kişinin yalnız görünüşünü ya da yalnız kişiliğini anlatan cevap 2 puan alır."))]),
5: P("KG9", [
  ("Write three words that you expect to read.", "jeans, trainers, colourful (Giysi, renk ya da görünüşle ilgili her sözcük kabul edilir.)", 3, (2, "Konuya uygun her sözcük 1 puandır; iki uygun sözcük yazan cevap 2 puan alır.")),
  ("The text starts with this sentence: \"I never wear my favourite jacket in the rain.\" Guess why. Write one reason.", "Because it is very old and special. / Because he doesn't want it to get wet.", 3, (1, "\"Because of the rain\" yazıp ceketle ilgisini açıklamayan cevap 1 puan alır."))]),
}
