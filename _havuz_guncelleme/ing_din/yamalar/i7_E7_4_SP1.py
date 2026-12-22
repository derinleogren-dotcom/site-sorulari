# İngilizce 7 · E7.4.SP1
def R(cd=None, s=None, **k): return dict(karar="onar", **(s or ({"celdiriciler": cd} if cd else {})), **k)
def N(kg, alan, neden, kok, s, ilke, veri, sonuc, **k): return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, **k)
BT = []
BO = []
def _hayvanat(yol):
    pr = F.K.parca
    svg = [F.K.arka("ap_park", 1600, 1000), pr("aslan", 1230, 930, yukseklik=370)]
    svg += [F.rect(960 + k * 48, 520, 14, 440, "#6B7280", sw=2) for k in range(14)] + [F.rect(940, y, 660, 20, "#6B7280", sw=2) for y in (560, 900)]
    svg += [F.rect(822, 380, 18, 580, "#7A4E2B", sw=2.5), F.circle(831, 300, 118, "#FFFFFF", sw=3), F.K.ikon("sandvic")(831, 300, 125),
            '<circle cx="831" cy="300" r="106" fill="none" stroke="#D64541" stroke-width="22"/><path d="M757,226 L905,374" stroke="#D64541" stroke-width="20"/>']
    svg += [pr("baba_yan_gosteren", 190, 965, yukseklik=690), pr("ali_yan_gosteren", 560, 965, yukseklik=500), F.K.ikon("sandvic")(691, 548, 92)]
    F.ciz(yol, 1000, svg, F.Yazi())


