# İngilizce 8 · E8.2.SP1 · tercih, beğeni ve beğenmeme bildirme
BT = [3, 6, 10]
BO = []
T = {
1: dict(karar="onar", istem="In front of the stage of a school hall before a concert, red curtains, two loudspeakers, a drum kit in the background. A 13-year-old boy with short brown hair and a red jumper has an electric guitar on his shoulder and smiles. A 13-year-old girl with short dark hair and a green cardigan stands in front of him and asks him something. No banner, no poster. Leave the upper left and upper right corners empty for speech bubbles.",
  celdiriciler={"A": "'Do you…?' sorusunu bulunduğu yeri soran soru sanır.", "C": "Beğeni sorusuna geçmişteki tek bir olayla yanıt verir.", "D": "Konserin ne zaman olduğunun sorulduğunu düşünür."},
  ilke="'Do you like…?' sorusuna beğeni bildiren bir yanıt verilir.", veri="Yusuf sahne önünde gitarıyla gülümsüyor; soru rock konserleriyle ilgili.", sonuc="Beğenisini söyleyip nedenini ekleyen yanıt uygundur."),
4: dict(karar="onar", **sec("C", "I and III", [
    ("I only", "'Really hate' ifadesinin 'doesn't like' anlamını da kapsadığını görmez."),
    ("I and II", "'I don't mind' sözünü sevmemek sanır; bu söz 'fark etmez' demektir."),
    ("II and III", "'Crazy about' kalıbının çok sevmek olduğunu bilmez, 'don't mind'ı da ters anlar.")])),
5: dict(karar="onar", istem="A family kitchen at dinner time. A 13-year-old boy with short dark hair and a green striped T-shirt sits at the table and looks at a big bowl of green salad with a displeased face, his fork still clean. His mother stands next to him and offers him a salad spoon. No pizza and no other food on the table. Leave the upper left and upper right corners empty.",
  **sec("A", "No, thanks. I'm not keen on vegetables.", [
    ("Yes, please. I'm crazy about vegetables.", "Annesinin ikramına kibarca 'evet' der, yüzündeki isteksizliği okumaz."),
    ("No, thanks. I've already eaten all of it.", "Kibar reddi bulur, salata kâsesinin hâlâ dolu olduğunu görmez."),
    ("Yes, please. I'd rather have more of it.", "'I'd rather' kalıbını görünce tercih bildirdiğini düşünür; tercih ettiği şey salata değildir.")]),
  ilke="Yanıt, resimdeki yüz ifadesine ve ikram sorusuna birlikte uymalıdır.", veri="Kâse dolu, çatal temiz, Emre'nin yüzü asık.", sonuc="Sebze sevmediğini söyleyen kibar ret uygundur."),
8: dict(karar="onar", **sec("C", "Elif would rather stay at home on Saturday.", [
    ("Both girls love going to the shopping mall.", "Zeynep'in 'I love shopping' sözünü iki kıza birden yükler."),
    ("Zeynep prefers watching films at home.", "Evde film izleme tercihini yazan kişiyi karıştırır."),
    ("Elif enjoys being in crowded places.", "'Can't stand' kalıbını sevmek diye anlar.")]),
  ilke="'I'd rather' tercih, 'can't stand' güçlü beğenmeme bildirir.", veri="Elif: kalabalık yerlere dayanamıyor, evde kalıp film izlemeyi tercih ediyor.", sonuc="Elif evde kalmayı alışveriş merkezine tercih ediyor."),
9: dict(karar="onar", celdiriciler={"A": "Tercihi ve nedenini söyleyen yanıtı eksik sanır.", "B": "Tam cümle kurmayan tercihi yanlış sayar.", "C": "'I like both' ifadesini soruya yanıt vermemek sanır; ardından tercih geliyor."},
  ilke="'Which do you prefer…?' sorusu bir seçim ister.", veri="Seçenekler futbol ve basketbol; D yanıtı ne kadar sık yapıldığını söylüyor.", sonuc="Sıklık bildiren D yanıtı bu mesaja uygun değildir."),
11: dict(karar="onar", **sec("B", "I don't mind sweeping the floor, but I hate ironing.", [
    ("I love ironing clothes, but I don't mind painting.", "1 ile 4 numaralı kartların sırasını ters okur."),
    ("I hate sweeping the floor, but I like ironing clothes.", "'Don't mind' ile 'hate' derecelerini karıştırır."),
    ("I like the guitar more than painting pictures.", "'Like' derecesini 'love' derecesinden güçlü sanır.")])),
12: dict(karar="onar", **sec("C", "She doesn't like hot weather.", [
    ("She doesn't like the sea.", "Plaja gitmek istememesini denizi sevmemesiyle açıklar."),
    ("She is ill in bed at home.", "Evde kalmasını hastalığa bağlar; sohbette hastalık geçmiyor."),
    ("She has to do housework.", "Büyükannenin işi olduğunu varsayar; tek neden sıcak havadır.")]),
  ilke="'I can't stand' kalıbından sonra gelen şey hiç sevilmeyen şeydir.", veri="'I can't stand hot weather' ve hava kartındaki 37 °C birbirini tamamlar.", sonuc="Büyükanne sıcak havayı sevmediği için gitmek istemiyor."),
15: dict(karar="onar", **sec("A", "Zeynep likes animals a lot.", [
    ("Zeynep is afraid of animals.", "'Fond of' ile 'afraid of' kalıplarını edata bakarak karıştırır."),
    ("Zeynep doesn't mind animals.", "Güçlü beğeniyi 'fark etmez' düzeyine indirir."),
    ("Zeynep works with animals.", "Kedisiyle saatler geçirmesini bir iş gibi yorumlar.")]),
  ilke="Kalıbın anlamı, ardından gelen örnek cümleyle doğrulanır.", veri="'She spends hours with her cat' güçlü bir sevgi gösterir.", sonuc="'Be fond of' ile 'like a lot' yakın anlamlıdır."),
16: dict(karar="onar", celdiriciler={"A": "'I'm into' kalıbının beğeni bildirdiğini bilmez.", "B": "'Not really' yanıtını dil bilgisi hatası sanır.", "D": "Duygu sorusuna 'I hate them' denemeyeceğini düşünür."},
  ilke="İki seçenekli ('… or …') tercih sorusuna 'Yes / No' ile yanıt verilmez.", veri="C'de soru paten ile kayak arasında seçim istiyor; yanıt seçim yapmıyor.", sonuc="Uygun yanıt 'I'd rather go skiing.' gibi bir seçim olmalıydı."),
18: dict(karar="onar", kok="Selin shares a post about herself and her brother on a reading forum.\n\n**Which of the following can we understand from Selin's post?**", celdiriciler={"B": "Kitabı filme tercih etmesini filmden nefret etmesi sanır.", "C": "'Just the opposite' sözünü atlayıp kardeşini de kitapsever sayar.", "D": "Kardeşinin sporunu ikisinin ortak etkinliği sanır."},
  ilke="'Just the opposite' sözü iki kişinin ilgilerinin farklı olduğunu bildirir.", veri="Selin roman okumayı seviyor; kardeşi on dakika oturamıyor ve ekstrem sporları seviyor.", sonuc="İki kardeşin ilgi alanları farklıdır.",
  uyaran="belge", gorsel_islev="Selin ile kardeşinin ilgileri yalnız gönderidedir.",
  g=lambda y: K8.sosyal(y, "Selin", "elif", "I'm a real bookworm. I'd rather read a novel than watch a film, because books let me imagine everything. My brother is just the opposite: he can't sit still for more than ten minutes, and he loves extreme sports.", begeni="21 likes", yorumlar=[("Defne", "What are you reading now?")], zaman="Readers' Forum · today")),
19: dict(karar="onar", **sec("D", "Horror isn't my cup of tea. How about a comedy?", [
    ("That's a terrible idea. Nobody likes horror films.", "Beğenmediğini söyler ama öneriyi kırıcı biçimde geri çevirir."),
    ("Sounds great! I can't wait to watch it with you.", "Kibar olmak için sevmediği filmi kabul eder; durumla çelişir."),
    ("I'm not going. Horror films aren't good for you.", "Gerekçe verir, ama kibar bir kalıp ya da yeni öneri kullanmaz.")]),
  ilke="Kibar ret, beğenmediğini yumuşak bir kalıpla söyler ve başka öneri getirir.", veri="'Isn't my cup of tea' = bana göre değil; 'How about…?' = yeni öneri.", sonuc="İki öğeyi birden taşıyan yanıt D'dir."),
20: dict(karar="onar", **sec("C", "(1) I'm not a big fan of it. (2) I hate insects, and I prefer a comfortable bed.", [
    ("(1) I'm really crazy about it. (2) I hate insects, and I prefer a comfortable bed.", "'Oh, why not?' sorusunun olumsuz bir görüşten sonra geldiğini kaçırır."),
    ("(1) I'm not a big fan of it. (2) We went camping by the lake last summer.", "İlk boşluğu doğru doldurur, ikinci boşlukta neden yerine anı seçer."),
    ("(1) I'm not a big fan of it. (2) I love nature, and I enjoy the fresh air.", "Neden seçer ama bu neden olumlu olduğu için görüşle çelişir.")])),
2: dict(karar="yenile", kurgu="KG1", baglam_alani="iki arkadaşın film puanları", neden="E8.2.SI1'deki tik–çarpı tablosunda konuşanı bulma işiyle aynı",
  kok="Naz and Ali want to watch a film together. First they give each film from 1 (I can't stand it) to 5 (I love it). Naz says, \"Let's not choose a film with 1 or 2 points from one of us. Then let's take the film with the highest total.\"\n\n**What will Ali say?**",
  **sec("D", "OK, let's watch Blue Planet.", [
    ("OK, let's watch The Last Train.", "Naz'ın 5 puanına bakar, Ali'nin yalnız 2 verdiğini atlar."),
    ("OK, let's watch Moon House.", "Ali'nin 5 puanına bakar, Naz'ın 1 verdiğini atlar."),
    ("OK, let's watch Funny Farm.", "Düşük puan olmamasını yeterli sayar, toplamları karşılaştırmaz.")]),
  ilke="Önce 1 ve 2 puanlı filmler elenir, sonra kalanların toplamı karşılaştırılır.",
  veri="The Last Train ve Moon House elenir. Funny Farm 3 + 4 = 7, Blue Planet 4 + 4 = 8.", sonuc="En yüksek toplam Blue Planet'indir.",
  uyaran="tablo", gorsel_islev="İki arkadaşın puanları yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "Our film points", ["Film", "Kind", "Naz", "Ali"], [["The Last Train", "action", "5", "2"], ["Moon House", "horror", "1", "5"], ["Funny Farm", "comedy", "3", "4"], ["Blue Planet", "documentary", "4", "4"]], ilk_gen=0.32, renk="mor", H=800)),
7: dict(karar="yenile", kurgu="KG3", baglam_alani="'don't mind' yanlış anlaması", neden="'snowmen' sözcüğünden resim seçmek tek adımdı", gorsel=None, secenek_sutun=None, uyaran="diyalog", zorluk="orta",
  kok="Ayşe can't stand horror films, but she makes a mistake when she talks about them in English.\nEmre: There's a horror film on Friday. How do you feel about horror films?\nAyşe: I don't mind horror films.\n\n**What will Emre probably think after Ayşe's answer?**",
  **sec("B", "It is OK for Ayşe to watch a horror film.", [
    ("Ayşe doesn't want to see a horror film.", "Ayşe'nin söylemek istediğine bakar; söylediği cümlenin anlamına bakmaz."),
    ("Ayşe loves horror films more than others.", "'Don't mind' sözünü güçlü bir beğeni diye anlar."),
    ("Ayşe has never watched any horror films.", "Olumsuz fiili film izlememiş olmakla karıştırır.")]),
  ilke="'I don't mind' sevmemek değil, 'benim için sorun değil' demektir.",
  veri="Emre yalnız söylenen cümleyi duyuyor: 'I don't mind horror films.'", sonuc="Emre, Ayşe'nin korku filmi izleyebileceğini düşünür."),
13: dict(karar="yenile", kurgu="KG5", baglam_alani="hava durumuna göre değişen tercih", neden="3 ve OYSS 2 ile aynı 'en sevilen etkinlik' grafiği",
  kok="Selin talks about her favourite activities on a video blog. This morning she looks out of the window and at the weather card on her phone.\n\n**What does Selin say this morning?**",
  **sec("B", "I'd rather go skiing than stay at home.", [
    ("I'd rather stay at home than go out.", "'In winter' cümlesini okur, 'but if it snows' koşulunu atlar."),
    ("I'd rather go swimming than ride my bike.", "Yaz tercihini kış gününe uygular."),
    ("I'd rather ride my bike than go skiing.", "Bisikletin yalnız yaz karşılaştırmasında geçtiğini görmez.")]),
  ilke="Tercih koşula bağlıdır; önce mevsim ve hava belirlenir, sonra o koşula uyan cümle bulunur.",
  veri="Hava kartı: ocak, kar yağışlı. Selin: kışın evde kalır, ama kar yağarsa kayağa gider.", sonuc="Bugün kar yağdığı için kayağı tercih eder.",
  uyaran="belge", gorsel_islev="Selin'in koşulları ve günün havası yalnız kartlardadır.",
  g=lambda y: K8.kartlar(y, [("Selin's video blog", "ikon:kamera", "In summer, I prefer swimming to riding my bike. In winter, I usually stay at home because I don't like cold weather. But if it snows, I can't sit at home. I'm crazy about skiing!"), ("Weather today", "ikon:kar_tanesi", "Sunday, 17 January\nSnowy all day, −2 °C")], sutun=2, etiket=False, boy=38)),
14: dict(karar="yenile", kurgu="KG8", baglam_alani="lokantada sipariş", neden="resimdeki bisikleti söylemek tek adımdı", zorluk="orta",
  kok="Ali is at a small restaurant with his aunt. He tells her, \"I'd rather have something hot today. I'm not keen on meat, and I can't stand onions.\" Then they look at the menu together.\n\n**What does Ali order?**",
  **sec("D", "I'd like the spinach pie, please.", [
    ("I'd like the cheese sandwich, please.", "Et ve soğan koşuluna bakar, sandviçin soğuk olduğunu atlar."),
    ("I'd like the village soup, please.", "Sıcak ve etsiz olmasına bakar, içindeki soğanı görmez."),
    ("I'd like the chicken and rice, please.", "Sıcak ve soğansız olmasına bakar, tavuğun et olduğunu düşünmez.")]),
  ilke="Ali'nin üç koşulu (sıcak, etsiz, soğansız) menüdeki her yemeğe uygulanır.",
  veri="Spinach pie: hot; spinach, cheese, eggs. Et ve soğan yok.", sonuc="Üç koşula da uyan yemek ıspanaklı börektir.",
  uyaran="belge", gorsel_islev="Yemeklerin içindekiler yalnız menüdedir.",
  g=lambda y: K8.tablo(y, "TODAY'S MENU", ["", "Hot or cold?", "What's in it?"], [["Cheese sandwich", "cold", "bread, cheese, tomatoes"], ["Village soup", "hot", "lentils, onions, carrots"], ["Chicken and rice", "hot", "chicken, rice, butter"], ["Spinach pie", "hot", "spinach, cheese, eggs"]], ilk_gen=0.32, renk="turuncu", H=800)),
17: dict(karar="yenile", kurgu="KG6", baglam_alani="baba ve oğul, maç bileti", neden="edat boşluğu ezberdi; düşünme işi yoktu", uyaran="diyalog", zorluk="orta",
  kok="Kerem and his father are talking at breakfast. One line of the dialogue is missing.\nDad: I can get two tickets for Saturday's football match. Do you want to come?\nKerem: ______\nDad: Really? I thought you liked it! OK, I won't ask you again. I'll take your brother with me.\n\n**Which sentence completes the dialogue?**",
  **sec("B", "I'm not really keen on football matches.", [
    ("I'd rather go to the match on Sunday.", "Reddi görür, babanın 'I won't ask you again' sözüyle uyumunu denetlemez."),
    ("I'd love to, but I have to study then.", "Kibar bir ret seçer; babanın şaşırması beğeniyle ilgilidir, zamanla değil."),
    ("I'm crazy about football matches, Dad.", "Babanın 'I thought you liked it' sözünü Kerem'in beğenisi sanır.")]),
  ilke="Eksik cümle, ondan sonraki tepkiyi açıklamalıdır.",
  veri="Baba: 'I thought you liked it' → Kerem beğenmediğini söylemiş; 'I won't ask you again' → bu kalıcı bir tutum.", sonuc="Futbol maçlarını sevmediğini söyleyen cümle uygundur."),
}
O = {
1: dict(karar="yenile", kurgu="KG15", baglam_alani="yurt dışında aile yanında kalma", neden="T11 ile aynı 1–4 beğeni kartı",
  kok="Yusuf is going to stay with a family in Ireland for a week. He filled in the form about his likes and dislikes. Then he got this message from Mrs. Murphy:\n\"Hello, Yusuf! We've got two big dogs, and we take them for a walk at six every morning. You'll sleep in our son's room with him. On your first night, I'm going to make my famous cheese pie for you!\"",
  parts=[
  ("Write TWO things in Mrs. Murphy's message that are OK for Yusuf. Use the form to explain.", "The dogs are OK because he loves animals. Sharing a room is OK because he doesn't mind it.", 4, (2, "Yalnız bir uygun durumu formdaki bilgiyle açıklayan cevap 2 puan alır.")),
  ("Write a polite message from Yusuf about the cheese pie. Say what he would rather eat.", "Thank you, Mrs. Murphy, but I'm not very keen on cheese. I'd rather have some rice or soup.", 4, (2, "Peyniri sevmediğini söyleyip yerine ne tercih ettiğini yazmayan ya da kırıcı bir dil kullanan cevap 2 puan alır.")),
  ("Find ONE more problem for Yusuf in the message and explain it.", "They go out at six every morning, but he can't stand getting up early.", 2, (1, "Yalnız \"six o'clock\" yazıp formdaki bilgiyle bağ kurmayan cevap 1 puan alır."))],
  uyaran="tablo", gorsel_islev="Yusuf'un beğenileri yalnız formdadır.",
  g=lambda y: K8.tablo(y, "Yusuf's form", ["", ""], [["I love …", "animals, spicy food"], ["I don't mind …", "sharing a room, washing the dishes"], ["I can't stand …", "getting up early, cheese"]], ilk_gen=0.34, renk="yesil", H=600)),
2: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the most popular drink and the number of students who prefer it.", "Fruit juice – 13 students.", 2, (1, "Yalnız içeceği ya da yalnız sayıyı yazan cevap 1 puan alır.")),
  ("Compare milk and fizzy drinks in one sentence. Use \"prefer\".", "More students prefer fizzy drinks to milk.", 3, (2, "Karşılaştırması grafikle uyuşan ama \"prefer … to …\" yapısını kuramayan cevap 2 puan alır.")),
  ("The canteen wants to sell only ONE cold drink that is good for your health. Suggest a drink and give TWO reasons. Use the graph in one of them.", "Fruit juice, because 13 students prefer it and it has a lot of vitamins.", 4, (2, "Uygun içeceği yazıp yalnız bir neden veren cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG17", parts=[
  ("Write Ali's answer (a). He doesn't like museums. Be polite.", "Sorry, museums aren't my cup of tea. / I'm not very keen on museums.", 2, (1, "Beğenmediğini kaba bir dille (\"I hate museums\") söyleyen cevap 1 puan alır.")),
  ("Write Ali's suggestion (b). Use \"I'd rather …\".", "I'd rather go to the cinema.", 2, (1, "Başka bir etkinlik önerip \"I'd rather\" yapısını yanlış kuran cevap 1 puan alır.")),
  ("Write Ece's reply (c). She accepts Ali's idea and gives a reason.", "Great idea! I love films. / OK. I prefer the cinema, too, because it's fun.", 3, (2, "Öneriyi kabul edip neden yazmayan cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG18", parts=[
  ("Write who would enjoy a skiing holiday more. Explain why with the words in the posts.", "Deniz, because he/she is really into extreme sports, but Melis hates cold weather.", 3, (1, "Yalnız \"Deniz\" yazıp gönderilerden kanıt vermeyen cevap 1 puan alır.")),
  ("Suggest a holiday activity for Melis. Give a reason from her post.", "She can take a cooking course, because she likes baking cakes.", 3, (1, "Melis'in sevdiği bir şeyle bağ kurmayan öneri 1 puan alır.")),
  ("Write a short post about yourself. Say ONE thing you love and ONE thing you prefer to another.", "I love playing basketball. I prefer summer to winter.", 4, (2, "Yalnız sevdiği şeyi ya da yalnız tercihini doğru yazan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG8", istem="Two equal panels side by side with thin borders, the same 13-year-old boy with short brown hair and a blue T-shirt in each. Left panel: he puts up a green tent in a forest clearing with a backpack next to him. Right panel: he sits at a desk in a living room and plays a game on a desktop computer, curtains half closed. Leave an empty white strip under each panel.",
  parts=[
  ("Write one sentence for each picture.", "In picture I, he is camping in the forest. In picture II, he is playing computer games at home.", 2, (1, "Yalnız bir resmi doğru anlatan cevap 1 puan alır.")),
  ("Kerem is an outdoor person. Write the sentence that he says about the two plans. Use \"prefer\".", "I prefer camping to playing computer games.", 3, (2, "Doğru planı seçip \"prefer … to …\" yapısını kuramayan cevap 2 puan alır.")),
  ("Kerem's friend Can hates insects and gets cold easily. Decide which plan is better for Can and give TWO reasons.", "Picture II is better, because there are no insects at home and it's warm.", 4, (2, "Doğru planı yazıp yalnız bir neden veren cevap 2 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
import kart8 as _k8
def _portre(ad, cx, cy, d, zemin=None):   # kart8.avatar çocukların başını gözden kesiyordu
    if ad is None or ad.startswith("ikon:"): return _eski(ad, cx, cy, d, zemin)
    F_ = F; c = f"por_{ad}_{int(cx)}_{int(cy)}"
    return (F_.circle(cx, cy, d / 2, zemin or F_.P["acik_sari"], sw=2.5) + f'<clipPath id="{c}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{d / 2 - 2:.1f}"/></clipPath><g clip-path="url(#{c})">'
            + F_.K.kisi(ad, "on_duz", cx, cy + d * 1.62, d * 2.02) + "</g>" + F_.circle(cx, cy, d / 2, "none", sw=2.5))
_eski = getattr(_k8.avatar, "asil", _k8.avatar); _portre.asil = _eski; _k8.avatar = _portre
