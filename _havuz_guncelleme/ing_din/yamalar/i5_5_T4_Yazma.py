# İngilizce 5 · Tema 4 · Yazma
KN = {"KG1": "Karşılaştırma", "KG2": "Değişen ve değişmeyen", "KG3": "Çıkarım", "KG4": "Hatayı bulma", "KG5": "Koşul değişince", "KG6": "Sonuçtan başa", "KG7": "Temsil değiştirme",
      "KG8": "Ölçütlere göre karar", "KG9": "Gerekli bilgi", "KG10": "Çürüten örnek", "KG13": "Sınır koşulu", "KG14": "Kuralı uygulama", "KG15": "İki kaynağı birleştirme", "KG17": "Neden-sonuç", "KG18": "Kanıt seçme"}
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, beceri=alan, tip=KN[kurgu], neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran, baglam=True, kok_tipi="olumlu",
             belge=None, tablo=None, secenek_sutun=None, uzun_sikli=max(len(x) for x in s["secenekler"]) > 60)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    d.update(k); return d
def onar(harf, a, b, c, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [2, 9, 20]
BO = [1, 3, 4]
T = {
1: yen("KG7", "teşekkür notu planı", "çeldiriciler konu dışıydı (kütüphane kuralları, harita)",
  "Aunt Filiz gives Asya a present. Asya wants to write a thank-you note, so she makes a plan first. One part is empty.\n\n**Which sentence can Asya write in the empty part?**",
  sec("A", "It's warm and very soft.", [
    ("You live in a big house.", "Teyzeyle ilgili bir bilgi yazar; hediyeyi neden sevdiğini anlatmaz."),
    ("Thank you for the scarf.", "Planın ilk bölümünde bulunan teşekkürü yineler."),
    ("I hope to see you soon.", "Kapanış cümlesi yazar; bu bölüm planda doludur.")]),
  "Boş bölüme, o bölümün sorusuna cevap veren cümle yazılır.", "Bölüm: 'Why do I like it?' Hediye: a blue scarf → sıcak ve yumuşak.", "Asya 'It's warm and very soft.' yazabilir.",
  lambda y: K8.tablo(y, "MY THANK-YOU NOTE", ["Part", "My sentence"], [["1. Say thank you", "Thank you for the blue scarf!"], ["2. Why do I like it?", "?"], ["3. When do I wear it?", "I wear it every day."], ["4. Say goodbye", "See you on Sunday!"]], ilk_gen=0.42, renk="turuncu", H=740), "tablo", "Boş bölümün ne istediği yalnız plandadır."),
3: onar("C", "II. ifadeyi atlar; aile üyelerinin etkinlikleri yazılıdır.", "Başlığı görmez, metinde olmayan okul derslerini var sayar.", "III. ifadeyi metinde aramadan doğru sayar.", ),
4: yen("KG4", "dedeye doğum günü kartı", "3. sorunun metnine bağlıydı; metin bu soruda yoktu",
  "Today is Grandpa's birthday. Poyraz writes a card for him, but there is a mistake in one line.\n\n**Which line should Poyraz change?**",
  sec("B", "Line 2", [
    ("Line 1", "Karttaki hitabı hatalı sanır; 'Dear Grandpa' doğrudur."),
    ("Line 3", "Yaş bildiren cümleyi hatalı sanır; dede yetmiş yaşındadır."),
    ("Line 4", "Sevgi bildiren cümleyi hatalı sanır; kapanışa uygundur.")]),
  "Karttaki her cümle, kartın kime yazıldığına göre denetlenir.", "Doğum günü dedenin: 'Happy birthday to me!' → 'Happy birthday to you!'", "Poyraz ikinci satırı değiştirmelidir.",
  lambda y: K8.tablo(y, "A CARD FOR GRANDPA", ["", ""], [["1", "Dear Grandpa,"], ["2", "Happy birthday to me!"], ["3", "You are seventy years old today."], ["4", "I love you very much. Poyraz"]], ilk_gen=0.12, renk="kirmizi", H=700), "belge", "Kartın satırları yalnız görseldedir."),
5: yen("KG17", "komşuların şikâyeti", "resimsiz de çözülüyordu; Dil Bilgisi ile aynı -s eki sorusu",
  "Lara is writing about her brother Alp. She wants to complete this sentence:\n\n<i>\"Our neighbours aren't happy because ______.\"</i>\n\n**Which of the following is the best ending?**",
  sec("C", "Alp plays the drums at night", [
    ("Alp reads books in his room", "Alp'in hobisini yazar; kitap okumak komşuyu rahatsız etmez."),
    ("Alp goes to bed at nine", "Gece ile ilgili bilgi yazar; erken yatmak sorun olmaz."),
    ("Alp helps them with their bags", "Komşularla ilgili cümle yazar; yardım onları mutlu eder.")]),
  "'Because'ten sonra, ilk cümledeki durumun nedeni yazılır.", "Mutsuz komşular → gece gürültü: davul çalmak.", "Cümleyi en iyi 'Alp plays the drums at night' tamamlar."),
6: yen("KG5", "dede yerine büyükanne ve dede", "Okuma 6 ve Konuşma 6 ile aynı 'boş akşamı bul' sorusu",
  "Batu writes: <i>\"My grandfather <b>lives</b> in a village. He <b>has got</b> ten chickens. He <b>feeds</b> them every morning.\"</i>\n\nThen he changes the text. It begins now: <i>\"My grandparents …\"</i>\n\n**How should Batu write the three verbs?**",
  sec("B", "live – have got – feed", [
    ("lives – has got – feeds", "Özne değiştiği hâlde fiilleri olduğu gibi bırakır."),
    ("live – has got – feed", "İki fiili değiştirir, 'has got' yapısını unutur."),
    ("live – have got – feeds", "İlk iki fiili değiştirir, son fiildeki -s kalır.")]),
  "Özne çoğul olunca (they) bütün fiiller -s eki almadan yazılır, 'has got' 'have got' olur.", "My grandparents live … They have got … They feed …", "Doğru fiiller 'live – have got – feed'dir."),
7: yen("KG8", "fotoğraf altı yazısı kuralları", "3. sorunun metnine bağlıydı; iki şık konu dışıydı",
  "The class makes a family photo wall. Tuna has got a photo of his uncle on a horse. He must follow the three rules on the poster.\n\n**Which sentence should Tuna write under his photo?**",
  sec("A", "My uncle rides his horse every weekend.", [
    ("My uncle rides his horse in the village.", "Kişiyi ve etkinliği yazar; sıklık yerine yer bildirir."),
    ("This man rides his horse every weekend.", "Etkinliği ve sıklığı yazar; kişinin aileden kim olduğu yoktur."),
    ("My uncle is at home every weekend.", "Kişiyi ve sıklığı yazar; fotoğraftaki etkinliği yazmaz.")]),
  "Yazı üç kurala birden uymalıdır: aile üyesi, etkinlik ve sıklık.", "My uncle (kim) + rides his horse (ne yapar) + every weekend (ne sıklıkla).", "Üç kurala uyan cümle A'dır.",
  lambda y: K8.akis(y, ["Write the family word.", "Write the activity in the photo.", "Write how often."], baslik="PHOTO WALL · 3 RULES", renk="yesil"), "belge", "Üç kural yalnız afiştedir."),
8: onar("C", "Dedeyi daha uyanmadan parkta yürütür.", "Öğle uykusunu sabah yürüyüşünden önceye koyar.", "Akşam hikâyelerini öğle uykusundan önceye koyar."),
10: yen("KG15", "iki notu tek cümlede birleştirme", "9 ile aynı anket verisi ikinci kez soruluyordu",
  "Irmak asks her parents about their weekend and takes notes. She wants to write <b>one</b> sentence about <b>both</b> of them.\n\n**Which sentence is correct?**",
  sec("B", "Mum and Dad play tennis on Saturdays.", [
    ("Mum and Dad plays tennis on Saturdays.", "Bilgiyi doğru birleştirir ama çoğul özneyle fiile -s ekler."),
    ("Mum and Dad go swimming on Sundays.", "Yalnız babanın yaptığı etkinliği ikisine birden verir."),
    ("Mum and Dad play tennis on Sundays.", "Etkinliği doğru bulur, günü yanlış satırdan alır.")]),
  "İki kişi için tek cümle, ikisinin ortak bilgisiyle yazılır; çoğul özneyle fiil -s almaz.", "Ortak: Saturday – tennis. Pazar etkinlikleri farklı.", "Doğru cümle 'Mum and Dad play tennis on Saturdays.'dir.",
  lambda y: K8.tablo(y, "IRMAK'S NOTES", ["", "Saturday", "Sunday"], [["Mum", "tennis", "painting"], ["Dad", "tennis", "swimming"]], ilk_gen=0.24, renk="mavi", H=520), "tablo", "Anne ile babanın etkinlikleri yalnız nottadır."),
11: onar("D", "Yemek yapılan mutfağı çiftçinin iş yeri sanır.", "Hastaneyi seçer; metinde doktor ya da hemşire yoktur.", "Okul bahçesini çiftlik sanır; orada inek yoktur."),
12: onar("D", "'My father work' cümlesindeki eksik -s'yi görmez.", "Anne ile babanın mesleğini yazan cümleleri atlar.", "Paragrafın aile hakkında olduğunu fark etmez."),
13: onar("C", "Anneyi tanıtan giriş cümlesini konu dışı sanır.", "Annenin günlük işini anlatan cümleyi konu dışı sanır.", "Annenin akşam etkinliğini anlatan cümleyi konu dışı sanır.",
  veri="I, II ve IV anneyi anlatır; III. cümle Emre'nin sevdiği rengi söyler.", sonuc="Emre III. cümleyi çıkarmalıdır."),
14: onar("A", "Notları kullanır ama 'father's' ile 'takes' eklerini unutur.", "Hobiyi meslek sanır, notlarda olmayan bankayı ekler.", "Hobiyi babanın değil kendisinin hobisi gibi yazar."),
15: onar("B", "Pazar planı sorulduğu hâlde ülkesini söyler.", "Pazar planı yerine en sevdiği dersi yazar.", "Kim olduğu belli olmayan birinin mesleğini yazar.",
  secenekler=["I'm from Türkiye. I live in a big city.", "We visit Grandma every Sunday. Come with us!", "My favourite lesson is maths. I love it!", "He is a doctor. He works at a hospital."]),
16: yen("KG18", "'kahramanım büyükannem' yazısı", "resimlere uymayan sözcüğü bulma; 'swim' hemen seçiliyordu",
  "Yaren begins her paragraph with this sentence:\n\n<i>\"My grandmother never stops learning.\"</i>\n\nShe needs a second sentence to support it.\n\n**Which sentence should Yaren write next?**",
  sec("D", "She is seventy, and she goes to an English course.", [
    ("She is seventy, and she lives in a small flat.", "Büyükanneyi tanıtır; öğrenmeyle ilgili bilgi vermez."),
    ("She has got white hair, and she wears glasses.", "Dış görünüşü anlatır; ilk cümleyi desteklemez."),
    ("She gets up early, and she drinks a lot of tea.", "Günlük rutini yazar; yeni bir şey öğrendiğini göstermez.")]),
  "Destekleyen cümle, ilk cümledeki düşünceye örnek verir.", "'Never stops learning' → yetmiş yaşında İngilizce kursuna gitmek.", "Yaren İngilizce kursunu anlatan cümleyi yazmalıdır."),
17: onar("B", "Büyükbabanın satırındaki iki etkinliği görmez.", "Annenin bahçe işi yaptığını görmez, I'i de atlar.", "III. cümleyi annenin satırıyla karşılaştırmadan doğru sayar."),
18: onar("A", "Kapanış bölümünü e-postanın ortasına koyar.", "Selamdan önce aileyi anlatan bölümü koyar.", "E-postaya veda bölümüyle başlar, numara sırasını izler."),
19: onar("A", "Fotoğrafta anne olmadığı hâlde Ece'nin cümlesini doğru sayar.", "Evin salonunu park sanır, Ali'yi atlar.", "Ece'nin cümlesini fotoğrafla karşılaştırmadan doğru sayar."),
}
O = {
2: dict(karar="onar", kurgu="KG14", parts=[
  ("Write what Zeynep's father and mother do on Sundays.", "Her father makes breakfast. Her mother waters the flowers.", 4, (2, "Babanın ya da annenin etkinliğinden yalnız biri doğruysa 2 puan.")),
  ("Zeynep wants to change the title to 'My School'. Is it a good title? Explain why.", "No, because the paragraph is about her family's Sunday.", 3, (1, "\"No\" yazıp paragrafın konusunu belirtmeyen cevap 1 puan alır.")),
  ("Write a new last sentence for the paragraph. It must show a feeling.", "Sundays make me happy!", 2, (1, "Pazar günüyle ilgili ama duygu bildirmeyen cümle 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG4", parts=[
  ("Find three verb mistakes and write the correct forms.", "works, goes, visit", 6, (4, "İki düzeltme doğruysa 4, bir düzeltme doğruysa 2 puan.")),
  ("Explain why we write 'visit' and not 'visits' in the last sentence. You can write in Turkish.", "The subject is 'we'. / Özne 'we' olduğu için fiil -s almaz.", 2, (1, "Yalnız \"It's wrong\" diyen, özneden söz etmeyen cevap 1 puan alır.")),
  ("Write one sentence that Ayşe can add to the end of her paragraph.", "I love my family.", 2, (1, "Konuya uygun ama fiili hatalı cümle 1 puan alır."))]),
}
