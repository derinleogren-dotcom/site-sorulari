# İngilizce 7 · E7.3.W1
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, zorluk=None, tip=None, istem=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran,
             gorsel_kaynak=None, cizim_tarif=None, tip=tip or ("Görselli · " if g else "Bağlam · ") + alan, kok_tipi="olumlu", **k)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    if zorluk: d["zorluk"] = zorluk
    if istem: d["istem"] = istem
    return d
def onar(a, b, c, harf, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = []
BO = []
T = {
1: onar("Tarihi doğru yazar ama geniş zaman ve tren kullanır; notta otobüs vardır.", "Yanlış yılı ve şehri yazar; notta Ankara ve 2026 vardır.", "Yapılmış bir geziyi gelecek planı gibi yazar.", "C",
  secenekler=["On 10 October 2026, our class goes to Anıtkabir by train.", "Last year, our class visited an old museum in İzmir by bus.", "On 10 October 2026, our class went to Anıtkabir by bus.", "Tomorrow our class is going to visit Anıtkabir by bus."],
  sonuc="Notlardaki tarih, yer ve ulaşım bilgisini geçmiş zamanla veren cümle C'dir."),
2: yen("KG8", "okul hemşiresinin kaza raporu", "1, 4, 12 ve O1 ile aynı gezi notu tablosu",
  "Something happened in the school gym, and the school nurse has to write a short report. The headteacher gives her this checklist.\n\n**Which report follows the checklist?**",
  sec("D", "Arda fell in the gym on Monday at 10 a.m. His leg hurt. I put ice on it.", [
    ("Arda fell in the gym on Monday at 10 a.m. His leg hurt. He is in class 7-C.", "Hemşirenin ne yaptığını yazmaz, yerine sınıfını ekler."),
    ("Arda fell and hurt his leg on Monday at 10 a.m. I put ice on it for a while.", "Olayın nerede olduğunu yazmayı unutur."),
    ("Arda falls in the gym on Mondays at 10 a.m. His leg hurts. I put ice on it.", "Olmuş bir olayı alışkanlık gibi geniş zamanla yazar.")]),
  "Kontrol listesindeki her madde raporda tek tek aranır.", "When: Monday, 10 a.m.; where: in the gym; what happened: fell, leg hurt; help: ice; past tense.", "Bütün maddeleri karşılayan rapor D'dir.",
  lambda y: F.afis(y, "ACCIDENT REPORT · CHECKLIST", ["When and where was it?", "What happened?", "How did you help?", "Use the past tense."], ana_ikon="eski_kitap", renk="#C0392B", boy=44), "kontrol listesi", "Raporda bulunması gereken bilgiler yalnız listededir.", "zor"),
3: onar("İki fiili de geniş zamanda bırakır; olay geçen cuma olmuştur.", "İlk fiili geçmişe çevirir, ikincisini geniş zamanda unutur.", "Düzensiz 'meet' fiiline -ed ekler.", "D",
  veri="'Last Friday' geçmişi gösterir: meet → met (düzensiz), talk → talked (düzenli)."),
4: onar("Raporun giriş cümlesi yerine rehberli turla başlar.", "Öğle yemeğini 09.30'daki turdan önceye koyar.", "Okula dönüşü öğle yemeğinden önce yazar.", "A"),
5: yen("KG15", "fasulye deneyi raporu", "17 ve O3 ile aynı yaşam zaman çizelgesi",
  "Defne planted a bean for the science project. She measured the plant on different days and wrote the results in a table. Now she is writing her report.\n\n**Which sentence is correct for Defne's report?**",
  sec("D", "The plant grew eight centimetres between 15 May and 22 May.", [
    ("The plant was fourteen centimetres tall on 15 May.", "Son ölçümü bir önceki tarihin yanına yazar."),
    ("The first leaf came out three days after 3 May.", "3 Mayıs ile 8 Mayıs arasını beş yerine üç gün sayar."),
    ("The plant grows six centimetres every week.", "Tek bir ölçümü genelleyip geniş zamanla yazar.")]),
  "Rapor cümlesi tablodaki iki ölçümle ve geçmiş zamanla uyumlu olmalıdır.", "15 May: 6 cm; 22 May: 14 cm → 14 − 6 = 8 cm.", "Bitki bu iki tarih arasında 8 cm uzadı; fiil 'grew' geçmiş zamandadır.",
  lambda y: F.tablo(y, "MY BEAN PLANT", ["Date", "What happened?"], [["3 May", "I planted the bean."], ["8 May", "The first leaf came out."], ["15 May", "6 cm"], ["22 May", "14 cm"]], renk="#4C8C2B", boy=42), "tablo", "Tarihler ve ölçümler yalnız deney tablosundadır."),
6: onar("'Was' fiilinin 'yesterday' ile doğru kullanıldığını görmez.", "'Won' fiilinin 'win'in doğru geçmişi olduğunu bilmez.", "'Everybody' tekil sayıldığı için 'was' doğrudur; bunu hata sanır.", "B",
  secenekler=["Sentence I", "Sentence II", "Sentence III", "Sentence IV"],
  veri="Rapor 'Yesterday' ile başlar; II. cümlede 'run' yerine 'ran' yazılmalıdır: We ran in the morning."),
7: onar("Fotoğraflarda spor yokken bahçedeki sınıfı spor yapıyor sanır.", "Fotoğraflarda deniz ya da plaj bulunmadığını görmez.", "Bir tarif metninin başlığını gezi raporuna koyar.", "B"),
8: onar("Karşıtlık olan yerde neden bildiren bağlaç kullanır.", "'So'yu bir sonraki cümlede görür; burada sonuç değil engel vardır.", "İki cümleyi yalnız ekler; istek ile engel arasındaki karşıtlığı görmez.", "A",
  veri="Kemikleri görmek istediler (istek), o bölüm kapalıydı (engel); iki bilgi birbirine karşıttır."),
9: onar("Tarihi bulur, 'celebrated' ve 'sang' fiillerine bakmaz.", "Şiiri Kerem'in okuduğunu sanır; metinde 'My sister' yazar.", "Üç cümleyi de doğru sayar, şiiri kimin okuduğunu denetlemez.", "C"),
10: yen("KG18", "sahil temizliği raporu", "20 ile aynı dört günlük ziyaretçi grafiği",
  "Elif is writing a report about a day at the beach for the school website:\n\n<i>Last Saturday, forty students from our school went to the beach to clean it. ______ So our clean-up day was a great success!</i>\n\n**Which sentence supports the last sentence of the report?**",
  sec("A", "We collected sixty bags of rubbish in two hours.", [("We met in front of the school at nine o'clock.", "Buluşma saatini verir; günün başarılı geçtiğini göstermez."), ("We wore blue T-shirts and yellow hats that day.", "Giysileri anlatır; yapılan işin sonucunu göstermez."), ("We want to go to a different beach next year.", "Gelecek planını yazar; o günün başarısına kanıt olmaz.")]),
  "'So' ile başlayan yargıdan önce, o yargıyı kanıtlayan bir sonuç yazılmalıdır.", "Amaç: sahili temizlemek. Başarının kanıtı toplanan çöp miktarıdır.", "Destekleyen cümle A'dır."),
11: yen("KG17", "robot yarışı raporu", "4 ile aynı 'First – Then – Finally' sıralaması",
  "Ece writes a report about the robot competition, but a sentence is missing:\n\n<i>Yesterday our robot was in the final race. In the middle of the race, it suddenly stopped. ______ After that, it started to move again and finished third.</i>\n\n**Which sentence completes Ece's report?**",
  sec("C", "We changed its battery in one minute.", [("We built it in the school lab last winter.", "Yarıştan önceki yapım sürecini araya koyar."), ("We got a small cup and took a photo.", "Yarış bittikten sonraki olayı yarışın ortasına yazar."), ("We are going to build a faster robot.", "Geçmiş olaylar arasına bir gelecek planı koyar.")]),
  "Boşluk, robotun durması ile yeniden çalışması arasındaki olayı ister.", "It suddenly stopped → ? → After that, it started to move again. Araya çözüm gelmelidir.", "Pili değiştirmek robotun yeniden çalışmasını açıklar."),
12: yen("KG4", "kız takımının maç raporu", "1, 4 ve O1 ile aynı gezi notu tablosu",
  "Ali wrote a report about the football match for the school newspaper. Then he checked it with the match card.\n\n<i>(I) Last Friday, our girls won the match 3–2. (II) Ece scored the first goal of the match. (III) Ada scored two goals. (IV) 240 people watched the match.</i>\n\n**Which sentence should Ali correct?**",
  sec("B", "Sentence II", [("Sentence I", "Kendi takımının üç, öteki takımın iki golünü yanlış sayar."), ("Sentence III", "Ada'nın iki ayrı dakikada attığı golleri görmez."), ("Sentence IV", "İzleyici sayısının kartta da 240 olduğunu görmez.")]),
  "Rapordaki her bilgi maç kartındaki satırla karşılaştırılır; dakikalar golün sırasını gösterir.", "Goller: Ada 12', Ece 30', Ada 58'. Öteki takım: 20', 44'. İlk gol 12. dakikada Ada'nındır.", "Düzeltilmesi gereken cümle II'dir.",
  lambda y: F.afis(y, "MATCH CARD · Girls' Football", [("Score", "Our School 3 – 2 Lake School"), ("Our goals", "Ada 12', Ece 30', Ada 58'"), ("Their goals", "Su 20', Ela 44'"), ("People", "240")], renk="#2E7D32", boy=42), "maç kartı", "Gollerin dakikaları ve izleyici sayısı yalnız maç kartındadır."),
13: onar("Tekil 'weather' ile çoğul, çoğul 'students' ile tekil fiil kullanır.", "Geçen cumayı şimdiki 'is / are' ile anlatır.", "Çoğul olan 'students' için de 'was' yazar.", "B",
  veri="Weather tekildir: was. Students çoğuldur: were. 'Last Friday' ikisini de geçmişe taşır."),
14: yen("KG7", "yoldaki ağaç", "7 ile aynı müze gezisi ve heykel",
  "Zehra sends this message to her friend in the morning. The next day, she writes about it in her report for the school newspaper.\n\n**Which sentence is correct for Zehra's report?**",
  sec("D", "Yesterday a tree fell on Lake Road, so our bus came an hour late.", [
    ("Now there is a tree on Lake Road, so our bus is an hour late.", "Mesajdaki şimdiki durumu ertesi gün de aynen yazar."),
    ("Yesterday a tree fell on Lake Road, so our bus came an hour early.", "Geçmiş zamanı kurar, 'late' yerine 'early' yazar."),
    ("Yesterday our bus fell on Lake Road, so the tree was an hour late.", "Olaydaki ağaç ile otobüsün yerini değiştirir.")]),
  "Mesajdaki şimdiki olay ertesi gün rapora 'yesterday' ve geçmiş zamanla aktarılır.", "Mesaj: a tree is on Lake Road; 'the bus is an hour late'.", "Bilgiyi ve zamanı doğru aktaran cümle D'dir.",
  lambda y: F.sohbet(y, "Zehra", [("Zehra", "sol", "Look at Lake Road! There is a big tree on the road. I think it fell this morning.", "07:40"), ("Bora", "sag", "Oh no! Where is the school bus?", "07:42"), ("Zehra", "sol", "It's here now, but it's an hour late!", "08:35")], boy=40, renk="#546E7A"), "mesaj", "Olayın ayrıntıları yalnız telefon mesajlarındadır."),
15: onar("Yılları doğru yazar ama ölen birini geniş zamanla anlatır.", "Doğum ve ölüm yıllarının yerini değiştirir.", "Notlarda bulunmayan bir meslek ve şehir yazar.", "B",
  secenekler=["Barış Manço is born in İstanbul in 1943. He is a singer and a TV presenter. He dies in 1999.", "Barış Manço was born in İstanbul in 1943. He was a singer and a TV presenter. He died in 1999.", "Barış Manço was born in İstanbul in 1999. He was a singer and a TV presenter. He died in 1943.", "Barış Manço was born in Bursa in 1943. He was a pilot and a TV presenter. He died in 1999."],
  sonuc="Bütün bilgileri doğru ve geçmiş zamanla veren rapor B'dir."),
16: onar("'Didn't' geldiği hâlde fiili geçmiş biçimde bırakır.", "Olumsuz cümlede 'did' yardımcı fiilini unutur.", "Geçmiş olay için 'don't' kullanır, fiili de geçmişte bırakır.", "C",
  kok="Can wrote in his report: \"We visited the art gallery.\" His friend Yusuf was in the other group. His group went to the park, and he writes about them.\n\n**Which negative sentence is correct for Yusuf's report?**",
  veri="Olumsuz geçmiş: we + didn't + visit. 'Did' geçmişi gösterdiği için fiil -ed almaz.", sonuc="We didn't visit the art gallery."),
17: yen("KG2", "taslaktan gazeteye", "5 ve O3 ile aynı yaşam zaman çizelgesi",
  "Ali wrote this report and sent it to the school newspaper:\n\n<i>On Friday, 8 May, class 7-A planted fifty trees near the lake. The weather was cold, but everybody was happy.</i>\n\nThe editor changed some words. She also corrected one piece of information. This is the report in the newspaper.\n\n**Which information did the editor change?**",
  sec("D", "the number of the trees", [("the date of the event", "Günün ve tarihin yalnız yerinin değiştiğini görmez."), ("the feelings of the students", "'Nobody was unhappy' ile 'everybody was happy' cümlelerini farklı sanır."), ("the place of the event", "'By the lake' ile 'near the lake' ifadelerini farklı yer sanır.")]),
  "Sözcükler değişse de bilgi aynı kalabilir; her bilgi iki metinde karşılaştırılır.", "Tarih: 8 May, Friday (aynı); yer: near/by the lake (aynı); duygu: happy (aynı); ağaç: fifty → fifteen.", "Değişen bilgi ağaç sayısıdır.",
  lambda y: F.belge(y, "A Cold Friday by the Lake", "Class 7-A planted fifteen trees by the lake on 8 May. It was a cold Friday, but nobody was unhappy.", ust="SCHOOL NEWS · May", boy=42, renk="#2F6B3C"), "gazete", "Raporun yayımlanan biçimi yalnız gazete kesiğindedir.", "zor"),
18: onar("Müzikle ilgili kişisel görüş yazar; ne zaman ve nerede yoktur.", "Afişteki günü ve yeri yanlış aktarır.", "Olmuş bir olayın raporuna davet sorusuyla başlar.", "A",
  secenekler=["Last Wednesday, our school had a concert in the main hall.", "I like music very much, and I sometimes play the piano.", "Last Friday, our school had a concert in the garden.", "Will you come to our school concert on Wednesday?"]),
19: onar("'Where' sorusunun yanıtını yazar; öğretmen zamanı istemiştir.", "Duygu bilgisi ekler; notta istenen bu değildir.", "Olayda kimlerin olduğunu yazar; zamanı yine eksik kalır.", "C",
  veri="Öğretmenin notundaki WHEN sözcüğü zaman ister; gün, ay ve yıl yalnız 'on 3 March 2026' ifadesindedir."),
20: onar("En yüksek sütuna bakmaz; en kalabalık gün çarşambadır.", "En kısa sütunu en kalabalık gün sanır.", "Salı 45 ile çarşamba 80 sayılarını eşit sanır.", "A"),
}
O = {
1: dict(karar="onar", kurgu="KG7", parts=[
  ("Write a short report about the trip with three sentences. Use Yusuf's notes.", "On 2 May 2026, our class went to Kapadokya by bus. We visited an underground city and watched the balloons. We felt excited and happy.", 6, (4, "Notlardan üç bilgiyi geçmiş zamanla aktarıp tarihi ya da duyguyu atlayan rapor 4 puan alır.")),
  ("Choose the best title for the report: \"My Bus\", \"Balloons in the Morning Sky\" or \"How to Cook\". Explain your choice.", "\"Balloons in the Morning Sky\" is the best because we watched the balloons in Kapadokya.", 4, (2, "Uygun başlığı seçip rapordaki bir bilgiyle açıklamayan cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG4", parts=[
  ("Write the past forms of the verbs for (1), (2) and (3).", "(1) went, (2) saw, (3) bought", 6, (4, "Üç fiilden yalnız ikisinin geçmiş biçimini doğru yazan cevap 4 puan alır.")),
  ("The report has no sentence about feelings. Write a last sentence about their feelings and give a reason.", "We were very happy because the baby giraffes were so cute.", 4, (2, "Duyguyu geçmiş zamanla yazıp neden eklemeyen cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG15", parts=[
  ("Write a short biography of Oya Tan with three sentences. Use the timeline.", "Oya Tan was born in Eskişehir in 1975. She started music school in 1984. She gave her first concert in 1993.", 6, (4, "Çizelgedeki olaylardan yalnız ikisini doğru yıl ve geçmiş zamanla yazan cevap 4 puan alır.")),
  ("A student writes, \"Oya gave her first concert in Vienna.\" Decide if you can write this in the biography. Explain with the years.", "I can't write it because she gave her first concert in 1993, but she moved to Vienna in 2001.", 4, (2, "Yazılamayacağını söyleyip 1993 ile 2001 yıllarını karşılaştırmayan cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG4", parts=[
  ("Correct this sentence: \"Yesterday we go to the cinema.\"", "Yesterday we went to the cinema.", 2, None),
  ("Correct this sentence: \"The film were very funny.\"", "The film was very funny.", 2, None),
  ("Correct this sentence and explain the mistake: \"We didn't liked the popcorn.\"", "We didn't like the popcorn. After \"didn't\", the verb has no \"-ed\".", 4, (2, "Cümleyi düzeltip hatanın nedenini yazmayan cevap 2 puan alır.")),
  ("Write one more sentence for Ece's report about the end of the evening.", "In the end, we walked home and talked about the film.", 2, (1, "Anlamı uygun ama fiili geçmiş zamanda olmayan cümle 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG8", parts=[
  ("Write a short report about a school event with four sentences. Write when and where it was, what happened and how people felt.", "Our school had a chess day on 6 March. It was in the library. Sixty students played, and Deniz won the cup. Everybody was excited.", 7, (4, "Dört bilgiden ikisini ya da üçünü geçmiş zamanla yazan rapor 4 puan alır.")),
  ("Choose one sentence from your report that readers must know first. Explain why.", "\"Our school had a chess day on 6 March\" because readers must know the event and the date first.", 3, (1, "Bir cümle seçip okur açısından nedenini yazmayan cevap 1 puan alır."))]),
}
