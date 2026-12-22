# İngilizce 5 · Tema 4 · Sözcük
KN = {"KG1": "Karşılaştırma", "KG2": "Değişen ve değişmeyen", "KG3": "Çıkarım", "KG4": "Hatayı bulma", "KG5": "Koşul değişince", "KG6": "Sonuçtan başa", "KG7": "Temsil değiştirme",
      "KG8": "Ölçütlere göre karar", "KG9": "Gerekli bilgi", "KG10": "Çürüten örnek", "KG13": "Sınır koşulu", "KG14": "Kuralı uygulama", "KG15": "İki kaynağı birleştirme", "KG17": "Neden-sonuç", "KG18": "Kanıt seçme"}
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, beceri=alan, tip=KN[kurgu], neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran, baglam=True, kok_tipi="olumlu",
             belge=None, tablo=None, secenek_sutun=None, uzun_sikli=max(len(x) for x in s["secenekler"]) > 60)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    d.update(k); return d
def onar(harf, a, b, c, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [2, 7, 15, 20]
BO = []
T = {
1: yen("KG3", "hobi dükkânından alışveriş", "tek ikonla çözülüyordu; 16 ile aynı kartlar",
  "Aunt Zeliha has got a new hobby. Yesterday was her first day, and this is her shopping list.\n\n**What is Aunt Zeliha's hobby?**",
  sec("C", "painting", [
    ("gardening", "'Water' sözcüğüne bakar; çiçekle ilgili bir şey yoktur."),
    ("knitting", "Renkleri yün rengi sanır; listede yün ya da şiş yoktur."),
    ("cooking", "Suyu ve bardağı mutfakla ilişkilendirir, fırçaları atlar.")]),
  "Hobi, listedeki eşyaların ortak kullanımından çıkarılır.", "Fırça, boya, büyük kâğıt ve su bardağı birlikte resim yaparken kullanılır.", "Teyzenin yeni hobisi resim yapmaktır.",
  lambda y: F.belge(y, "Shopping List", "- five brushes\n- red, blue and yellow paint\n- big white paper\n- a glass for water", boy=44), "belge", "Alınan eşyalar yalnız listededir."),
3: onar("A", "'Brother' ve 'His' sözcüklerine bakmaz, kadın akrabayı seçer.", "Annenin kardeşi ile annenin babasını karıştırır.", "Dayının çocukları ile dayının kendisini karıştırır.",
  veri="Metin: 'My mother's brother', 'His name is Murat'; kartlarda Murat, Leyla'nın erkek kardeşidir.", sonuc="Boşluğa 'uncle' gelir."),
4: yen("KG8", "meslek bilmecesi", "şeritte olmayan etkinliği bulma; tek bakışta seçiliyordu",
  "Berk plays a word game with his family. He reads the clues:\n\n• This person works with animals.\n• This person has got a lot of medicine.\n• People visit this person when their cats are ill.\n\n**Who is this person?**",
  sec("D", "a vet", [
    ("a farmer", "Yalnız ilk ipucuna bakar; çiftçi hasta kedileri iyileştirmez."),
    ("a nurse", "Yalnız ilaç ipucuna bakar; hemşire insanlarla çalışır."),
    ("a chef", "Mesleğin anlamını bilmez; aşçı mutfakta yemek yapar.")]),
  "Aranan sözcük bütün ipuçlarına birden uymalıdır.", "Hayvan + ilaç + hasta kedi → vet (veteriner).", "Bilmecenin cevabı 'a vet'tir."),
5: yen("KG14", "aile sözcüğü çiftleri", "boşluk tek sözcükle doluyordu, çeldiriciler anlamsızdı",
  "Naz makes a word table about families. There is a rule for each row.\n\n**Which word completes Naz's table?**",
  sec("B", "daughter", [
    ("sister", "Kadın akraba seçer ama 'sister' 'brother' ile çift olur."),
    ("cousin", "Kız ve erkek için ortak kullanılan sözcüğü seçer."),
    ("child", "'Son' ile yakın anlamı seçer; sözcük kız olduğunu göstermez.")]),
  "Her satırda erkek ve kadın için aynı yakınlığı bildiren iki sözcük vardır.", "father–mother, uncle–aunt, grandfather–grandmother → son–daughter", "Boş kutuya 'daughter' gelir.",
  lambda y: K8.tablo(y, "FAMILY WORDS", ["He is my …", "She is my …"], [["father", "mother"], ["uncle", "aunt"], ["grandfather", "grandmother"], ["son", "?"]], ilk_gen=0.5, renk="mor", H=740), "tablo", "Satırların kuralı yalnız tablodan çıkarılır."),
6: onar("D", "Bulaşık sütununa bakar; babanın yeri de sildiğini atlar.", "'He' zamirine bakmaz, kadın aile üyesini seçer.", "'He' zamirini kaçırır; büyükanne için 'she' kullanılır."),
8: onar("D", "Baba daha eve gelmeden yemek yedirir.", "Yemeği yatma saatinden sonraya koyar.", "Günün son işi olan yatmayı başa koyar."),
9: onar("B", "En yüksek sütun yerine ikinci sütunu okur.", "Üçüncü sıradaki sütunu en yüksek sanır.", "En kısa sütunu en sevilen hobi sanır.",
  veri="Bahçe işi 9, örgü 7, bisiklet 5, satranç 3; en uzun sütun bahçe işinindir.", sonuc="En sevilen hobi 'gardening'dir."),
10: yen("KG7", "büyükannenin haftalık takvimi", "9 ile aynı anket verisi ikinci kez soruluyordu",
  "Grandma is seventy, and she is very active. This is her calendar.\n\n**How often does Grandma do yoga?**",
  sec("B", "twice a week", [
    ("once a week", "Pazartesiyi görür, perşembe günkü yogayı atlar."),
    ("three times a week", "Yüzmeyi de yoga gibi sayar, üç güne ulaşır."),
    ("every day", "Takvimin her gününü yoga günü sanır.")]),
  "Takvimdeki gün sayısı sıklık ifadesine çevrilir: iki gün = twice a week.", "Yoga: pazartesi ve perşembe → 2 gün.", "Büyükanne haftada iki kez yoga yapar.",
  lambda y: K8.tablo(y, "GRANDMA'S WEEK", ["Day", "Activity"], [["Monday", "yoga"], ["Tuesday", "shopping"], ["Wednesday", "swimming"], ["Thursday", "yoga"], ["Friday", "gardening"]], ilk_gen=0.4, renk="yesil", H=820), "tablo", "Yoga günleri yalnız takvimdedir."),
11: onar("D", "Ayşe'nin Can'ın annesi olduğunu görmez, teyze sanır.", "I'i denetlemez, kuzen Mert'i ise atlar.", "Ayşe'yi teyze sayıp üç ifadeyi de doğru bulur."),
12: yen("KG2", "sözcük grupları", "11. sorunun soy ağacına bağlıydı; görsel bu soruda yoktu",
  "Toprak puts his new words into four groups. One word is in the wrong group.\n\n**Which word is in the wrong group?**",
  sec("C", "watch TV", [
    ("nephew", "Anlamını bilmediği sözcüğü yanlış sanır; aile sözcüğüdür."),
    ("chef", "Aşçıyı yemek pişirme işiyle karıştırır; meslektir."),
    ("fishing", "Balık tutmayı iş sanır; boş zaman etkinliğidir.")]),
  "Bir gruptaki sözcüklerin ortak özelliği aranır; uymayan sözcük yanlış gruptadır.", "Housework = ev işi: wash the dishes, clean the floor. 'Watch TV' ise dinlenmedir.", "Yanlış gruptaki ifade 'watch TV'dir.",
  lambda y: K8.ekran(y, "MY WORD GROUPS", [("Family", "aunt, nephew, son"), ("Jobs", "nurse, chef, pilot"), ("Housework", "wash the dishes, watch TV, clean the floor"), ("Hobbies", "chess, fishing, painting")], H=820), "tablo", "Sözcüklerin hangi grupta olduğu yalnız tablodadır."),
13: onar("C", "'Plays tennis' eşdizimini hatalı sanır; kullanım doğrudur.", "'Reads novels' ifadesini tanımaz; kullanım doğrudur.", "'Goes swimming' yapısını hatalı sanır; kullanım doğrudur.",
  veri="III. cümlede 'plays a cake' yazıyor; pasta için 'makes' ya da 'bakes' kullanılır.", sonuc="Yanlış sözcük III. cümlededir."),
14: yen("KG17", "fırıncı annenin uykusu", "doğru şık, ötekiler çelişkili ya da hatalı olduğu için bulunuyordu",
  "Rana writes about her mother:\n\n<i>\"My mum is a baker. She goes to bed at midnight and gets up at four. On Sundays, she falls asleep on the sofa after breakfast. She is always ______.\"</i>\n\n**Which word completes the text?**",
  sec("D", "tired", [
    ("hungry", "'Baker' ve 'breakfast' sözcüklerine bakar, uyku ipuçlarını atlar."),
    ("angry", "Yoğun çalışan birinin kızgın olacağını düşünür; metin bunu söylemez."),
    ("bored", "Koltukta yatmayı can sıkıntısına bağlar; neden az uykudur.")]),
  "Duygu ya da durum sözcüğü, metinde anlatılan nedenlerden çıkarılır.", "Dört saat uyku + kahvaltıdan sonra uyuyakalma → yorgunluk.", "Boşluğa 'tired' gelir."),
16: yen("KG15", "dedeye doğum günü hediyesi", "posterde olmayan hobiyi bulma; 1 ile aynı ikonlar",
  "Grandpa says, \"I love chess, photography and my roses.\" Tomorrow is his birthday. Eda wants to buy something new for one of his hobbies. She looks around his house and makes a list.\n\n**Which present is the best for Grandpa?**",
  sec("A", "a watering can", [
    ("a chessboard", "Hobiye uyar ama dedenin zaten satranç tahtası vardır."),
    ("a camera", "Fotoğraf hobisine uyar ama dedenin kamerası vardır."),
    ("a football", "Listede olmayan eşyayı seçer; dede futbolu hobi saymamıştır.")]),
  "Hediye hem hobilerden birine uymalı hem de dedede bulunmamalıdır.", "Güller → sulama kabı, listede 'no'. Satranç tahtası ve kamera 'yes'. Futbol hobileri arasında yok.", "En uygun hediye sulama kabıdır.",
  lambda y: K8.tablo(y, "GRANDPA'S HOUSE", ["Has he got …", "Yes / No"], [["a chessboard", "yes"], ["a camera", "yes"], ["a watering can", "no"], ["a football", "no"]], ilk_gen=0.6, renk="turuncu", H=740), "tablo", "Dedede olan ve olmayan eşyalar yalnız listededir."),
17: onar("B", "'Sometimes' sözcüğünden annenin her gün uyumadığını çıkarmaz.", "'Never cooks at home' ifadesini tersine anlar.", "II. ifadeyi 'never' sözcüğüyle karşılaştırmadan doğru sayar."),
18: onar("C", "'Usually' sözcüğünü 'always'tan daha sık sanır.", "'Sometimes' sözcüğünü 'usually'den daha sık sanır.", "Sıralamayı en seyrekten başlatır, soruyu ters okur."),
19: onar("C", "Satranç oynayan iki çocuğu resimde fark etmez.", "Kedinin koltukta değil yerde olduğunu görmez.", "Kedinin yerini denetlemez, öteki iki doğruyu atlar."),
}
O = {
1: dict(karar="onar", kurgu="KG3", parts=[
  ("Write who Hasan is to Can and who Ömer is to Can.", "Hasan is Can's grandfather. Ömer is Can's uncle.", 4, (2, "Hasan ya da Ömer için yalnız bir akrabalık doğruysa 2 puan.")),
  ("Write who Mert is to Can.", "He is Can's cousin.", 2, None),
  ("Your friend says, \"Can and Mert are brothers.\" Is your friend correct? Explain why.", "No. Ayşe is Can's mother, but Ömer is Mert's father. They are cousins.", 4, (2, "\"No, they are cousins\" yazıp anne babalarından söz etmeyen cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG8", parts=[
  ("Write the hobbies in pictures I and III.", "I: knitting, III: gardening", 2, (1, "İki hobiden yalnız biri doğruysa 1 puan.")),
  ("Write a sentence about picture IV. Use a frequency word (always, usually, sometimes, never).", "Mum usually cooks soup for dinner.", 4, (2, "Yemek pişirme doğru yazılmış ama sıklık zarfı yoksa 2 puan.")),
  ("Choose one of the four hobbies for yourself. Explain why you like it.", "I like cycling because it is fun and I love the park.", 4, (2, "Hobi seçip nedenini yazmayan cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG5", parts=[
  ("Write what Elif does at 7 p.m. and at 10 p.m.", "She has dinner at 7 p.m. She goes to bed at 10 p.m.", 4, (2, "İki saatten yalnız biri için etkinlik doğruysa 2 puan.")),
  ("Write two sentences about your evening routine. Use a time in each sentence.", "I have dinner at seven o'clock. I go to bed at ten o'clock.", 4, (2, "Saat içeren yalnız bir doğru cümle varsa 2 puan.")),
  ("Elif's friend invites her to a film at 9.30 p.m. on a school day. Is it a good time for Elif? Explain why.", "No, because she goes to bed at 10 p.m. and the film is long.", 3, (1, "\"No\" yazıp yatma saatini belirtmeyen cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG4", parts=[
  ("Write one sentence about something you always do and one sentence about something you never do.", "I always brush my teeth before bed. I never drink coffee.", 4, (2, "'always' ya da 'never' cümlesinden yalnız biri doğruysa 2 puan.")),
  ("Write a sentence about a family member's hobby. Use 'usually' or 'sometimes'.", "My grandfather usually goes fishing on Saturdays.", 2, (1, "Zarf doğru ama fiilde -s eksikse 1 puan.")),
  ("Efe writes, \"I never eat breakfast. I have eggs every morning.\" Explain the problem and correct one word.", "'Never' and 'every morning' don't go together. I always eat breakfast.", 4, (2, "'always' düzeltmesini yapıp çelişkiyi açıklamayan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG14", parts=[
  ("Write the words: (1) your mother's or father's brother, (2) your aunt's or uncle's child.", "(1) uncle, (2) cousin", 2, (1, "İki sözcükten yalnız biri doğruysa 1 puan.")),
  ("Write a definition for the word 'grandmother'. Use the definitions as a model.", "your mother's or father's mother", 3, (1, "\"She is old\" gibi akrabalığı açıklamayan tanım 1 puan alır.")),
  ("Write about one of your relatives (2–3 sentences). Use two family words and write why you like this person.", "My aunt is a teacher. My cousins and I play with her. I like her because she is funny.", 6, (3, "İki aile sözcüğü var ama sevme nedeni yoksa 3 puan."))]),
}
