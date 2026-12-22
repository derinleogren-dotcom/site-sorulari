# İngilizce 8 · E8.2.R1 · gençlerin düzenli etkinlikleri üzerine kısa metinler
BT = [20]
BO = []
T = {
1: dict(karar="onar", istem="Four equal panels in a row with thin borders, the same 14-year-old boy with short dark hair and a blue T-shirt in each. Panel 1: he sits on a pier by the sea with a man in his forties, both hold fishing rods. Panel 2: he trains with a football team on a pitch, a coach watches. Panel 3: he sits on a sofa and watches television alone. Panel 4: he pushes a shopping trolley in a market. Leave an empty white strip under each panel.",
  celdiriciler={"B": "Metinde en uzun anlatılan futbolu hafta sonuna taşır; antrenmanlar hafta içi.", "C": "Hafta sonunu evde dinlenmekle eşler; metinde televizyon geçmiyor.", "D": "Amcasıyla çıktığını bilir ama yeri deniz kenarı yerine market sanır."},
  ilke="Soru hafta sonunu soruyor; yalnız 'At weekends' ile başlayan cümle yanıtı verir.", veri="'At weekends, I usually go to the seaside with my uncle.' Futbol pazartesi, çarşamba ve cuma.", sonuc="Deniz kenarını gösteren A resmi doğrudur."),
3: dict(karar="onar", celdiriciler={"A": "Salı günkü gitar dersinin metinde geçtiğini fark etmez.", "B": "'Twice a week' sözünü yalnız bir gün sanıp perşembeyi yanlış sayar.", "C": "Mayo simgesini yüzmeyle eşleyemez; cumartesi doğrudur."},
  ilke="Metindeki her gün, planlayıcıdaki aynı günün simgesiyle karşılaştırılır.", veri="Metin: salı ve perşembe gitar, cumartesi yüzme, pazar evde. Planlayıcıda cuma gününde de gitar var.", sonuc="Metinde cuma etkinliği olmadığı için hatalı gün cumadır."),
4: dict(karar="onar", celdiriciler={"A": "Kulübün okulda buluştuğunu okur ama bahçede çalıştığını III ile eşlemez.", "C": "Ayda bir paylaşılan fotoğrafları, kulübün haftalık buluşmasıyla karıştırır.", "D": "'Every Thursday' ifadesinin haftada bir demek olduğunu görmez."},
  ilke="Her öncül, metindeki sıklık ve yer bilgisiyle ayrı ayrı karşılaştırılır.", veri="'Every Thursday' haftada birdir (I). Fotoğraflar ayda bir paylaşılıyor (II yanlış). Üyeler bahçede ağaç dikip çiçek suluyor (III).", sonuc="I ve III doğrudur."),
5: dict(karar="onar", celdiriciler={"A": "Müzik sütununu (7) yanlış okur ya da başka sütunla karıştırır.", "B": "'The least popular' ifadesini en sevilen diye anlar.", "C": "Raporu okumaz; grafikte en uzun sütun spor sütunudur."}),
6: dict(karar="onar", celdiriciler={"A": "Fırına ekmek almaya gitmesini ekmek resmiyle eşleyemez.", "C": "Öğle yemeğini çorba resmiyle eşleyemeyip hatayı burada arar.", "D": "Dedesiyle satrancın öğleden sonra üçte olduğunu kaçırır."},
  ilke="Çizelgedeki her saat, metinde o saatte yapılan işle karşılaştırılır.", veri="8 ekmek, 13 öğle yemeği, 15 satranç uyuyor. Saat 10'da metin bisiklet diyor, çizelge kitap gösteriyor.", sonuc="Hatalı bölüm saat 10'daki resimdir."),
7: dict(karar="onar", **sec("A", "How teenagers spend their summer holidays", [
    ("Why teenagers should go to summer schools", "İlk örneği (yaz okulu) metnin tamamı sanır."),
    ("How teenagers help their families in shops", "Örneklerden birini ana fikir yerine koyar."),
    ("Where teenagers travel with their parents", "Gezi örneğini konu sanır; metinde yer adı da yoktur.")]),
  ilke="Ana fikir, metindeki bütün örnekleri kapsayan cümledir.", veri="Yaz okulu, aileye yardım, gezi ve dinlenme dört ayrı örnektir.", sonuc="Hepsi gençlerin yaz tatilini nasıl geçirdiğini anlatır."),
9: dict(karar="onar", celdiriciler={"A": "'Extra' sözünü spor antrenmanıyla eşler; mesajda oyun provası var.", "C": "Zeynep'in babasının eve bırakmasını birlikte gezme planı sanır.", "D": "Eve arabayla dönülmesinden otobüsün kaçırıldığını çıkarır."}),
11: dict(karar="onar", kok="Kerem's teacher describes his week: \"Kerem never plays computer games on school days. He reads every evening. He rides his bike only at weekends, and he plays football with his friends at school every day.\" The table shows what four boys do on weekdays.\n\n**Which boy in the table is Kerem?**",
  **sec("A", "Boy 1", [
    ("Boy 2", "Okuma ve futbola bakar, okul günlerinde bilgisayar oyunu oynadığını atlar."),
    ("Boy 3", "Bisiklete bindiğini okur, bunun yalnız hafta sonu olduğunu kaçırır."),
    ("Boy 4", "İlk üç sütunu doğrular, futbol sütununa bakmadan karar verir.")]),
  ilke="Öğretmenin dört bilgisi aynı satırda doğrulanmalıdır; tablo yalnız hafta içini gösterir.", veri="Bilgisayar ✗, okuma ✓, bisiklet ✗ (yalnız hafta sonu), futbol ✓.", sonuc="Bu dört bilgi yalnız 1. satırda bulunur.",
  uyaran="tablo", gorsel_islev="Dört çocuğun hafta içi etkinlikleri yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "What do they do on weekdays?", ["", "computer games", "reading", "cycling", "football"], [["Boy 1", "X", "OK", "X", "OK"], ["Boy 2", "OK", "OK", "X", "OK"], ["Boy 3", "X", "X", "OK", "OK"], ["Boy 4", "X", "OK", "X", "X"]], ilk_gen=0.16, renk="sari", H=820)),
13: dict(karar="onar", **sec("A", "She is unhappy because she gets up early on Sundays.", [
    ("She goes to the art course once a week.", "'Every Sunday morning' ifadesinin haftada bir demek olduğunu görmez."),
    ("She often eats with her friends after the course.", "'Usually have lunch' ile 'often eats' eşleşmesini kaçırır."),
    ("She enjoys drawing pictures of animals.", "'I love drawing animals' cümlesinin başka sözlerle verildiğini fark etmez.")]),
  ilke="Şıklar metindeki bilgiyi başka sözlerle verir; metinle çelişen şık aranır.", veri="'I don't like getting up early, but on Sundays I do it happily!'", sonuc="Pelin pazar günü mutlu kalkıyor; A yanlıştır."),
14: dict(karar="onar", **sec("D", "The twins sleep at different times, but they share an evening activity.", [
    ("Cansu is healthier than her brother because she sleeps more than he does.", "Geç yatmayı uzun uyumak sanır; metin sağlık karşılaştırması yapmıyor."),
    ("The twins are very different, so they never spend time together.", "'Very different' ifadesini hiç ortak yanları yok diye genelleştirir."),
    ("Both of the twins get up early and have breakfast together every day.", "Can'ın erken kalkmasını ikisine de yükler; Cansu kahvaltıyı kaçırıyor.")]),
  ilke="Çıkarım, metindeki farkı ve ortak noktayı birlikte kapsamalıdır.", veri="Can onda yatıyor, Cansu geç yatıyor; her akşam köpeği birlikte gezdiriyorlar.", sonuc="Uyku saatleri farklı, akşam etkinlikleri ortaktır."),
16: dict(karar="onar", celdiriciler={"A": "Son adımda geçen yeri haberin ana konusu sanır.", "B": "'Beach' sözcüğünden yüzmeyi çıkarır; haberde yüzen kimse yok.", "D": "'Plastic bags' sözünü toplamak yerine yapmak diye anlar."},
  ilke="Başlık bir ayrıntıyı değil haberin tamamını anlatmalıdır.", veri="Gençler her cumartesi plajda şişe ve poşet topluyor, bunu iki yıldır yapıyor.", sonuc="Haberi en iyi 'Young Beach Cleaners' özetler."),
17: dict(karar="onar", celdiriciler={"A": "'Twice a week' ifadesinin sıklık bildirdiğini fark etmez.", "B": "Besleme, temizlik ve gezdirme bilgilerini iş saymaz.", "C": "Kedi ve köpeklerin duyuruda geçtiğini kaçırır."},
  ilke="Her soru için duyuruda bir yanıt aranır; yanıtı olmayan soru bulunur.", veri="Sıklık: twice a week. İş: feed, clean, walk. Hayvanlar: cats and dogs. Saat bilgisi yok.", sonuc="Mert'in saat kaçta gittiği duyurudan öğrenilemez."),
18: dict(karar="onar", celdiriciler={"A": "'Learn new moves' sözünü duyurunun kural öğrettiği biçiminde anlar.", "B": "Duyuru türlerini ayırt etmez; metinde olumsuz bir söz yok.", "D": "'Friendly games' ifadesini oynanmış bir maçın anlatımı sanır."},
  ilke="Bir duyurunun amacı kullanılan fiillerden anlaşılır.", veri="'Join our Chess Club', 'Beginners are welcome', 'Bring a friend' davet sözleridir.", sonuc="Duyuru öğrencileri kulübe davet ediyor."),
2: dict(karar="yenile", kurgu="KG13", baglam_alani="sabah kürek antrenmanı", neden="1 ile aynı metin ikinci kez soruluyordu", zorluk="orta", uyaran="metin",
  kok="Derya writes about her mornings in the school magazine:\n\"I'm in a rowing team, and our training starts at six in the morning! The lake is twenty minutes from my house by bike. I never leave home without breakfast, and I need half an hour for it. Before breakfast, I get dressed. It takes me only ten minutes.\"\n\n**What is the latest time that Derya can get up for the training?**",
  **sec("C", "5 a.m.", [
    ("5.40 a.m.", "Yalnız 20 dakikalık yolu çıkarır, kahvaltı ve giyinmeyi unutur."),
    ("5.10 a.m.", "Yol ile kahvaltıyı hesaplar, giyinmek için gereken 10 dakikayı atlar."),
    ("5.30 a.m.", "Yalnız yarım saatlik kahvaltıyı çıkarır, yol süresini katmaz.")]),
  ilke="Başlama saatinden geriye doğru bütün hazırlık süreleri çıkarılır.",
  veri="Yol 20 dk + kahvaltı 30 dk + giyinme 10 dk = 60 dk. 6.00 − 1 saat = 5.00.", sonuc="Derya en geç saat 5'te kalkmalıdır."),
8: dict(karar="yenile", kurgu="KG8", baglam_alani="arkadaşa hediye seçimi", neden="E8.2.L1'deki koşan Defne sahnesinin aynısı",
  kok="Class 8/D is buying a present for Ayşe. They want to give her something that she can use in her free time and hasn't got yet. They read her page in the class yearbook.\n\n**Which present is the best one for Ayşe?**",
  **sec("C", "a compass and a map of the forest", [
    ("a new helmet for her bike rides", "Bisiklet ilgisine uyar ama Ayşe'nin üç kaskı olduğunu atlar."),
    ("big headphones for her songs", "'Music' sözcüğünü görür, kuş sesini tercih ettiğini kaçırır."),
    ("a long board game for the family", "Evde oturmayı sevmediğini ('can't sit still') gözden kaçırır.")]),
  ilke="Hediye iki ölçüte uymalıdır: boş zamanında kullanacak ve elinde bulunmayacak.",
  veri="Ormanda bisiklet sürüyor ve sık sık kayboluyor; üç kaskı var; müzik yerine kuş sesini tercih ediyor.", sonuc="Pusula ile orman haritası ihtiyacına en uygun hediyedir.",
  uyaran="belge", gorsel_islev="Ayşe'nin alışkanlıkları yalnız yıllık sayfasındadır.",
  g=lambda y: F.belge(y, "AYŞE TUNA, 14", "I can't sit still at home! Every weekend I ride my bike in the forest with my cousin. We often get lost, but we always find the way back before dinner. I collect helmets: I've got three, and they are all red. People listen to music when they ride, but I prefer the sound of the birds.", boy=38, renk="#6BAA5A")),
10: dict(karar="yenile", kurgu="KG14", baglam_alani="kitap karakteri tanıtımı", neden="'couch potato' E8.2.L1'de de soruluyor",
  kok="Deniz writes about a character in a teen novel:\n\"Tolga is a real snob. He looks at the label on your jacket before he says hello to you. He never sits with students who wear cheap trainers, and he tells everybody the price of his watch.\"\n\n**What does \"snob\" mean in Deniz's text?**",
  **sec("D", "someone who thinks rich people are better than others", [
    ("someone who gives expensive presents to his friends", "Fiyat ve markaları cömertlikle eşler; Tolga kimseye bir şey vermiyor."),
    ("someone who doesn't like spending money on clothes", "Fiyat söylemesini tutumlu olmasıyla açıklar; tersine pahalı şeylerle övünüyor."),
    ("someone who makes and sells his own watches", "'Price of his watch' sözünü satıcılık sanır.")]),
  ilke="Bilinmeyen sözcüğün anlamı, onu örnekleyen davranışların ortak yanından çıkarılır.",
  veri="Etikete bakıp selam vermek, ucuz ayakkabı giyenle oturmamak, saatinin fiyatını söylemek.", sonuc="Ortak yan: insanlara parasına göre değer vermek."),
12: dict(karar="yenile", kurgu="KG8", baglam_alani="uyku önerileri", neden="resme bakıp cümle seçmek metin okutmuyordu", zorluk="orta",
  kok="A health magazine gives this advice to teenagers: \"Sleep for at least eight hours. Don't eat anything in the last hour before bed, and turn off your phone one hour before you go to bed.\" The table shows the evenings of four students.\n\n**Who follows all of the advice?**",
  **sec("C", "Nehir", [
    ("Arda", "Atıştırma ve telefon saatlerine bakar, 7 saat uyuduğunu hesaplamaz."),
    ("Lale", "Uyku süresine bakar, telefonu yatmadan 10 dakika önce kapattığını atlar."),
    ("Ozan", "Uyku ve telefona bakar, yatmadan 15 dakika önce yediğini görmez.")]),
  ilke="Üç öneri her satırda ayrı ayrı sınanır: en az 8 saat uyku, son 1 saatte yemek yok, telefon 1 saat önce kapalı.",
  veri="Nehir 22.00–6.30 = 8,5 saat; son atıştırma 20.30; telefon 20.45.", sonuc="Üç öneriye de uyan öğrenci Nehir'dir.",
  uyaran="tablo", gorsel_islev="Öğrencilerin saatleri yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "Four students' evenings", ["", "Last snack", "Phone off", "Goes to bed", "Gets up"], [["Arda", "9 p.m.", "10 p.m.", "11.30 p.m.", "6.30 a.m."], ["Lale", "8 p.m.", "9.50 p.m.", "10 p.m.", "7 a.m."], ["Nehir", "8.30 p.m.", "8.45 p.m.", "10 p.m.", "6.30 a.m."], ["Ozan", "9.15 p.m.", "8 p.m.", "9.30 p.m.", "6.30 a.m."]], ilk_gen=0.16, renk="mor", H=820)),
15: dict(karar="yenile", kurgu="KG15", baglam_alani="akıllı saatin adım grafiği", neden="ders adını simgeyle eşlemek tek adımdı", zorluk="orta",
  kok="Baran has a smart watch that counts his steps. He writes about his Tuesdays: \"I walk to school, and then I sit in lessons most of the day. The only time that I really run is my basketball training. After dinner, I walk my dog.\" The graph shows his steps at four different times of last Tuesday.\n\n**What was Baran doing between 8 and 9 p.m.?**",
  **sec("B", "walking his dog", [
    ("walking to school", "8–9 a.m. ile 8–9 p.m. sütunlarını karıştırır."),
    ("training with his team", "Bu sütunu en uzun sütun sanır; en çok adım 16–17 arasındadır."),
    ("sitting in a lesson", "Adım sayısının az olmadığını ve okulun bittiğini atlar.")]),
  ilke="Grafikteki saat ve adım sayısı, metindeki etkinlik sırasıyla birleştirilir.",
  veri="20–21 arası akşam yemeğinden sonradır; 2400 adım yürüyüşe uyar. En uzun sütun (5400) antrenmandır.", sonuc="Baran köpeğini gezdiriyordu.",
  uyaran="grafik", gorsel_islev="Adım sayıları ve saatler yalnız grafiktedir.",
  g=lambda y: K8.cubuk(y, "Baran's steps last Tuesday", ["8–9 a.m.", "12–1 p.m.", "4–5 p.m.", "8–9 p.m."], [1800, 600, 5400, 2400], 6000, 600, y_adi="Number of steps", renk="yesil", H=900)),
19: dict(karar="yenile", kurgu="KG1", baglam_alani="çalgı çalışma süresi", neden="3 ve 6 ile aynı saat karşılaştırması; resim süstü", uyaran="belge", gorsel_islev="İki öğrencinin çalışma düzeni yalnız kartlardadır.",
  g=lambda y: K8.kartlar(y, [("Irmak", "elif", "I play the violin. I practise for half an hour every day, but never on Sundays."), ("Ozan", "ikon:piyano_dik", "I play the piano. I practise on Tuesdays, Thursdays and Saturdays, for an hour each time.")], sutun=2, etiket=False, boy=40),
  kok="Two students write about their music practice for a class project.\n\n**Which of the following is correct according to the project?**",
  **sec("A", "They practise for the same total time every week.", [
    ("Irmak practises for a longer time every week.", "Gün sayısının çok olmasını toplam sürenin de çok olması sanır."),
    ("Ozan practises for a longer time every week.", "Bir saati yarım saatle karşılaştırır, gün sayısını hesaba katmaz."),
    ("They practise on the same number of days a week.", "Toplam süreler eşit diye gün sayılarının da eşit olduğunu düşünür.")]),
  ilke="Haftalık toplam, gün sayısı ile bir günlük sürenin çarpımıdır.",
  veri="Irmak: 6 gün × 30 dakika = 3 saat. Ozan: 3 gün × 1 saat = 3 saat.", sonuc="Haftalık toplam çalışma süreleri eşittir."),
}
O = {
1: dict(karar="onar", kurgu="KG15", parts=[
  ("Write when and where the club meets.", "Every Friday at 4 p.m. in the school garden.", 2, (1, "Yalnız zamanı ya da yalnız yeri yazan cevap 1 puan alır.")),
  ("Write TWO things that the members do in the club.", "They plant trees and grow vegetables.", 2, (1, "Etkinliklerden yalnız birini yazan cevap 1 puan alır.")),
  ("Defne never plants flowers at home, and she thinks she can't join the club. Decide if she is right. Use a sentence from the notice.", "She isn't right, because the notice says, \"Everyone is welcome!\"", 3, (1, "\"She isn't right\" yazıp duyurudan kanıt göstermeyen cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG3", parts=[
  ("Write what Baran does every morning before school.", "He walks his dog (Karabaş).", 1, None),
  ("Compare how often Baran plays volleyball and goes to the cinema. Write one sentence.", "He usually plays volleyball after school, but he goes to the cinema only once a month.", 3, (2, "Yalnız birinin sıklığını doğru yazan cevap 2 puan alır.")),
  ("Write a message to Baran. Tell him ONE thing that you do regularly and ask him ONE question about his routine.", "I also play volleyball twice a week. What time do you get up on school days?", 4, (2, "Yalnız kendi alışkanlığını yazan ya da yalnız soru soran cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG1", parts=[
  ("Write what the teenagers in the writer's class have in common.", "Their weekdays are similar. They get up early, go to school and do homework.", 2, (1, "\"Weekdays\" sözünü yazıp hiçbir örnek vermeyen cevap 1 puan alır.")),
  ("Write THREE different weekend activities from the text.", "Doing sports, visiting relatives, working in the family's shop, reading, drawing comics (üçü).", 3, (2, "İki etkinlik yazan cevap 2, bir etkinlik yazan cevap 1 puan alır.")),
  ("Decide if your weekends are more like the writer's or more like the others'. Give an example.", "My weekends are more like the writer's, because I usually read and stay at home.", 3, (1, "Karşılaştırmayı yazıp kendi yaşamından örnek vermeyen cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the day with the lowest number and explain why.", "Wednesday, because the class had a screen-free day.", 2, (1, "Yalnız günü yazan cevap 1 puan alır.")),
  ("Calculate how many hours more they used screens at the weekend than on Monday and Tuesday together. Use the graph.", "Seven hours. 7 + 6 = 13, 3 + 3 = 6 and 13 − 6 = 7.", 3, (2, "Dört günün değerini doğru okuyup farkı yanlış bulan cevap 2 puan alır.")),
  ("The class wants another screen-free day. Choose the best day for it and give a reason from the graph.", "Saturday, because they use screens the most on that day.", 3, (1, "Bir gün seçip grafikten gerekçe göstermeyen cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG1", istem="Two equal panels side by side with thin borders. Left panel: early morning on a farm, a 14-year-old girl with light brown hair and rubber boots gives hay to a brown horse in front of a red barn. Right panel: a 14-year-old boy with short black hair and a backpack stands on a metro platform in a big city while a metro train arrives. Leave an empty white strip under each panel. No clocks.",
  parts=[
  ("Write which picture shows Gizem's morning. Explain your choice with her words.", "Picture I. She says, \"I live on a farm\" and \"I help with the animals\".", 2, (1, "Yalnız resmi seçen cevap 1 puan alır.")),
  ("Write TWO differences between Gizem's life and Sarp's life.", "Gizem lives on a farm, but Sarp lives in a big city. Gizem helps with the animals, but Sarp goes to a coding course.", 4, (2, "Yalnız bir farkı iki kişiyi de anarak yazan cevap 2 puan alır.")),
  ("Sarp is going to stay with Gizem for a weekend. Write ONE thing that will be difficult for him and explain why.", "Getting up at six may be difficult, because he isn't used to farm life.", 3, (1, "Zorluğu yazıp nedenini açıklamayan cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
import kart8 as _k8
def _portre(ad, cx, cy, d, zemin=None):   # kart8.avatar çocukların başını gözden kesiyordu
    if ad is None or ad.startswith("ikon:"): return _eski(ad, cx, cy, d, zemin)
    F_ = F; c = f"por_{ad}_{int(cx)}_{int(cy)}"
    return (F_.circle(cx, cy, d / 2, zemin or F_.P["acik_sari"], sw=2.5) + f'<clipPath id="{c}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{d / 2 - 2:.1f}"/></clipPath><g clip-path="url(#{c})">'
            + F_.K.kisi(ad, "on_duz", cx, cy + d * 1.62, d * 2.02) + "</g>" + F_.circle(cx, cy, d / 2, "none", sw=2.5))
_eski = getattr(_k8.avatar, "asil", _k8.avatar); _portre.asil = _eski; _k8.avatar = _portre
