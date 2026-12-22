# İngilizce 5 · Tema 3 · Sözcük
KN = {"KG1": "Karşılaştırma", "KG2": "Değişen ve değişmeyen", "KG3": "Çıkarım", "KG4": "Hatayı bulma", "KG5": "Koşul değişince", "KG6": "Sonuçtan başa", "KG7": "Temsil değiştirme",
      "KG8": "Ölçütlere göre karar", "KG9": "Gerekli bilgi", "KG10": "Çürüten örnek", "KG13": "Sınır koşulu", "KG14": "Kuralı uygulama", "KG15": "İki kaynağı birleştirme", "KG17": "Neden-sonuç", "KG18": "Kanıt seçme"}
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, beceri=alan, tip=KN[kurgu], neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran, baglam=True, kok_tipi="olumlu",
             belge=None, tablo=None, secenek_sutun=None, uzun_sikli=max(len(x) for x in s["secenekler"]) > 60)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    d.update(k); return d
def onar(harf, a, b, c, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [2, 4, 6, 7, 16]
BO = [3, 5]
T = {
1: onar("B", "Şapkayı seçer; şapka ele değil başa giyilir.", "Çorabı seçer; çorap ele değil ayağa giyilir.", "Atkıyı seçer; atkı ele değil boyna takılır.",
  veri="Kartlar sırayla şapka, eldiven, çorap ve atkıdır; büyükannenin sözü eldiveni anlatır."),
3: yen("KG14", "'a pair of' sözcük duvarı", "mesajın ikinci satırı cevabı (scarf) açıkça yazıyordu",
  "Ms. Kaya makes a word wall. All the words on it have got the same rule: they have got two parts, so we use <b>a pair of</b> with them.\n\n**Which word can the students add to the wall?**",
  sec("B", "shorts", [
    ("scarves", "Çoğul eki alan her sözcüğe 'a pair of' denebileceğini sanır."),
    ("jumper", "Kazağın iki kolu olduğu için iki parçalı sayar."),
    ("coat", "Duvardaki kışlık giysilere bakar, iki parça kuralını atlar.")]),
  "'A pair of' iki eş parçalı giysilerle kullanılır: çorap, bot, eldiven, pantolon, şort.", "Duvar: socks, boots, gloves, trousers. Şortun da iki paçası vardır.", "Duvara 'shorts' eklenebilir.",
  lambda y: F.belge(y, "WORD WALL", "a pair of socks\na pair of boots\na pair of gloves\na pair of trousers\na pair of ____________", boy=46), "belge", "Kuralın örnekleri yalnız sözcük duvarındadır.", zorluk="orta"),
5: yen("KG3", "kayıp korsan afişi", "9 ile aynı 'giysileri betimle' işi",
  "In the school play, the police look for a pirate. The students make this poster for the play.\n\nI. Captain Red has got a beard.\nII. He has got two blue eyes.\nIII. He wears something on his head.\n\n**Which statements are correct about Captain Red?**",
  sec("A", "I and III", [
    ("I only", "'Hat' sözcüğünün başa giyilen bir şey olduğunu düşünmez."),
    ("II and III", "'Beard' sözcüğünü tanımaz, 'one' ile 'two'yu karıştırır."),
    ("I, II and III", "Afişte yalnız bir gözden söz edildiğini atlar.")]),
  "Her ifade afişteki sözcüklerin anlamıyla karşılaştırılır.", "Afiş: long red beard, one blue eye, big black hat. Hat başa giyilir.", "I ve III doğru, II yanlıştır.",
  lambda y: K8.afis(y, "WANTED: CAPTAIN RED", [(None, "He has got a long red beard."), (None, "He has got one blue eye."), (None, "He wears a big black hat and old boots.")], renk="kirmizi", H=760), "afiş", "Korsanın özellikleri yalnız afiştedir."),
8: onar("D", "Siyah (9) sütununu kahverengiden (12) yüksek sanır.", "Sarı (4) ile kızıl (3) sütunlarını ters karşılaştırır.", "En kısa sütunu en çok, en uzun sütunu en az okur."),
9: yen("KG5", "zıt kardeşler", "5 ile aynı 'giysileri betimle' işi; dört öğrenci yorumu kalıbı",
  "Hasan and Haluk are brothers, but they are opposites! Everything is different about them. The table shows only Hasan.\n\n**Which sentence describes Haluk?**",
  sec("D", "He is short, and he has got long curly hair.", [
    ("He is short, and he has got short curly hair.", "Boyun zıddını bulur, saç uzunluğunu Hasan'daki gibi bırakır."),
    ("He is short, and he has got long straight hair.", "Saç uzunluğunu değiştirir, 'straight' sözcüğünün zıddını bilmez."),
    ("He is tall, and he has got long curly hair.", "Saçın iki özelliğini değiştirir, boyu aynı bırakır.")]),
  "Her özelliğin zıddı ayrı ayrı bulunur: tall–short, short–long, straight–curly.", "Hasan: tall; short, straight hair. Haluk: short; long, curly hair.", "Haluk'u D seçeneği anlatır.",
  lambda y: K8.tablo(y, "BROTHERS", ["", "Hasan", "Haluk"], [["How tall?", "tall", "?"], ["Hair (1)", "short", "?"], ["Hair (2)", "straight", "?"]], renk="turuncu", H=680), "tablo", "Hasan'ın özellikleri yalnız tablodadır."),
10: onar("B", "Diş fırçalayan Yusuf'u yüzünü yıkıyor sanır.", "Bisiklet süren Kerem'i futbol oynuyor sanır.", "Yatakta uyuyan Ali için 'sleeping' sözcüğünü tanımaz."),
11: onar("C", "Soğuk havada mont giyilir; 'cold' ile 'coat' uyumludur.", "Yağmurlu havada şemsiye alınır; cümle havaya uygundur.", "Sıcak havada şort ve tişört giyilir; cümle havaya uygundur."),
12: yen("KG4", "robot sözlük", "şıkların üçü 'tall' ile ilgisizdi; doğru şık en uzundu",
  "Robi is a robot dictionary. It explains clothes words, but it makes a mistake today.\n\n**Which word does Robi explain wrongly?**",
  sec("D", "belt", [
    ("raincoat", "'Rainy days' açıklamasını doğru okur ama sözcüğü mont sanır."),
    ("sandals", "Sandaletin ayağa giyildiğini bilmez, yazlık giysi sanır."),
    ("scarf", "'Neck' sözcüğünü bilmez; atkı boyna takılır, tanım doğrudur.")]),
  "Her tanım, giysinin nereye ve ne zaman giyildiğiyle karşılaştırılır.", "Raincoat yağmurda, sandals yazın ayağa, scarf boyna. Belt başa değil bele takılır.", "Robi 'belt' sözcüğünü yanlış açıklıyor.",
  lambda y: K8.ekran(y, "ROBI · Clothes Dictionary", [("raincoat", "You wear it on rainy days."), ("sandals", "You wear them on your feet in summer."), ("scarf", "You wear it around your neck."), ("belt", "You wear it on your head.")], H=900), "belge", "Robotun tanımları yalnız ekrandadır."),
13: onar("C", "Çorap ısıtır ama tek başına çorapla karda yürünmez.", "Sandalet yazlıktır; açık olduğu için ayağı sıcak tutmaz.", "Spor ayakkabıyla yürünür ama karda ısıtmaz ve ıslanır."),
14: yen("KG2", "müze vestiyeri", "yalnız renk tanıma; cevap giysi bilgisi istemiyordu",
  "It's a cold day, but it's warm in the museum. The visitors read this sign when they come in.\n\n**What do the visitors do first?**",
  sec("B", "They take off their coats.", [
    ("They put on their coats.", "'Put on' ile 'take off' fiillerinin anlamını karıştırır."),
    ("They open their umbrellas.", "'Umbrella' sözcüğünü görür; şemsiye de bırakılacaktır."),
    ("They get their coats back.", "Çıkarken yapılacak işi girişte yapılacak iş sanır.")]),
  "'Leave' bırakmak demektir; bir montu bırakmak için önce çıkarmak gerekir.", "Girişte: 'Leave your coats and umbrellas here.' Çıkışta: 'Get them when you go out.'", "Ziyaretçiler önce montlarını çıkarır.",
  lambda y: K8.afis(y, "WELCOME TO THE MUSEUM", [(None, "Leave your coats and umbrellas here."), (None, "Get them when you go out."), (None, "Enjoy your visit!")], renk="mor", kenar="kagit", H=760), "afiş", "Ne yapılacağı yalnız tabeladadır."),
15: yen("KG7", "giysi–vücut eşleri", "listede yabancı sözcüğü bulma; tek bakışta bulunuyordu",
  "Ece's little brother learns clothes and body words together. Ece makes a table for him.\n\n**Which word completes the table?**",
  sec("B", "legs", [
    ("arms", "'Trousers' ile 'jumper' sözcüklerini karıştırır."),
    ("feet", "Pantolonun uzandığı yere bakar; ayağa çorap giyilir."),
    ("shoulders", "Giysinin asıldığı yeri düşünür, giyildiği yeri düşünmez.")]),
  "Tablodaki ilişki 'giysi → giyildiği vücut bölümü'dür.", "hat → head, gloves → hands, socks → feet; trousers → legs.", "Tabloyu 'legs' tamamlar.",
  lambda y: K8.tablo(y, "WHERE DO WE WEAR THEM?", ["Clothes", "Body"], [["hat", "head"], ["gloves", "hands"], ["socks", "feet"], ["trousers", "?"]], ilk_gen=0.5, renk="yesil", H=720), "tablo", "Eşlerin arasındaki ilişki yalnız tablodan çıkarılır."),
17: onar("A", "Ninenin saçını doğru okur, dedenin bıyığını görmez.", "Bıyık (moustache) ile sakalı (beard) aynı şey sanır.", "Babanın bıyığını sakal sayar; üç cümleyi de doğru bulur."),
18: onar("D", "Tişört ile pantolonun yerini değiştirir; bacağı gövdeden önce koyar.", "Sırayı tersinden kurar; ayaktan başa doğru gider.", "Tişörtle başlar; berenin başa giyildiğini atlar."),
19: yen("KG17", "sabah hazırlığı", "resimde tutulan nesneyi adlandırma; süs görsel",
  "Yusuf writes about his morning:\n\n<i>\"I get up at seven. First, I wash my face. Then, I take off my pyjamas and I get ______. Now I'm ready. I go to school in my clean uniform.\"</i>\n\n**Which word completes the text?**",
  sec("C", "dressed", [
    ("up", "'Get up' öbeğini ezberler; Yusuf zaten kalkmıştır."),
    ("home", "'Get home' eve varmaktır; Yusuf daha evden çıkmamıştır."),
    ("tired", "'Get tired' yorulmaktır; pijama çıkarıp hazırlanmayı anlatmaz.")]),
  "'Get' fiili yanındaki sözcükle anlam kazanır: get up, get dressed, get home.", "Pijamasını çıkarıyor, sonra temiz formasıyla okula gidiyor; arada giyinmesi gerekir.", "Boşluğa 'dressed' gelir."),
20: yen("KG8", "vücut bilmecesi", "resimdeki diş fırçasından 'teeth' bulma; tek adım",
  "Arda asks his friends a riddle:\n\n<i>\"I have got two of them. I hear with them. My grandpa's glasses sit on them.\"</i>\n\n**What are they?**",
  sec("A", "ears", [
    ("eyes", "'Glasses' ve 'two' ipuçlarına bakar, 'hear' fiilini atlar."),
    ("hands", "Yalnız 'two' ipucuna bakar; ellerle duyulmaz."),
    ("legs", "Yalnız 'two' ipucuna bakar; gözlük bacağa takılmaz.")]),
  "Doğru sözcük üç ipucuna birden uymalıdır.", "İki tane, duymayı sağlar (hear), gözlüğün sapları üstünde durur.", "Bilmecenin cevabı 'ears' (kulaklar) sözcüğüdür."),
}
O = {
1: dict(karar="onar", kurgu="KG7", parts=[
  ("Write the names of the body parts 1–5.", "1 hair, 2 eye, 3 arm, 4 leg, 5 foot", 5, (3, "Her doğru ad 1 puandır; üç doğru ad 3, iki doğru ad 2, bir doğru ad 1 puan alır.")),
  ("Your brother wears gloves on his feet. Explain his mistake with two body words.", "We wear gloves on our hands, not on our feet.", 4, (2, "Yalnız \"hands\" ya da \"No\" yazıp doğru cümle kurmayan cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG8", parts=[
  ("Write the names of the clothes I–IV.", "I coat, II boots, III hat, IV shorts", 4, (3, "Her doğru ad 1 puandır; üç doğru ad 3, iki doğru ad 2, bir doğru ad 1 puan alır.")),
  ("It's August in Antalya. Write the clothes that your cousin needs from the suitcase.", "shorts", 2, None),
  ("Write two more things that she needs for August. Explain why.", "She needs sandals and a sun hat because it's hot and sunny.", 4, (2, "Yazlık iki sözcük yazıp hava durumunu gerekçe göstermeyen cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG14", parts=[
  ("Write one more word for each group.", "Body parts: leg · Clothes: coat · Daily routines: go to bed (Gruba uyan her sözcük kabul edilir.)", 6, (4, "Üç gruptan ikisine uygun sözcük 4, yalnız birine uygun sözcük 2 puan alır.")),
  ("Ali writes 'glasses' in the group 'Body parts'. Explain why this is wrong.", "Glasses are not a part of the body. We wear them on our eyes.", 3, (1, "\"It's wrong\" yazıp gözlüğün takılan bir eşya olduğunu belirtmeyen cevap 1 puan alır."))]),
}
