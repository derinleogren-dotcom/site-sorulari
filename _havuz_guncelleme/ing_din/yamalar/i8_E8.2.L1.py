# İngilizce 8 · E8.2.L1 · gençlerin düzenli etkinlikleri (dinleme dökümleri)
BT = [4]
BO = []
T = {
1: dict(karar="onar", istem="A teenager's bedroom in the afternoon. A 13-year-old girl with light brown hair and a yellow jumper sits on the edge of her bed and plays an acoustic guitar, her fingers on the strings, a school bag on the floor. Bookshelf and a window in the background. No television, no chess board, no other people. Leave the upper right quarter empty for a speech bubble.",
  ilke="Yanıt hem etkinlik hem yer bakımından resimle uyuşmalıdır.", veri="Elif yatak odasında oturmuş gitar çalıyor; televizyon, havuz ya da satranç tahtası yok.", sonuc="Doğru yanıt 'play the guitar in my room' olur."),
2: dict(karar="onar", istem="Four equal panels in a 2 by 2 grid with thin borders, a different teenager in each. Top left: a boy with glasses lies on a sofa and reads a thick novel. Top right: a girl in a paint-stained shirt paints a landscape on an easel. Bottom left: a boy jumps and throws a basketball to the hoop on an outdoor court. Bottom right: a girl plays an upright piano in a living room. Leave an empty white strip under each panel."),
3: dict(karar="onar", celdiriciler={"B": "Cumartesi satırındaki bisikleti bütün günlere yayar.", "C": "Perşembe günkü okuma kulübünü kitap okuma saymaz.", "D": "Salı günkü tek gitar dersini iki kez sayar."}),
5: dict(karar="onar", celdiriciler={"B": "Cumartesi buluşmalarını sinema günü sanır; o gün parka gidiyor.", "C": "'Not very often' ifadesini 'hiç' anlamında yorumlar.", "D": "Sıklığı 'once a month' yerine haftalık bir sayı gibi okur."}),
6: dict(karar="onar", istem="A boy's bedroom on a sunny late morning. A 13-year-old boy with short dark hair lies in bed under a blanket, half awake, and covers his eyes with his arm. His mother stands at the open door with one hand on her hip. Strong sunlight comes through the window. A round wall clock without numerals shows eleven o'clock: the hour hand points to the eleven position and the minute hand straight up. Leave empty space above both people for speech bubbles.",
  celdiriciler={"A": "Annenin saat uyarısını Emre'nin erken kalktığı bilgisi sanır.", "C": "'Sleep late' sözünü söyleyen kişiyi karıştırır; konuşan Emre'dir.", "D": "Annenin uyandırmasını okul için sanır; kökte cumartesi yazıyor."}),
7: dict(karar="onar", istem="A park path early in the morning, long shadows. A 13-year-old girl with red braided hair in a tracksuit jogs along the path with a small brown dog on a lead next to her; both look happy. Another girl of the same age with light brown hair stands by a bench in the background and waves. No swimming pool. Leave the upper left corner empty.",
  **sec("D", "Yes, I do. I always take my dog with me.", [
    ("No, I don't. I really hate running.", "Soru kalıbına uygun yanıt seçer, resimde koştuğunu hesaba katmaz."),
    ("Yes, I am. I love it very much.", "'Do you…?' sorusuna 'Yes, I am' ile yanıt verilebileceğini sanır."),
    ("I go swimming in the pool every day.", "Sıklık sözüne bakar, koşu yerine yüzme dendiğini atlar.")])),
8: dict(karar="onar", celdiriciler={"A": "'Couch potato' sözünün hareketsiz kişi demek olduğunu bilmez.", "B": "Uzun süre televizyon izlemeyi öteki cümlelerle çelişir sanır.", "D": "Egzersiz sevmemesini konu dışı sayar; bu, birinci cümleyi destekler."},
  ilke="'Couch potato' hareketsiz, çok televizyon izleyen kişidir; öteki cümleler bu tanıma uymalıdır.", veri="II ve IV tanıma uyuyor; III her gün spor salonuna gittiğini söylüyor.", sonuc="III. cümle ötekilerle çelişir.",
  g=lambda y: K8.sosyal(y, "Can · 8/A class blog", "can", "(I) I'm a real couch potato. (II) I spend hours watching TV on the sofa. (III) I go to the gym every day after school. (IV) I don't like doing exercise.", begeni="12 likes", yorumlar=[("Emre", "Same here! Film night on Friday?")], zaman="Monday, 7 p.m.")),
11: dict(karar="onar", celdiriciler={"A": "Arkadaşının 'Are you having fun?' sorusunu Defne'nin duygusu sanır.", "B": "'I'd rather be at home' sözünü ters okur; evdeki kitaplarını tercih ediyor.", "C": "'The third time this week' bilgisini her gün diye genelleştirir."},
  ilke="Bir etkinliğe karşı tutum, kullanılan sıfat ve tercih kalıbından anlaşılır.", veri="'Not at all', 'so boring' ve 'I'd rather be at home' olumsuz tutum bildirir.", sonuc="Defne annesiyle alışveriş yapmayı sevmiyor."),
13: dict(karar="onar", celdiriciler={"A": "Emre'nin koltuğunu tercih ettiği mesajı Elif'in sanır.", "B": "'I'd rather' kalıbını duyunca film dışında bir tercih arar.", "D": "Sohbetin telefonda yapılmasını film izleme biçimi sanır."}),
16: dict(karar="onar", **sec("C", "someone who reads a lot", [
    ("someone who writes novels", "'Book' ile ilgili ilk mesleği seçer, sonraki cümleye bakmaz."),
    ("someone who sells old books", "Haftada iki kitabı okumak yerine satmak diye anlar."),
    ("someone who reads slowly", "'Worm' (solucan) sözcüğünü yavaşlıkla eşler; haftada iki kitap hızlıdır.")])),
18: dict(karar="onar", celdiriciler={"A": "'Getting up early' sözünü duyup havuza sabah gittiğini sanır; erken kalkmayı sevmiyor.", "B": "Yüzmeyi tercih etmesini basketbolu sevmemesi diye anlar.", "C": "'More relaxing' sıfatını yüzme yerine basketbola bağlar."},
  ilke="'I like A, but I prefer B' kalıbında daha çok sevilen etkinlik B'dir.", veri="Basketbolu seviyor, yüzmeyi tercih ediyor; havuza öğleden sonra gidiyor.", sonuc="Konuşmacı yüzmeyi basketboldan daha çok seviyor."),
19: dict(karar="onar", celdiriciler={"A": "Pazartesi günkü keman dersini kaçırır.", "C": "Drama kulübünü arkadaşlarla buluşma sanır.", "D": "Büyükannesiyle alışverişi boş zaman olarak düşünür."},
  ilke="Dolu günler elenir; geriye arkadaşlara ayrılan gün kalır.", veri="Pazartesi ve çarşamba keman, salı drama, perşembe büyükanneye yardım.", sonuc="'She keeps Fridays free for her friends' dediği için uygun gün cumadır."),
20: dict(karar="onar", celdiriciler={"A": "'When I was younger' ile anlatılan eski alışkanlığı bugüne taşır.", "B": "'Twice a week' ifadesini her gün diye genelleştirir.", "D": "Tenisin sıklığını (haftada iki) doğa yürüyüşüne aktarır."}),
9: dict(karar="yenile", kurgu="KG17", baglam_alani="okul sonrası, karışık sırayla anlatılan gün", neden="resim sırasıyla cümle sırası; tek bakışta bulunuyordu", gorsel=None, uyaran="dinleme dökümü", zorluk="orta",
  kok="On a radio programme, Naz tells listeners about her Tuesdays:\n\"Tuesday is my ballet day. My ballet class starts at four, but before that I always eat something at my grandma's house because it's next to my school. The class finishes at six, and I'm really tired then. But I still have to do my homework at home!\"\n\n**In which order does Naz do these things after school?**",
  **sec("B", "grandma's house – ballet – homework", [
    ("ballet – grandma's house – homework", "Olayları konuşmada geçtikleri sırayla dizer, 'before that' sözünü atlar."),
    ("homework – grandma's house – ballet", "Okuldan sonra ilk işin ödev olduğunu varsayar."),
    ("grandma's house – homework – ballet", "Yemeği doğru yere koyar, ödevin baleden sonra yapıldığını kaçırır.")]),
  ilke="Anlatım sırası ile olay sırası farklı olabilir; 'before that' ve saatler gerçek sırayı verir.",
  veri="Bale 16.00'da başlıyor; ondan önce büyükannede yemek; 18.00'den sonra evde ödev.", sonuc="Doğru sıra: büyükannenin evi – bale – ödev."),
10: dict(karar="yenile", kurgu="KG8", baglam_alani="okul kulübü seçimi", neden="19 ve öteki birimlerdeki tik–çarpı tablosuyla aynı iş",
  kok="Elif leaves a voice message for her teacher about the school clubs:\n\"I love drawing, and I also want to read something at the club. I can't stay at school on Thursdays because I have a guitar lesson. And please, no films! I find watching films in the afternoon unbearable.\"\n\n**Which club is the best one for Elif?**",
  **sec("A", "the Comic Club", [
    ("the Film Club", "Yalnız güne bakar; Elif'in film izlemeye dayanamadığını atlar."),
    ("the Art Club", "Çizim isteğine bakar, kulübün perşembe olduğunu görmez."),
    ("the Book Club", "Okuma isteğine bakar, çizim yapılmadığını ve gününü kaçırır.")]),
  ilke="Dinlenen koşullar (çizim, okuma, perşembe değil, film değil) listedeki kulüplerle eşlenir.",
  veri="Comic Club: salı, çizgi roman okuma ve çizme.", sonuc="Bütün koşulları sağlayan kulüp Comic Club'dır.",
  uyaran="tablo", gorsel_islev="Kulüplerin günü ve etkinliği yalnız listededir.",
  g=lambda y: K8.tablo(y, "School clubs", ["Club", "Day", "What do you do there?"], [["Art Club", "Thursday", "draw and paint"], ["Book Club", "Thursday", "read and talk about novels"], ["Comic Club", "Tuesday", "read and draw comics"], ["Film Club", "Tuesday", "watch and talk about films"]], ilk_gen=0.24, renk="mor", H=800)),
12: dict(karar="yenile", kurgu="KG1", baglam_alani="büyükanne ve torun, moda", neden="'online, websites' sözcüklerinden bilgisayarı seçmek tek adımdı", gorsel=None, secenek_sutun=None, uyaran="dinleme dökümü", zorluk="zor",
  kok="Naz and her grandmother are talking in front of the mirror.\nNaz: What do you think of my new jeans, Grandma?\nGrandma: They look ridiculous. There is a big hole on the knee!\nNaz: But that's trendy! And I can't stand skinny jeans. They're so uncomfortable.\nGrandma: You're right. I never wore them, either.\nNaz: Your old leather jacket is terrific, though.\nGrandma: That one? It's so old-fashioned. You can have it.\n\n**What do Naz and her grandmother have the same opinion about?**",
  **sec("D", "the skinny jeans", [
    ("the new jeans", "'Trendy' ve 'ridiculous' sıfatlarının zıt görüş bildirdiğini fark etmez."),
    ("the leather jacket", "Büyükannenin ceketi vermesini onu beğendiği biçiminde yorumlar."),
    ("the hole on the knee", "İkisinin de delikten söz etmesini aynı görüşte olmaları sanır.")]),
  ilke="Aynı görüş, bir kişinin düşüncesini ötekinin onayladığı yerde bulunur ('You're right').",
  veri="Yeni pantolon ve delik: 'trendy' – 'ridiculous'. Ceket: 'terrific' – 'old-fashioned'. Dar pantolon: ikisi de sevmiyor.", sonuc="Ortak görüş dar pantolon (skinny jeans) hakkındadır."),
14: dict(karar="yenile", kurgu="KG15", baglam_alani="ekran süresi raporu", neden="'rarely' şıkkı bariz yanlıştı; rapor okunmadan çözülüyordu", uyaran="tablo", gorsel_islev="Emre'nin gerçek telefon kullanımı yalnız rapordadır.",
  kok="Emre tells his friends on a video call, \"I think I use my phone for about three hours a day. At school I look at it maybe ten times, and I use it for music most of the time.\" Then he opens his phone's weekly report.\n\n**What does Emre learn from the report?**",
  **sec("A", "He looks at his phone at school more often than he thinks.", [
    ("He uses his phone for music more than for anything else.", "Emre'nin tahminini rapor bilgisi sanır; en çok kullanılan uygulama sohbettir."),
    ("He spends less time on his phone every day than he thinks.", "5 saat 20 dakikayı üç saatle ters yönde karşılaştırır."),
    ("He chats for five hours and twenty minutes on a usual day.", "Günlük toplam süreyi yalnız sohbet süresi sanır; sohbet 3 saattir.")]),
  ilke="Emre'nin tahminleri raporun satırlarıyla tek tek karşılaştırılır.",
  veri="Okul: tahmin 10, rapor 42. Süre: tahmin 3 saat, rapor 5 saat 20 dakika. Uygulama: tahmin müzik, rapor sohbet.", sonuc="Okulda telefona sandığından çok daha sık bakıyor."),
15: dict(karar="yenile", kurgu="KG7", baglam_alani="alışkanlık anketi formu", neden="yanıt metinde aynı sözlerle duruyordu", zorluk="orta",
  kok="Yusuf is a reporter for the school radio. He asks Kerem about his habits and writes one number for each line of his form. Kerem says:\n\"I never miss breakfast. Most mornings I walk to school, but I take the bus when it rains. My family eats out once or twice a month. And coffee? No, I can't stand it, so I don't drink it.\"\n\n**Which numbers should Yusuf write on lines a, b, c and d?**",
  **sec("B", "3 – 4 – 1 – 2", [
    ("4 – 3 – 1 – 2", "'Never miss' ile 'most mornings' ifadelerinin yerini karıştırır."),
    ("3 – 1 – 4 – 2", "'I never miss breakfast' cümlesini 'hiç kahvaltı yapmaz' diye anlar."),
    ("3 – 4 – 2 – 1", "'Once or twice a month' ile 'can't stand' ifadelerinin yerini karıştırır.")]),
  ilke="Sıklık sözcüğü geçmese de ifade sıklık zarfına çevrilebilir: 'never miss' = always, 'most mornings' = usually.",
  veri="a) yürümek: usually 3; b) kahvaltı: always 4; c) kahve: never 1; d) dışarıda yemek: sometimes 2.", sonuc="Form 3 – 4 – 1 – 2 olarak doldurulur.",
  uyaran="belge", gorsel_islev="Satırların sırası ve sayıların anlamı yalnız formdadır.",
  g=lambda y: K8.kartlar(y, [("Numbers", "ikon:kalem", "4 = always\n3 = usually\n2 = sometimes\n1 = never"), ("Kerem's habits", "ikon:radyo", "a) walks to school: ......\nb) has breakfast: ......\nc) drinks coffee: ......\nd) eats out with his family: ......")], sutun=2, etiket=False, boy=42)),
17: dict(karar="yenile", kurgu="KG9", baglam_alani="podcast söyleşisi, müzik grubu", neden="'How often' kalıbı ezberdi; bağlam süstü", zorluk="orta",
  kok="A podcast host asks a teenager to talk about her free time. Selin says:\n\"I play the drums in a band with three friends. We practise every Saturday in my uncle's garage because nobody lives near there and we can be loud!\"\nThe host doesn't want to ask about something that Selin has already told.\n\n**Which question can the host ask next?**",
  **sec("A", "What kind of music do you play?", [
    ("How often do you practise together?", "'Every Saturday' ifadesinin sıklık bildirdiğini fark etmez."),
    ("Where do you practise with your band?", "'In my uncle's garage' bilgisini kaçırır."),
    ("How many people are there in your band?", "'With three friends' sözünden dört kişi olduğunu çıkaramaz.")]),
  ilke="Yeni soru, konuşmada verilmeyen bilgiyi istemelidir.",
  veri="Verilenler: çalgı, üç arkadaş, cumartesi, garaj, nedeni. Müzik türü söylenmedi.", sonuc="Sorulabilecek yeni bilgi müzik türüdür.", uyaran="dinleme dökümü"),
}
O = {
1: dict(karar="onar", kurgu="KG3", parts=[
  ("Write what Ali does on Saturday mornings.", "He goes swimming.", 2, (1, "Yalnız \"swimming\" yazan cevap 1 puan alır.")),
  ("Compare Ali's Saturdays and Sundays. Write one sentence with \"but\".", "He goes swimming on Saturdays, but he usually stays at home on Sundays.", 3, (2, "İki günü doğru anlatıp \"but\" ile bağlamayan cevap 2 puan alır.")),
  ("Elif wants to invite Ali to breakfast this weekend. Decide which day is better and give a reason.", "Sunday is better, because he goes swimming every Saturday morning.", 3, (1, "Pazar gününü yazıp nedenini açıklamayan cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG7", parts=[
  ("Write TWO sentences about Defne's week. Use \"once\" and \"twice\".", "She plays the guitar twice a week. She paints once a week.", 4, (2, "Yalnız bir cümlesi etkinlik ve sıklık bakımından doğru olan cevap 2 puan alır.")),
  ("Defne wants to start a tennis course that meets twice a week. Explain why she must change her plan.", "She has only one free day (Sunday), but the course is on two days.", 3, (1, "Yalnız \"She is busy\" yazıp boş gün sayısını kullanmayan cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG18", parts=[
  ("Write who likes reading the most. Copy the words that show it.", "Zeynep. \"I'm fond of reading. I read every night before bed.\"", 2, (1, "Yalnız adı yazıp kanıt sözü göstermeyen cevap 1 puan alır.")),
  ("Put the three teenagers in order from \"likes reading\" to \"hates reading\". Explain Yusuf's place.", "Zeynep – Yusuf – Kerem. Yusuf is in the middle because he doesn't mind reading, but he enjoys chess more.", 4, (2, "Sırayı doğru yazıp Yusuf'un yerini açıklamayan cevap 2 puan alır.")),
  ("Write TWO sentences about yourself. Say what you like and what you can't stand doing.", "I love playing volleyball. I can't stand cleaning my room.", 3, (2, "Yalnız sevdiği ya da yalnız sevmediği etkinliği yazan cevap 2 puan alır."))]),
4: dict(karar="yenile", kurgu="KG1", baglam_alani="iki ülkeden iki öğrencinin günü", neden="T4 ile aynı dört etkinlikli grafik",
  kok="A listening project brings students from two countries together. Kenji from Japan and Ece from Türkiye sent these recordings about their school days.",
  parts=[
  ("Write ONE thing that both Kenji and Ece do on school days.", "They both ride a bike to school. / They both do a sport after school.", 2, (1, "Yalnız birinin yaptığı bir etkinliği doğru yazan cevap 1 puan alır.")),
  ("Explain TWO differences between their days. Use \"but\".", "Kenji cleans his classroom every day, but Ece doesn't. Kenji gets home at half past six, but Ece gets home at four.", 4, (2, "Yalnız bir farkı doğru yazan cevap 2 puan alır.")),
  ("Write ONE question to Kenji about something that he doesn't tell in the recording.", "What do you do at weekends? / How often do you play baseball?", 2, (1, "Yanıtı kayıtta bulunan bir soru yazan cevap 1 puan alır."))],
  uyaran="belge", gorsel_islev="İki öğrencinin anlattıkları yalnız kayıt dökümündedir.",
  g=lambda y: K8.kartlar(y, [("Kenji, 14 · Osaka", "ikon:radyo", "I ride my bike to school every morning. After the lessons, we clean our classroom together. Then I go to baseball practice, and I get home at half past six. I do my homework after dinner."), ("Ece, 14 · Eskişehir", "ikon:radyo", "I ride my bike to school, too. My lessons finish at half past three, and I get home at four. I usually play volleyball in the garden with my cousins. I never do my homework late at night.")], sutun=2, etiket=False, boy=38)),
5: dict(karar="onar", kurgu="KG15", parts=[
  ("Write THREE things that Selin does regularly.", "She gets up at 6.30. She goes to school by bus. She goes to dance class twice a week.", 3, (2, "Etkinliklerden ikisini doğru yazan cevap 2, birini yazan cevap 1 puan alır.")),
  ("Write how often Selin goes to her dance class.", "Twice a week. / On Tuesdays and Thursdays.", 1, None),
  ("Selin's friend invites her to a film at 9 p.m. on Saturday. Predict Selin's answer. Use her words to explain.", "She will probably say yes, because she never goes to bed early on weekends.", 4, (2, "\"Yes\" yazıp Selin'in sözlerinden kanıt göstermeyen cevap 2 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
import kart8 as _k8
def _portre(ad, cx, cy, d, zemin=None):   # kart8.avatar çocukların başını gözden kesiyordu
    if ad is None or ad.startswith("ikon:"): return _eski(ad, cx, cy, d, zemin)
    F_ = F; c = f"por_{ad}_{int(cx)}_{int(cy)}"
    return (F_.circle(cx, cy, d / 2, zemin or F_.P["acik_sari"], sw=2.5) + f'<clipPath id="{c}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{d / 2 - 2:.1f}"/></clipPath><g clip-path="url(#{c})">'
            + F_.K.kisi(ad, "on_duz", cx, cy + d * 1.62, d * 2.02) + "</g>" + F_.circle(cx, cy, d / 2, "none", sw=2.5))
_eski = getattr(_k8.avatar, "asil", _k8.avatar); _portre.asil = _eski; _k8.avatar = _portre