T = {
1: R(s=sec("C", "You shouldn't feed the animals.", [("You should feed the lion now.", "Çocuğun yapmak istediği işi öneri sanır; tabeladaki yasak işaretini okumaz."), ("You shouldn't take photos here.", "Yasak işaretini doğru görür ama fotoğrafla ilgili sanır; işarette yiyecek vardır."), ("You should eat your lunch later.", "Sandviçi görüp öğle yemeğini düşünür; sorun yemeğin saati değil aslana verilmesidir.")]), kurgu="KG15",
  ilke="Yapılmaması gereken bir davranış için 'You shouldn't…' ile öneri verilir.", veri="Tabelada yiyecek vermek yasak işareti var; Ali sandviçle aslana yürüyor.", sonuc="Babası hayvanları beslememesini söyler.",
  gorsel_islev="Yasak işareti yalnız tabeladadır.", g=_hayvanat, gorsel_kaynak=None),
2: R({"B": "'Zoo' sözcüğünü görüp seçer; cümle geçmiş bir geziyi anlatır, öneri değildir.", "C": "'Giraffes' sözcüğünü eşler; bu bir beğeni sorusudur, öneri değildir.", "D": "Zürafa hakkında bilgi verir; hafta sonu için bir öneri sunmaz."}, kurgu="KG15"),
3: N("KG8", "grup sohbetinde hafta sonu planı", "9 ile aynı 'hangi cümle öneridir' işi",
  "Three friends want to see some animals together at the weekend. Defne reads all the messages and makes a suggestion.\n\n**Which suggestion is good for everybody?**",
  sec("B", "Let's visit the free Butterfly House on Sunday afternoon.", [("Let's take a long walk in the forest on Saturday morning.", "Parasız olduğu için seçer; cumartesi yağmur yağacağını atlar."), ("Let's go to the free Bird Park on Sunday morning.", "Ücretsiz etkinliği bulur, Ali'nin pazar sabahı maçı olduğunu atlar."), ("Let's buy tickets for the big zoo on Sunday afternoon.", "Gün ve saati doğru bulur, Can'ın parasının olmadığını hesaba katmaz.")]),
  "Uygun öneri üç arkadaşın yazdığı üç koşulu birlikte sağlamalıdır.", "Cumartesi yağmur var; Ali'nin pazar sabahı maçı var; Can'ın parası yok. Kalan: pazar öğleden sonra, ücretsiz.", "Herkese uyan öneri pazar öğleden sonra ücretsiz Kelebek Evi'dir.",
  uyaran="belge", gorsel_islev="Üç arkadaşın koşulları yalnız sohbet ekranındadır.",
  g=lambda y: K8.telefon(y, "Weekend plan", [("sol", "It will rain all day on Saturday!", "18:02", "Elif"), ("sol", "I've got a match on Sunday morning. I'm free after lunch.", "18:05", "Ali"), ("sol", "I haven't got any money this week. Sorry!", "18:07", "Can")], grup=True, baslik_alt="Elif, Ali, Can, Defne")),
4: R(s=sec("D", "We should stop people from cutting down forests.", [("We should plant bamboo in the forests of Asia.", "Kaplanı pandayla karıştırır; afişte besin sorunu yoktur."), ("We should keep all the wild tigers in city zoos.", "Kaplanları korumayı düşünür ama afişteki orman ve avlanma sorununu çözmez."), ("We should count the tigers in the world again.", "4500 sayısını sorun sanır; yeniden saymak kaplanları korumaz.")]), kurgu="KG17",
  sonuc="Ormanların kesilmesini durdurmak afişteki soruna çözüm getirir."),
5: R({"A": "I'i doğru bulur, III'ün 'Quiet zone' kuralına ters olduğunu görmez.", "C": "'Take your rubbish home' ile II'yi eşler, gürültü önerisini de uygun sayar.", "D": "Son iki öncülü seçer; hayvanlar uyurken gürültü yapmak uygun değildir."}, kurgu="KG15"),
6: R({"A": "Cumartesi öğleden sonraki 'free' yazısını pazar için okur.", "C": "Öneriyi beğendiği için kabul eder; ajandadaki pazar gününe bakmaz.", "D": "Cumartesi 10.00'daki piyano dersinin saatini buluşma saati sanır."}, kurgu="KG15"),
7: N("KG15", "yerde yavru kuş", "19 ile aynı 'kısa yanıtı tamamla' işi",
  "Ece finds a baby bird under a tree in her garden. It isn't hurt, and it has got feathers. Her cat is watching from the window. Ece's brother opens a page on the internet and reads the advice.\n\n**What should her brother suggest?**",
  sec("A", "Let's leave the bird here and keep the cat inside.", [("Let's take the bird to the animal doctor quickly.", "Yaralı kuşlar için olan satırı okur; Ece'nin kuşu yaralı değildir."), ("Let's put the bird back into its nest in the tree.", "Tüyü olmayan yavruların satırını okur; bu kuşun tüyleri vardır."), ("Let's take the bird home and give it some milk.", "Yardım etmek ister ama sayfada olmayan, kuşa uygun olmayan bir iş ekler.")]),
  "Kuşun iki özelliği (yaralı mı, tüyü var mı) sayfada aynı satırda bulunur.", "Yaralı değil + tüyleri var → 3. satır: 'Leave it there. Keep your pets away.'", "Kuşu bırakıp kediyi içeride tutmak gerekir.",
  uyaran="tablo", gorsel_islev="Hangi durumda ne yapılacağı yalnız sayfadaki tablodadır.",
  g=lambda y: K8.tablo(y, "Did you find a baby bird?", ["Is it hurt?", "Has it got feathers?", "What should you do?"], [["Yes", "–", "Take it to an animal doctor."], ["No", "No", "Put it back into its nest."], ["No", "Yes", "Leave it there. Keep your pets away."]], ilk_gen=0.2, renk="yesil", H=780)),
8: R({"B": "'Noon' sözcüğünü 'gece' sanır; baykuşlar gündüz uyur.", "C": "Hem yeri hem zamanı yanlış okur; yürüyüş Pine Forest'ta ve gecedir.", "D": "'Sleep in the day' bilgisinden baykuş aranmaması gerektiğini çıkarır."}, kurgu="KG15"),
9: N("KG1", "doğa kulübü oylaması", "3 ile aynı 'hangisi öneri değildir' işi",
  "The students in the nature club voted for four ideas. Ms. Aydın says: <i>\"I can say yes to an idea with ten or more votes, but we have only got 500 liras.\"</i>\n\n**What will Ms. Aydın suggest?**",
  sec("D", "Let's plant flowers for the bees.", [("Let's adopt a snow leopard online.", "En çok oy alan fikri seçer, fiyatının 500 lirayı geçtiğine bakmaz."), ("Let's make houses for the birds.", "En ucuz fikri seçer, oyunun ondan az olduğunu atlar."), ("Let's visit the new zoo together.", "Oy koşulunu sağlar ama 1500 lira paralarına yetmez.")]),
  "Fikir iki ölçütü birlikte sağlamalıdır: en az 10 oy ve en çok 500 lira.", "Leopar 14 oy, 900 lira; kuş evi 9 oy, 300 lira; hayvanat bahçesi 12 oy, 1500 lira; çiçek 11 oy, 400 lira.", "İki koşulu da sağlayan fikir arılar için çiçek dikmektir.",
  uyaran="tablo", gorsel_islev="Fikirlerin oyları ve fiyatları yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "NATURE CLUB · Our ideas", ["Idea", "Votes", "Price"], [["adopt a snow leopard online", "14", "900 liras"], ["make bird houses", "9", "300 liras"], ["visit the new zoo", "12", "1500 liras"], ["plant flowers for bees", "11", "400 liras"]], ilk_gen=0.46, renk="mor", H=800)),
10: R(s=sec("D", "We should put this rubbish in the bin.", [("We should have our picnic near the bin.", "Çöp kutusunu ve otları görüp piknik yeri önerir; yerdeki çöp kalır."), ("We shouldn't bring a bin to the forest.", "Sorunun kutudan kaynaklandığını sanır; kutu çözümün parçasıdır."), ("We shouldn't walk on the green grass.", "Otla ilgili başka bir kural düşünür; resimdeki sorun çöptür.")]), kurgu="KG17",
  ilke="Öneri, resimde görülen soruna çözüm getirmelidir.", veri="Yerde paket ve kutu var, çöp kutusu hemen yanda duruyor.", sonuc="Çöpleri kutuya atmayı öneren cümle uygundur."),
11: N("KG17", "karlı günde balkon", "12 ile aynı dil bilgisi boşluğu",
  "It is snowing, and everything is white. Elif looks out of the window and says to her family: <i>\"There are some small birds on our balcony. They are looking for food under the snow, but they can't find any.\"</i>\n\n**Which suggestion will help the birds?**",
  sec("B", "Why don't we put some seeds on the balcony?", [("Why don't we close the curtains tonight?", "Kuşları soğuktan korumayı düşünür; perde kapatmak yiyecek sağlamaz."), ("Why don't we take a photo of the birds?", "Kuşlarla ilgili hoş bir öneri seçer ama yiyecek sorununu çözmez."), ("Why don't we wait for the birds in spring?", "Kuşların ilkbaharda geleceğini düşünür; kuşlar şu anda açtır.")]),
  "İyi bir öneri söylenen soruna doğrudan çözüm verir.", "Sorun: 'They are looking for food … they can't find any.' Çözüm: balkona tohum koymak.", "Kuşlara yardım eden öneri balkona tohum koymaktır.",
  uyaran="metin"),
12: N("KG15", "maymunların olduğu otel", "11 ile aynı dil bilgisi sorusu (how about + -ing)",
  "The Kaya family is on holiday in a hotel near a forest in India. There is a bowl of fruit on their balcony table, and the window is open. Then Mr. Kaya sees a notice on the door.\n\n**What should Mr. Kaya suggest?**",
  sec("A", "Let's take the fruit inside and close the window.", [("Let's leave some fruit on the table for the monkeys.", "Maymunlara iyi davranmak ister; notta yiyecek bırakılmaması yazar."), ("Let's put the fruit in our bags on the balcony.", "Meyveyi saklamayı düşünür; maymunlar çantaları da açar."), ("Let's close the window and stay on the balcony.", "Pencere bilgisini kullanır ama meyve balkonda kalır.")]),
  "Uygun öneri nottaki iki uyarıyı da karşılamalıdır.", "Notta: balkonda yiyecek bırakma; maymunlar çantaları ve pencereleri açar. Masada meyve var, pencere açık.", "Meyveyi içeri alıp pencereyi kapatmak iki sorunu da çözer.",
  uyaran="belge", gorsel_islev="Maymunların ne yaptığı ve otelin uyarıları yalnız nottadır.",
  g=lambda y: F.afis(y, "MONKEYS!", ["Monkeys visit our balconies every morning.", "They love fruit. Don't leave food outside.", "They can open bags and windows."], renk="#B4642D", boy=42, alt="Green Forest Hotel")),
13: R({"A": "İlk belgeseli seçer; pandalar hızlı hayvan değildir.", "B": "Buzda kaymayı hız sanır; penguenler karada yavaş yürür.", "D": "Listedeki son programı seçer; çiftlik hayvanları isteğe uymaz."}, kurgu="KG8"),
14: R(s=sec("A", "You can make posters about wild animals for your school.", [("You can buy a farm for wild animals near your town.", "Hayvanlara yer açmayı düşünür; Kerem'in fazla parası yoktur."), ("You can work at a zoo in the evenings after school.", "İşe girmeyi önerir; Kerem yalnız on iki yaşındadır."), ("You can travel to Africa and help the rangers there.", "Yardım etme isteğine bakar; yaş ve para koşulunu atlar.")]), kurgu="KG8",
  ilke="Öneri, mektubu yazanın bütün koşullarına uymalıdır.", veri="Kerem'in çok parası yok ve on iki yaşında; afiş hazırlamak ucuzdur ve okulda yapılır.", sonuc="İki koşula da uyan öneri afiş hazırlamaktır."),
15: N("KG4", "ayı güvenliği afişi", "1 ile aynı 'baba, çocuk, aslan kafesi' sahnesi",
  "Kerem is making a poster for people who walk in the mountains. He writes four suggestions, and he adds a reason to each one. His teacher says, \"One suggestion doesn't match its reason.\"\n\n**Which suggestion should Kerem change?**",
  sec("C", "number 3", [("number 1", "Ses çıkarmanın ayıyı çağıracağını düşünür; gerekçeye göre ayı uzaklaşır."), ("number 2", "Arabaya yiyecek koymayı garip bulur; koku gerekçesi öneriyi destekler."), ("number 4", "Kaçmayı güvenli sanır; ayılar daha hızlı olduğu için öneri doğrudur.")]),
  "Her önerinin gerekçesi o davranışın neden yararlı olduğunu açıklamalıdır.", "3: 'Walk at night' – 'Bears are active at night.' Bu gerekçe gece yürümemek için geçerlidir.", "Kerem 3. öneriyi 'Don't walk at night' diye değiştirmelidir.",
  uyaran="belge", gorsel_islev="Öneriler ve gerekçeleri yalnız afiştedir.",
  g=lambda y: K8.tablo(y, "SAFE WALKS IN BEAR COUNTRY", ["", "Suggestion", "Reason"], [["1", "Talk or sing when you walk.", "Bears hear you and go away."], ["2", "Put your food in the car.", "Bears can smell food."], ["3", "Walk at night.", "Bears are active at night."], ["4", "Don't run away from a bear.", "Bears can run faster than you."]], ilk_gen=0.08, renk="turuncu", H=800)),
16: R(s=sec("C", "because people kill elephants for them", [("because elephants are grey and very big", "Fil hakkında doğru bir bilgi seçer; bu bilgi satın almama nedeni değildir."), ("because tusks are very cheap today", "Fiyatla ilgili bir neden düşünür; bilgi kâğıdında fiyat yoktur."), ("because elephants can grow new tusks", "Dişlerin yeniden çıktığını sanır; bu, almamak için bir neden olmaz.")]), kurgu="KG18"),
17: R({"A": "Satırları yazıldığı gibi bırakır; 'That's a good idea' bir öneriden sonra gelmelidir.", "B": "Film adını kabul cümlesinden önce koyar; 'Which one?' sorusu cevapsız kalır.", "C": "Film adını genel öneriden önce söyletir; konuşma doğal başlamaz."}, kurgu="KG17",
  ilke="Konuşma genel öneri, kabul ve soru, ayrıntı, saat sırasıyla ilerler.", veri="2 (Let's watch a film) → 1 (Which one?) → 4 (The Lion King) → 3 (at eight).", sonuc="Doğru sıra 2 – 1 – 4 – 3'tür."),
18: R(s=sec("B", "Let's collect money for the rangers.", [("Let's keep a baby elephant at school.", "Fillere yardım etmeyi yanlış düşünür; kart fillerin evcil olmadığını söyler."), ("Let's send toys to the elephants.", "Hediye vermeyi yardım sanır; grubun ihtiyacı para ve sudur."), ("Let's ride elephants on our trip.", "Fillerle vakit geçirmeyi yardım sanır; kart onların yaban hayvanı olduğunu yazar.")]), kurgu="KG15"),
19: N("KG3", "kamp yasağı tabelası", "7 ile aynı 'kısa yanıtı tamamla' işi",
  "It is 20 May. Zeynep and Emre are at the gate of a forest with their families.\n\nZeynep: Why don't we put our tents here tonight?\nEmre: Did you read the sign at the gate?\n\n**What does Emre mean?**",
  sec("D", "We shouldn't camp here tonight.", [("We should come back in June.", "Yasağın hazirana kadar sürdüğünü görür, 30 Haziran'ı başlangıç sanır."), ("We should stay near the baby deer.", "Tabeladaki yavru geyikleri görmeye davet sanır; tabela uzak durmayı ister."), ("We shouldn't walk in the forest.", "'No camping' uyarısını yürüyüş yasağı diye okur; yollar açıktır.")]),
  "Emre soru sorarak tabeladaki kuralı hatırlatıyor; 20 Mayıs yasak tarihlerinin içindedir.", "Tabela: 'No camping: 1 May – 30 June'; geyiklerin yavruları var; yürüyüş yolları açık.", "Emre bu gece burada kamp yapılmaması gerektiğini söylemek istiyor.",
  uyaran="belge", gorsel_islev="Yasağın tarihi ve nedeni yalnız tabeladadır.",
  g=lambda y: F.afis(y, "PINE FOREST", [("No camping", "1 May – 30 June"), ("Why?", "The deer have got babies. They need a quiet place."), ("Paths", "open every day, 8 a.m. – 7 p.m.")], renk="#3F6B3A", boy=40)),
20: R({"A": "İkinci en yüksek sütunu seçer; akvaryum 9 oy almıştır.", "B": "Grafikte üçüncü sıradaki yeri seçer; 5 oyu vardır.", "D": "'Most' ile 'least' sözcüklerini karıştırır; müze 2 oy almıştır."}, kurgu="KG15",
  ilke="'The most popular' en çok oyu alan demektir; grafikte en yüksek sütundur.", veri="Safari parkı 14, akvaryum 9, kuş cenneti 5, müze 2 oy.", sonuc="Mr Kaya safari parkına gitmeyi öneriyor."),
}
O = {
1: dict(karar="onar", kurgu="KG17", parts=[
  ("Write a suggestion for the boy in Situation a. Use \"should\" or \"shouldn't\".", "You shouldn't throw food to the monkeys.", 3, (1, "Uygun öneriyi \"should / shouldn't\" kullanmadan yazan cevap 1 puan alır.")),
  ("Write a suggestion for your friend in Situation b. Add a reason with \"because\".", "You should go to the forest at night because owls hunt at night.", 4, (2, "Öneriyi yazıp neden eklemeyen cevap 2 puan alır.")),
  ("The boy in Situation a says, \"But the monkeys are hungry!\" Write your answer to him.", "The zookeepers give them food. Our food can make them ill.", 3, (1, "\"No\" ya da \"It is a rule\" yazıp açıklama yapmayan cevap 1 puan alır."))]),
2: dict(karar="yenile", kurgu="KG17", baglam_alani="akvaryum planı mesajları", neden="Konuşma metni soruda yok; tamamlanacak satırlar görünmüyor", uyaran="belge",
  kok="Kerem and Ali are planning their Sunday on the phone. Some of Kerem's messages are missing.",
  parts=[("Write message (1). Suggest going to a place with animals.", "Let's go to the aquarium. / How about going to the aquarium?", 3, (1, "Yer adını yazıp öneri kalıbı kullanmayan cevap 1 puan alır.")),
  ("Write message (2). Suggest another activity and use the information in Ali's message.", "Why don't we watch the birds at the lake? It's free.", 4, (2, "Yeni bir öneri yazıp Ali'nin koşuluna (ücretsiz olması) dikkat etmeyen cevap 2 puan alır.")),
  ("Write message (3). Suggest a time and one thing to bring.", "Let's meet at ten. You should bring your camera.", 3, (2, "Yalnız saat ya da yalnız eşya öneren cevap 2 puan alır."))],
  gorsel_islev="Ali'nin yanıtları ve koşulları yalnız telefon ekranındadır.",
  g=lambda y: K8.telefon(y, "Ali", [("sol", "I'm bored! What can we do on Sunday? I want to see some animals.", "17:20"), ("sag", "(1) ____________________", "17:21"), ("sol", "It's closed on Sundays, and I haven't got any money. Is there a free place?", "17:23"), ("sag", "(2) ____________________", "17:25"), ("sol", "Great idea! What time? Do I need anything?", "17:26"), ("sag", "(3) ____________________", "17:28")], avatar_ad="ali")),
3: dict(karar="onar", kurgu="KG17", parts=[
  ("Choose one problem from the table. Write a suggestion to solve it.", "People cut down forests, so we should protect the forests.", 4, (2, "Uygun bir öneri yazıp tablodaki hangi sorunu çözdüğünü göstermeyen cevap 2 puan alır.")),
  ("Choose another problem. Write a suggestion with \"Let's\" or \"Why don't we\".", "Let's make posters and tell people not to buy tiger skins.", 3, (1, "Öneriyi anlaşılır yazıp istenen kalıbı kullanmayan cevap 1 puan alır.")),
  ("Can suggests, \"Let's keep all the tigers in zoos.\" Decide if this is a good idea. Give one reason.", "It isn't a good idea because tigers need big forests to live and hunt.", 3, (1, "Görüşünü yazıp neden göstermeyen cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG17", parts=[
  ("Write three suggestions for the visitors. Use \"should\" and \"shouldn't\".", "You should stay on the paths. You shouldn't leave rubbish. You shouldn't feed the animals.", 6, (4, "Her uygun öneri 2 puandır; iki doğru öneri yazan cevap 4, bir öneri yazan cevap 2 puan alır.")),
  ("Choose one of your suggestions and explain why it is important for the animals.", "Visitors shouldn't leave rubbish because animals eat it and get ill.", 4, (2, "\"It is important\" yazıp hayvanlara etkisini söylemeyen cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG17", parts=[
  ("Write two suggestions to help the birds.", "We should put bowls of water in the garden. Let's plant some trees.", 4, (2, "Yalnız bir uygun öneri yazan cevap 2 puan alır.")),
  ("Write a reason for each suggestion.", "Birds need water in summer. They need shade on hot days.", 4, (2, "Önerilerden yalnız biri için neden yazan cevap 2 puan alır.")),
  ("There are two cats in the garden. Write where you should put the water and why.", "We should put it on a high place because the cats can't reach it.", 2, (1, "Uygun yeri yazıp kedilerle ilişkisini açıklamayan cevap 1 puan alır."))]),
}
