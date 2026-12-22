# İngilizce 5 · Tema 4 · Okuma
KN = {"KG1": "Karşılaştırma", "KG2": "Değişen ve değişmeyen", "KG3": "Çıkarım", "KG4": "Hatayı bulma", "KG5": "Koşul değişince", "KG6": "Sonuçtan başa", "KG7": "Temsil değiştirme",
      "KG8": "Ölçütlere göre karar", "KG9": "Gerekli bilgi", "KG10": "Çürüten örnek", "KG13": "Sınır koşulu", "KG14": "Kuralı uygulama", "KG15": "İki kaynağı birleştirme", "KG17": "Neden-sonuç", "KG18": "Kanıt seçme"}
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, beceri=alan, tip=KN[kurgu], neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran, baglam=True, kok_tipi="olumlu",
             belge=None, tablo=None, secenek_sutun=None, uzun_sikli=max(len(x) for x in s["secenekler"]) > 60)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    d.update(k); return d
def onar(harf, a, b, c, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [1, 2, 5, 8, 9]
BO = []
T = {
3: onar("B", "I'i bulur ama pazar günkü krep bilgisini okumaz.", "'After school' ifadesini 'before school' ile bir tutar.", "Mert'in okuldan sonra oynadığını denetlemez, II'yi doğru sayar."),
4: yen("KG3", "teknede yaşayan aile", "3. sorunun metnine bağlıydı; metin bu soruda yoktu",
  "Duru reads a magazine page about an unusual family.\n\n**Which sentence is correct about the Kaptan children?**",
  sec("B", "They have lessons on the boat.", [
    ("They go to school by boat.", "'Boat' ile 'school' sözcüklerini birleştirir; çocuklar okula gitmiyor."),
    ("They study in the afternoon.", "Ders zamanı ile yüzme zamanını karıştırır; ders sabahtır."),
    ("They learn English from their dad.", "Öğretmenin anne olduğunu gösteren cümleyi atlar.")]),
  "Doğru ifade, metindeki bilgiler birleştirilerek bulunur.", "Tekne evleridir; her sabah mutfak masasında anneleriyle ders çalışırlar.", "Çocuklar derslerini teknede yapar.",
  lambda y: K8.sayfa(y, "A Family at Sea", "The Kaptan family lives on a boat. The two children don't go to school. Their mum is a teacher. Every morning, they study maths and English with her at the kitchen table. In the afternoon, they swim. Dad catches fish for dinner.", tur="dergi", boy=44), "belge", "Okuma metni yalnız dergi sayfasındadır."),
6: yen("KG8", "aile için cumartesi etkinliği", "Yazma 6 ve Konuşma 6 ile aynı 'boş akşamı bul' sorusu",
  "The Aras family wants to do an activity together on Saturday. Mum works until two o'clock. Ali is eight years old. They want to stay inside because it is cold.\n\n**Which activity is the best for the family?**",
  sec("A", "Pizza making", [
    ("Painting", "Yaşa ve yere bakar; saat 11.00'de anne iştedir."),
    ("Wall climbing", "Saate ve yere bakar; Ali için yaş küçüktür."),
    ("Kite flying", "Saate ve yaşa bakar; etkinlik dışarıdadır.")]),
  "Etkinlik üç koşula birden uymalıdır: saat 14.00'ten sonra, 8 yaşa uygun ve içeride.", "Pizza making: 15.00, 6+, inside. Painting 11.00; Wall climbing 12+; Kite flying outside.", "En uygun etkinlik pizza yapımıdır.",
  lambda y: K8.tablo(y, "SATURDAY AT THE FAMILY CENTRE", ["Activity", "Time", "Age", "Place"], [["Pizza making", "15.00", "6+", "inside"], ["Painting", "11.00", "6+", "inside"], ["Wall climbing", "15.00", "12+", "inside"], ["Kite flying", "16.00", "6+", "outside"]], ilk_gen=0.36, renk="yesil", H=760), "tablo", "Saat, yaş ve yer bilgileri yalnız tablodadır."),
7: onar("D", "'Nurse' sözcüğünü hastane yüzünden doktor sanır.", "Anneyi doğru bulur, onun iş yerini babaya verir.", "Kerem'in babasının mesleğini Ece'nin annesine verir."),
10: yen("KG5", "havaya göre pazar planı", "9 ile aynı anket verisi ikinci kez soruluyordu",
  "On Sunday morning, Elif reads Dad's note on the fridge. Then she looks out of the window and takes her umbrella.\n\n**What does the family do today?**",
  sec("C", "They have lunch at Grandma's house.", [
    ("They have a picnic in the park.", "Notun ilk satırını seçer; o plan güneşli gün içindir."),
    ("They fly kites on the hill.", "Şemsiyeyi rüzgârla ilişkilendirir; şemsiye yağmuru gösterir."),
    ("They make a snowman in the garden.", "Şemsiye yerine kar olduğunu düşünür, ipucunu yanlış yorumlar.")]),
  "Önce havanın nasıl olduğu ipucundan bulunur, sonra notta o havanın planı okunur.", "Şemsiye → yağmur. Not: 'Rainy: lunch at Grandma's house'.", "Aile büyükannenin evinde öğle yemeği yer.",
  lambda y: K8.tablo(y, "OUR SUNDAY PLAN · Love, Dad", ["Weather", "Plan"], [["Sunny", "a picnic in the park"], ["Windy", "kites on the hill"], ["Rainy", "lunch at Grandma's house"], ["Snowy", "a snowman in the garden"]], ilk_gen=0.3, renk="mavi", H=740), "belge", "Hangi havada ne yapılacağı yalnız nottadır."),
11: onar("C", "Defne'nin düzelttiği cümleyi okumaz, amcanın etkinliğini seçer.", "Metinde geçmeyen kitap okumayı dedenin etkinliği sanır.", "Metinde geçmeyen satrancı yaşlı hobisi diye seçer."),
12: onar("A", "Saat beşte kalkmanın erken olduğunu düşünmez.", "Balıkçı olanın baba olduğunu görmez, 3'ü doğru sayar.", "Dört yaşındaki Nil'in küçük kardeş olduğunu anlamaz."),
13: yen("KG17", "erken kalkan amca", "'konuya uymayan cümle' dört birimde aynı kalıpla soruluyordu",
  "Yağız writes about his uncle:\n\n<i>\"My uncle starts work at ten, and his sons sleep until eight. But he gets up at five every morning. Why? He has got three big dogs. At five o'clock, they are at the door, and they want to go to the park!\"</i>\n\n**Why does Yağız's uncle get up at five?**",
  sec("C", "because he walks his dogs", [
    ("because he starts work early", "İşin saat onda başladığını söyleyen cümleyi kaçırır."),
    ("because he drives his sons to school", "Çocukların sekize kadar uyuduğunu görmez."),
    ("because he does sport in the park", "'Park' sözcüğüne bakıp amcanın spor yaptığını sanır.")]),
  "Neden, 'Why?' sorusundan sonra gelen cümlelerin birleştirilmesiyle bulunur.", "Üç köpek saat beşte kapıda bekliyor ve parka gitmek istiyor.", "Amca köpeklerini gezdirmek için erken kalkar."),
14: yen("KG18", "doğaya saygılı aile", "3. sorunun metnine bağlıydı; metin bu soruda yoktu",
  "Selim reads a headline: <b>\"A Green Family\"</b>. His teacher explains, \"Here, <i>green</i> means 'good for nature'.\"\n\n**Which sentence from the text supports the headline?**",
  sec("D", "They cycle to work and never use plastic bags.", [
    ("They paint their house green every summer.", "'Green' sözcüğünü renk olarak anlar, öğretmenin açıklamasını atlar."),
    ("They wear green T-shirts at the weekend.", "Tişört rengine bakar; doğayı koruyan bir davranış değildir."),
    ("They have got two cars and a big garage.", "Aile bilgisini yeterli sayar; iki araba doğaya yararlı değildir.")]),
  "Destekleyen cümle, başlıktaki anlamı (doğaya yararlı) gösteren bir davranış içerir.", "cycle to work + never use plastic bags → doğayı koruyan iki davranış.", "Başlığı destekleyen cümle D'dir."),
15: onar("A", "Babanın geleceğini sanır; Zeynep ise annesini çağırmayı düşünüyor.", "Davete cevap vermez, yalnız mesleğini söyler.", "Konser davetine dedeyle satranç bilgisiyle karşılık verir."),
16: yen("KG7", "derginin içindekiler sayfası", "resimde olmayan sözcüğü bulma; 'football' hemen seçiliyordu",
  "Mina wants to read about a person who helps ill animals. She opens the contents page of a family magazine.\n\n**Which page should Mina read?**",
  sec("D", "page 16", [
    ("page 4", "'Hungry Dog' başlığındaki hayvana bakar; bu bir hikâyedir."),
    ("page 8", "Meslek yazısını seçer ama hemşire insanlara bakar."),
    ("page 12", "'Farm' sözcüğünü hayvanla eşler; yazı peynir yapımını anlatır.")]),
  "Aranan bilgi (hasta hayvanlara yardım eden kişi) başlıktaki meslek sözcüğüyle eşlenir.", "Vet = hasta hayvanları iyileştiren kişi → 'My Aunt Is a Vet', sayfa 16.", "Mina 16. sayfayı okumalıdır.",
  lambda y: K8.tablo(y, "FAMILY MAGAZINE · Contents", ["Page", "Title"], [["4", "The Hungry Dog: A Funny Story"], ["8", "My Mum Is a Nurse"], ["12", "Cheese from Grandpa's Farm"], ["16", "My Aunt Is a Vet"]], ilk_gen=0.18, renk="mor", H=740), "belge", "Başlıklar ve sayfa numaraları yalnız içindekiler sayfasındadır."),
17: onar("B", "Yusuf'un büyükannesinden ekmek yapmayı öğrendiğini atlar.", "Kerem'in 'never cook' sözünü okumaz.", "II. ifadeyi Kerem'in yorumuyla karşılaştırmadan doğru sayar."),
18: onar("B", "Mrs. Demir'e daha uyanmadan kahvaltı yaptırır.", "'First' ile 'After that' sözcüklerinin sırasını bozar.", "Akşam cümlesini sabah saat ondan önceye koyar."),
19: onar("C", "Kahvaltıyı gece çalışan annenin hazırladığını sanır.", "Sinemaya hafta içi gidildiğini sanır, Ali'yi atlar.", "Ece'nin yorumunu metindeki kahvaltı cümlesiyle karşılaştırmaz."),
20: yen("KG1", "ikiz kardeşlerin günü", "başlık-konu eşleme; tek sözcükle çözülüyordu",
  "Ela and Kuzey are twins, but their days are very different. A website asks them four questions and shows their answers.\n\n**What is the same for Ela and Kuzey?**",
  sec("A", "They both help their father.", [
    ("They both get up at half past six.", "Yalnız Ela'nın sütununu okur; Kuzey 7.30'da kalkar."),
    ("They both play chess after school.", "Kuzey'in etkinliğini Ela'ya da verir."),
    ("They both cook in the evening.", "Baba ile yapılan işin iki çocukta aynı olduğunu sanır.")]),
  "Ortak özellik, iki sütunda birden bulunan bilgidir.", "Ela: 'cooks with Dad'. Kuzey: 'washes the car with Dad'. İkisi de babasına yardım eder.", "Ortak olan, babalarına yardım etmeleridir.",
  lambda y: K8.tablo(y, "TWINS, BUT DIFFERENT!", ["", "Ela", "Kuzey"], [["Gets up", "at 6.30", "at 7.30"], ["After school", "walks the dog", "plays chess"], ["In the evening", "cooks with Dad", "washes the car with Dad"], ["Goes to bed", "at 9.00", "at 10.00"]], ilk_gen=0.26, renk="turuncu", H=780), "tablo", "İki çocuğun bilgileri yalnız tablodadır."),
}
O = {
1: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the jobs of Lena's parents.", "Her father is a pilot. Her mother is a teacher.", 4, (2, "Babanın ya da annenin mesleğinden yalnız biri doğruysa 2 puan.")),
  ("Write what Mert does after school.", "He plays basketball.", 2, (1, "Yalnız \"basketball\" yazan cevap 1 puan alır.")),
  ("Explain why Lena loves weekends. Use two details from the e-mail.", "Because they have a big breakfast together on Saturdays and her grandparents visit them on Sundays.", 4, (2, "E-postadan yalnız bir ayrıntı veren cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG8", parts=[
  ("Write who plays football and on which day.", "Dad plays football on Monday.", 2, (1, "Kişi ya da günden yalnız biri doğruysa 1 puan.")),
  ("Write Elif's activity on Wednesday.", "She has a piano lesson.", 2, (1, "Yalnız \"piano\" yazan cevap 1 puan alır.")),
  ("Grandma wants to have dinner with everyone in the family. Choose the best day for her and explain why.", "Thursday, because everyone is at home in the evening.", 4, (2, "\"Thursday\" yazıp o akşam etkinlik olmadığını belirtmeyen cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG7", parts=[
  ("Write the most common answer and the number of students.", "Sometimes, twelve students.", 2, (1, "Cevap ya da sayıdan yalnız biri doğruysa 1 puan.")),
  ("Emre says, \"More than half of the students always help.\" Is he correct? Explain with a number.", "No, because only four students always help.", 4, (2, "\"No\" yazıp tablodan sayı vermeyen cevap 2 puan alır.")),
  ("Write how often you help your family and give an example.", "I usually help my family. I set the table every evening.", 4, (2, "Sıklık zarflı cümle var ama yardım örneği yoksa 2 puan."))]),
4: dict(karar="onar", kurgu="KG1", parts=[
  ("Write the job of Emre's father and the time he gets up.", "He is a fisherman. He gets up at five o'clock.", 4, (2, "Meslek ya da kalkış saatinden yalnız biri doğruysa 2 puan.")),
  ("Emre's family often eats fish. Explain why. Use the text.", "Because his father is a fisherman.", 2, (1, "\"They like fish\" gibi metne dayanmayan neden 1 puan alır.")),
  ("Compare your family with Emre's family. Write two sentences.", "My father is a doctor, but Emre's father is a fisherman. We usually eat soup for dinner.", 6, (3, "Karşılaştıran yalnız bir doğru cümle varsa 3 puan."))]),
5: dict(karar="onar", kurgu="KG18", parts=[
  ("Write the names of two students who cook with a family member.", "Ece and Yusuf", 2, (1, "Ece ya da Yusuf'tan yalnız biri yazılmışsa 1 puan.")),
  ("Which student learns something new in the kitchen? Write the name and the words that show this.", "Yusuf: \"My grandma teaches me how to make bread.\"", 4, (2, "\"Yusuf\" yazıp metinden kanıt vermeyen cevap 2 puan alır.")),
  ("Write your own comment for the blog. Write what you cook and with whom (2 sentences).", "I make salad with my dad on Saturdays. It's great fun!", 4, (2, "Etkinliği yazıp fiil uyumunu bozan (\"My dad make salad\") cevap 2 puan alır."))]),
}
