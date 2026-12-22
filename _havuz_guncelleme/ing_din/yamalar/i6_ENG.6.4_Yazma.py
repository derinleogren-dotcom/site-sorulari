# İngilizce 6 · ENG.6.4_Yazma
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
T = {
1: R(sec("C", "pilot, airport, fly, passengers", [("pilot, station, drive, passengers", "Mesleği doğru alır; iş yerini tren istasyonu, eylemi 'drive' yazar."), ("driver, airport, drive, tickets", "'Airport' bilgisini kullanır, 'Job: pilot' satırını atlar."), ("engineer, airport, repair, planes", "Uçakla ilgili başka bir mesleği karttaki meslek sanır.")]),
  "Yazma öncesi sözcük listesi, karttaki bilgilerin tümüyle uyuşmalıdır.", "Job: pilot; workplace: Istanbul Airport; flies to …; passengers: about 180.", "Dört bilgiyi de veren liste C'dir.", kurgu="KG15"),
2: R(sec("D", "She gives them medicine.", [("She starts work at nine.", "'First' cümlesinden önceki bilgiyi sonraki adım sanır."), ("She works at weekends.", "Bir sonraki cümleyi günlük sıranın parçası diye okur."), ("She helps their owners.", "'Helps animals' ifadesini hayvan sahipleriyle karıştırır.")]),
  "Model metinde 'First' ilk adımı, 'Then' ondan sonraki adımı gösterir.", "'First, she checks the animals. Then she gives them medicine.'", "Selin muayeneden sonra ilaç verir.", kurgu="KG17"),
3: N("KG18", "model metin: en sevilen oda", "T2 ile aynı model metin ikinci kez kullanılıyordu",
  "Elif is going to write about her home. First, she studies this model text and finds its features.\n\nI. The writer tells where the home is.\nII. The writer gives a reason for the favourite room.\nIII. The writer compares the flat with another home.\n\n**Which features does the model text have?**",
  sec("B", "I and II", [("Only I", "'Because' ile başlayan neden cümlesini fark etmez."), ("I and III", "Mutfağın büyük olmasını başka bir evle karşılaştırma sanır."), ("II and III", "'Near the harbour' ifadesinin yer bildirdiğini kaçırır.")]),
  "Model metnin özelliği, metinde o özelliği gösteren bir cümleyle kanıtlanır.", "I: 'on the second floor, near the harbour'; II: 'because we cook and talk there'; III için cümle yok.", "Metinde I ve II vardır.",
  uyaran="metin", gorsel_islev="Özellikleri aranan model metin yalnız belgededir.",
  g=lambda y: F.belge(y, "Model Text: My Favourite Room", "We live in a flat on the second floor, near the harbour. It has got two bedrooms and a big kitchen. The kitchen is my favourite room because we cook and talk there every evening. There is an old clock on the wall, and it is always ten minutes late!")),
4: R({"A": "Cümleleri numara sırasıyla alır; plan kişiyi tanıtarak başlıyor.", "C": "Gün içindeki işi başlama saatinden önceye koyar.", "D": "Başlama saatiyle açar, planın 1. adımını atlar."},
  "Cümleler paragraf planındaki adımlarla tek tek eşlenir.", "Adım 1: (2) kim, meslek; adım 2: (4) başlama; adım 3: (1) gün içi; adım 4: (3) akşam.", "Plana uyan sıra 2 – 4 – 1 – 3'tür.", kurgu="KG17"),
5: R(sec("C", "I live in a small wooden house near the forest.", [("My house has got two bedrooms and a fireplace.", "Notlardan bir ayrıntıyı alır; bu cümle bütün konuyu tanıtmaz."), ("Birds sing in our garden every morning in spring.", "En güzel ayrıntıyı seçer ama evi okura tanıtmaz."), ("I live in a small stone house near a big forest.", "Notlardaki 'wooden' sözcüğünü resme bakmadan değiştirir.")]),
  "Konu cümlesi, neyin anlatılacağını genel olarak tanıtır; ayrıntılar sonra gelir.", "Notlar: a small wooden house, near the forest; sonra iki yatak odası, şömine, kuşlar.", "Evi türü ve yeriyle tanıtan cümle C'dir.", kurgu="KG8"),
6: R({"A": "Büyük harf ve noktayı düzeltir, iki fiildeki -s ekini unutur.", "B": "Fiilleri düzeltir; büyük harf ve noktaları koymaz.", "D": "İlk fiili düzeltir, 'he make' yanlışını bırakır."},
  "Düzeltilmiş cümlede büyük harf, -s eki ve nokta birlikte doğru olmalıdır.", "Taslak: 'my uncle work in a factory he make cars'.", "Üç tür yanlışı da düzelten cümle C'dir.", kurgu="KG4"),
7: N("KG7", "duvar boyacısının günü", "Meslek adı bulma sorusuydu; öteki şıklar resimle ilgisizdi",
  "Yusuf's sister is a painter. She paints the walls of new flats. Yusuf makes a table about her day and then writes three sentences.\n\n**Which sentences match Yusuf's table?**",
  sec("B", "First, she chooses the colours. Then she covers the floor. After that, she paints the walls.", [("First, she covers the floor. Then she chooses the colours. After that, she paints the walls.", "İlk iki satırın saatini karşılaştırmadan sırayı değiştirir."), ("First, she chooses the colours. Then she paints the walls. After that, she covers the floor.", "Boyama ile yer örtme işinin saatlerini karıştırır."), ("First, she paints the walls. Then she covers the floor. After that, she chooses the colours.", "Tabloyu aşağıdan yukarıya, son işten başlayarak okur.")]),
  "First, Then ve After that, tablodaki saatlere göre kullanılır.", "8.00 renk seçer → 8.30 yeri örter → 9.00 duvarları boyar.", "Saat sırasına uyan cümleler B'dedir.",
  uyaran="tablo", gorsel_islev="İşlerin saatleri yalnız tablodadır.",
  g=lambda y: F.tablo(y, "My Sister's Working Day", ["Time", "What does she do?"], [["8.00", "chooses the colours"], ["8.30", "covers the floor"], ["9.00", "paints the walls"]], boy=36)),
8: R({"B": "Karttaki 'hospital' bilgisi yerine başka iş yeri yazar.", "C": "'Job' sütunundaki 'nurse' bilgisini yanlış aktarır.", "D": "'Night' bilgisini okumaz, sabah çalıştığını yazar."},
  "Karttan yazılan cümlede meslek, yer ve zaman aynen korunur.", "Mrs Er – nurse – hospital – night.", "Üç bilgiyi de doğru aktaran seçenek A'dır.", kurgu="KG7"),
9: R({"A": "Erken kalkmayı mesleğiyle zıt bir durum sanır.", "C": "Neden ile sonucu ters çevirir; boşluktan sonra sonuç geliyor.", "D": "İki bilgi arasında seçim yapıldığını düşünür."},
  "'So' nedenden sonra gelen sonucu bağlar.", "Neden: çiftçi, inekleri kahvaltıdan önce besliyor; sonuç: erken kalkıyor.", "Boşluğa 'so' gelir.", kurgu="KG17"),
10: R({"A": "Futbol notunun evle ilgisi olmadığını fark etmez.", "B": "Panodaki her notun paragrafa girmesi gerektiğini düşünür.", "D": "Konu dışı II. öneriyi de yararlı sayar."},
  "Paragraftaki her cümle aynı konuyu desteklemelidir.", "Konu dedelerin köy evi: odalar, bahçe (I) ve sevme nedeni (III); maç sonucu (II) konu dışı.", "Yararlı öneriler I ve III'tür.", kurgu="KG8"),
11: R(sec("C", "Most students forgot the -s in third person verbs.", [("More students forgot capital letters than full stops.", "Karşılaştırmayı ters kurar; büyük harf 4, nokta 6 yanlıştır."), ("The number of -s mistakes is smaller than full stops.", "En uzun sütunu en az yapılan yanlış sanır."), ("Full stops and capital letters have the same number.", "Birbirine yakın iki sütunu eşit okur; 6 ve 4'tür.")]),
  "Grafikte en uzun sütun en sık yapılan yanlışı gösterir.", "-s ending 13, full stops 6, capital letters 4.", "En çok unutulan, fiildeki -s ekidir.", kurgu="KG7"),
12: R(sec("B", "the time of the visit", [("the day of the visit", "'On Friday' bilgisini e-postada görmez."), ("the reason for the visit", "'We want to learn about your workers' jobs' cümlesini atlar."), ("the class of the visitors", "'Our class, 6A' ifadesini okumadan geçer.")]),
  "Gezi e-postasında kim, nereye, ne zaman ve niçin bilgileri kontrol edilir.", "6A (kim), factory (yer), Friday (gün), jobs (neden) var; saat yok.", "Eksik bilgi ziyaretin saatidir.", kurgu="KG9"),
13: N("KG9", "evde kalacak kuzene not", "Resme bakıp 'astronot' deme işiydi; şıklar plaj, maç gibi ilgisizdi",
  "Next week Can is going on holiday with his parents. His cousin is going to stay in their flat and water the plants. Can wants to leave a helpful note for him. Before writing, he makes a list of ideas.\n\n**Which list is the most useful for this note?**",
  sec("D", "where the towels are · how the heating works · when to water the plants", [("how old the building is · who lived there before · what colour it was", "Evle ilgili her bilgiyi yararlı sanır, okurun ihtiyacını düşünmez."), ("where we are going · what we will eat there · when we will swim", "Notu kendi tatilini anlatmak için yazar."), ("what my dream house is like · how many floors it has · where it is", "'Home' konusuna uyar ama gerçek evi anlatmaz.")]),
  "Yazmadan önce okurun kim olduğu ve neye ihtiyaç duyacağı düşünülür.", "Okur, evde bir hafta kalıp çiçekleri sulayacak kuzen.", "Ona evde gerekecek bilgileri içeren liste D'dir.",
  uyaran="gorsel", istem="A 12-year-old boy sitting at a desk in his bedroom and thinking with a pencil in his hand and a blank sheet of paper in front of him, a packed suitcase next to the desk, green plants on the window sill, warm afternoon light", gorsel_islev="Not yazma durumunu ve sulanacak bitkileri canlandırır."),
14: R({"B": "Tabloda bir kişi olduğunu görmez, özneyi çoğul yapar.", "C": "'Is' fiilinden sonra sıfat geldiğini bilmez.", "D": "Bilgi veren cümleyi soru cümlesi sanır."},
  "Sıklık zarfı 'am, is, are' fiilinden sonra gelir.", "Ece'nin cümlesi: 'My mum always is busy'; doğrusu 'My mum is always busy'.", "Yanlış olan 'always' sözcüğünün yeridir.", kurgu="KG4"),
15: R(sec("A", "My mum is an engineer at a factory, and my dad is a teacher at a primary school.", [("My mum is an engineer, and my dad is a teacher. They both love their jobs very much.", "Yalnız ilk soruyu cevaplar; iş yerlerini yazmaz."), ("My mum works at a factory, and my dad works at a school. They go there by bus.", "Yalnız ikinci soruyu cevaplar; meslekleri yazmaz."), ("Your mum is a vet at an animal clinic, and your dad is a bus driver. That's great!", "Mia'nın verdiği bilgiyi yineler, kendi ailesini anlatmaz.")]),
  "İyi bir yanıt, e-postadaki soruların tümünü cevaplar.", "'What do your parents do? Where do they work?'", "Hem meslekleri hem iş yerlerini veren yanıt A'dır.", kurgu="KG1"),
16: N("KG8", "arkadaş taslağına geri bildirim", "Şıkların üçü yazmayla ilgisiz bilgi cümlesiydi",
  "The task is to write a cousin's <b>job</b>, <b>workplace</b> and <b>working hours</b>. This is Elif's draft. Her friends read it and write comments.\n\n**Which comment helps Elif to complete the task?**",
  sec("D", "I can see the job and the workplace, but when does he work? Add it.", [("I can see the job and the hours, but where does he work? Add it.", "Taslaktaki 'construction company' bilgisini görmeden eksik sayar."), ("Your draft is very nice, and I liked it a lot. Well done, my friend!", "Övgüyü yeterli geri bildirim sanır; eksiği göstermez."), ("My cousin is an engineer too, and he works for a company in Bursa.", "Taslağı değerlendirmek yerine kendi kuzenini anlatır.")]),
  "Yararlı geri bildirim, görevdeki ölçütlerden hangisinin eksik olduğunu söyler.", "Taslakta engineer (iş) ve construction company (yer) var; çalışma saati yok.", "Eksiği doğru gösteren yorum D'dir.",
  uyaran="metin", gorsel_islev="Değerlendirilecek taslak yalnız belgededir.",
  g=lambda y: K8.sayfa(y, "Elif's Draft: My Cousin", "My cousin Murat is an engineer. He works for a big construction company in Ankara. He uses a computer and draws plans for new bridges. He likes his job because he works with friendly people.", tur="not")),
17: N("KG15", "deniz kıyısındaki evin planı", "Başlık altına not bulma işi yalnız resme bakıyordu; bina havada duruyordu",
  "Ali is planning a text about his uncle's house by the sea. He finds one more note in his bag:\n\n\"The sound of the sea helps me sleep, so I feel happy there.\"\n\n**Where should Ali put this note in his plan?**",
  sec("D", "Part 3", [("the title", "Notun uzun bir düşünce cümlesi olduğunu, başlık olamayacağını görmez."), ("Part 1", "'Sea' sözcüğünü görüp evin yerini anlattığını sanır."), ("Part 2", "'Sleep' sözcüğünden yatak odasını anlattığını düşünür.")]),
  "Not, planda aynı soruya cevap veren bölüme yazılır.", "Not, orada neden mutlu olduğunu söylüyor; 3. bölüm: 'Why do I like it?'", "Not 3. bölüme girer.",
  uyaran="metin", gorsel_islev="Planın bölümleri yalnız çizelgededir.",
  g=lambda y: F.tablo(y, "Plan: My Uncle's House", ["Part", "Question", "My notes"], [["1", "Where is it?", "in Datça, near the beach"], ["2", "What is inside?", "two bedrooms, blue curtains"], ["3", "Why do I like it?", "..."]], boy=34)),
18: R({"A": "Cümle başı ve şehir adlarındaki büyük harfleri, virgülü ve noktayı unutur.", "C": "Virgülü ilk iki şehir arasına değil 'and'den önceye koyar.", "D": "Özne ile fiilin arasına gereksiz virgül koyar."},
  "Özel adlar büyük harfle başlar; listede şehirler virgülle, sonuncusu 'and' ile ayrılır.", "Takvim: Ankara, Izmir, Bursa.", "Kurallara uyan cümle B'dir.", kurgu="KG4"),
19: R(sec("A", "reads the newspaper", [("watches television", "Oturma odasını görünce televizyonu düşünür; resimde televizyon yok."), ("waters the flowers", "Odadaki bitkilere bakar, dedenin elindekini görmez."), ("goes to the office", "'Retired' sözcüğünün artık çalışmadığını anlattığını bilmez.")]),
  "Cümle, resimde görülen eylemle ve metindeki bilgiyle uyuşmalıdır.", "Dede emekli; sandalyede oturuyor, elinde gazete var.", "Boşluğa 'reads the newspaper' gelir.", kurgu="KG15"),
20: R({"A": "Uzunluk karşılaştırmasını kontrol listesinde var sanır.", "C": "Listedeki 1. maddeyi (-s after he/she/it) okumaz.", "D": "Üç soruyu listeyle tek tek karşılaştırmaz."},
  "Kontrol sorusu, listedeki bir maddenin karşılığı olmalıdır.", "Madde 1: -s after he/she/it (I); madde 2: job and workplace (II); uzunlukla ilgili madde yok.", "Listeden gelen sorular I ve II'dir.", kurgu="KG18"),
}
O = {
1: P("KG8", [
  ("Write 4–5 sentences about her: job, workplace, routine and one opinion with a reason.", "She is a doctor. She works at a hospital. She starts work at eight. She checks her patients every day. I think her job is important because she helps ill people.", 10, (5, "Meslek, iş yeri, rutin, görüş ve neden ikişer puandır; sıra ve dil yanlışları anlamı bozuyorsa toplamdan en çok 2 puan düşülür.")),
  ("Read your paragraph again. Write one word that joins two ideas in it and explain its job.", "\"Because\": it gives the reason for my opinion.", 2, (1, "Yalnız sözcüğü yazıp görevini açıklamayan cevap 1 puan alır."))]),
2: P("KG7", [
  ("Write three sentences for Zeynep: the type of home, the rooms and your favourite part.", "I live in a flat on the fourth floor. It has got a living room, a kitchen, two bedrooms and a balcony. I like our balcony best.", 6, (4, "Plana uygun her bilgi 2 puandır; iki bilgi yazan cevap 4 puan alır.")),
  ("Two guests are coming to stay for a night. Write where they can sleep and why.", "They can sleep in the living room because my family sleeps in the two bedrooms.", 3, (1, "Uygun bir oda yazıp plandan neden göstermeyen cevap 1 puan alır."))]),
3: Y("KG14", "otel müdürü amca model metni", "Veteriner Selin metni T2 ile aynıydı ve yalnız bilgi kopyalatıyordu",
  "Your teacher gives you this model text. You are going to use it for your own writing.",
  [("Write the two words that show the order of the uncle's tasks.", "First, Then", 2, (1, "İki sözcükten yalnız birini yazan cevap 1 puan alır.")),
   ("Write the sentence that gives the writer's opinion and explain how you know.", "\"I think his job is tiring but enjoyable.\" The words \"I think\" show an opinion.", 3, (1, "Cümleyi doğru bulup nasıl anladığını yazmayan cevap 1 puan alır.")),
   ("Change the first two sentences of the model. Write about a dentist.", "My aunt Derya is a dentist. She works at a small clinic near the park.", 4, (2, "Yalnız meslek cümlesini doğru değiştiren cevap 2 puan alır."))],
  uyaran="metin", gorsel_islev="Model metin yalnız belgededir.",
  g=lambda y: F.belge(y, "Model Text: My Uncle's Job", "My uncle Selim is a hotel manager. He works at a small hotel near the beach. First, he checks the rooms. Then he talks to the guests. He is very busy in summer, so he never takes a holiday in July. I think his job is tiring but enjoyable.")),
4: P("KG15", [
  ("Write notes about a family member: job, workplace, start time and two routines.", "Job: cook · Workplace: restaurant · Start: 4 p.m. · Routines: buys vegetables, cooks meals", 5, (3, "Her not 1 puandır; üç notu doğru yazan cevap 3 puan alır.")),
  ("Use your notes. Write two sentences and join them with \"so\" or \"because\".", "My father starts work at 4 p.m., so he has lunch with us at home.", 3, (1, "Notları cümleye çevirip bağlacı anlamına uygun kullanmayan cevap 1 puan alır."))]),
5: P("KG8", [
  ("Write one strength of your paragraph and give an example from it.", "I used order words, for example \"first\" and \"then\".", 3, (1, "\"It was good\" gibi, örnek içermeyen cevap 1 puan alır.")),
  ("Write one goal for next time and explain how you will do it.", "I will check the -s endings. I will read my text again and circle the verbs after \"he\" and \"she\".", 4, (2, "Hedefi yazıp nasıl yapacağını açıklamayan cevap 2 puan alır."))]),
}
T[19]["istem"] = "A cosy living room in the morning. One old man with grey hair, a moustache and a brown vest sits in an armchair and reads a newspaper; he holds it open with both hands. A bookshelf, a window and one plant in the background. The newspaper has got only grey lines, no readable writing. No television, no other people."
