# İngilizce 6 · ENG.6.4_Dinleme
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
1: R(sec("C", "Jobs in their families", [("Clothes that they like", "Kişilerin giysilerine bakar; bunlar iş giysileridir."), ("Shops in their town", "Yeşil önlüklü esnafa bakıp konunun dükkânlar olduğunu sanır."), ("Illnesses and doctors", "Yalnız ilk kişiye bakar; öteki üç kişi doktor değildir.")]),
  "Dinlemeden önce resimlerin ortak yanı bulunur ve konu tahmin edilir.", "Doktor, itfaiyeci, çiftçi ve esnaf: dördü de iş giysisiyle duruyor.", "Konuşmacılar büyük olasılıkla mesleklerden söz edecek.", kurgu="KG3"),
2: R({"A": "'White coat' ayrıntısıyla yetinir; bu kişi laboratuvarda çalışan bir bilim insanıdır, erkektir.", "C": "'Helps people' sözünü temizlik görevlisine yorar; beyaz önlüğü yoktur.", "D": "Beyaz kıyafeti görür, 'hospital' bilgisini atlar."},
  "Dinlenen üç ipucu (iş yeri, yaptığı iş, giysi) aynı kişide aranır.", "hospital, helps sick people, white coat ve 'my mother' (kadın).", "Üç ipucuna uyan ikinci kişidir.", kurgu="KG8"),
3: N("KG15", "iki işte çalışan anne", "Çiftçinin günü O3 ile aynı olay ve aynı sıra",
  "In a class podcast, Kerem talks about his mum:\n\n<i>\"My mum has got two jobs. In the mornings, she's a manager at a small hotel. In the evenings, she teaches painting. She doesn't go out for this job; she turns on the computer in our living room. She works all hours!\"</i>\n\nI. Kerem's mum works at a hotel in the mornings.\nII. She takes painting lessons in the evenings.\nIII. She does her second job at home.\n\n**Which statements are correct according to the podcast?**",
  sec("B", "I and III", [("Only I", "'In our living room' ifadesinin evi gösterdiğini fark etmez."), ("II and III", "'Teaches' (öğretir) ile 'takes lessons' (ders alır) ifadelerini karıştırır."), ("I, II and III", "Üç cümlede de tanıdık sözcük duyunca hepsini doğru sayar.")]),
  "Aynı bilgi başka sözcüklerle söylenebilir; kimin öğrettiğine ve nerede çalıştığına dikkat edilir.", "'manager at a small hotel' → I doğru. 'she teaches painting' → II yanlış. 'computer in our living room' → III doğru.", "Doğru cümleler I ve III'tür.",
  uyaran="metin"),
4: N("KG8", "yedek anahtarın yeri", "Meslek–iş yeri eşleştirmesi 7, 13 ve 16'da da var; cevap resimde duruyordu",
  "Zeynep is at the door of her aunt's flat, and she can't find the key. Her aunt speaks on the phone:\n\n<i>\"Our neighbour, Mrs Ak, has got the key to the building. The key to the flat is upstairs. Don't look in the drawer; it's broken. There is a shelf next to the mirror. The key is in the small box there.\"</i>\n\n**Where is the key to the flat?**",
  sec("D", "in a box on the shelf", [("at Mrs Ak's home", "Binanın anahtarı ile dairenin anahtarını karıştırır."), ("in the broken drawer", "'Don't look' uyarısını kaçırıp çekmeceyi seçer."), ("behind the mirror", "'Next to the mirror' ifadesini 'arkasında' diye anlar.")]),
  "Dinlerken iki anahtar ayrılır ve olumsuz cümledeki yer elenir.", "building → Mrs Ak; flat → aynanın yanındaki rafta, küçük kutuda.", "Dairenin anahtarı raftaki kutudadır.",
  uyaran="metin"),
5: R({"A": "Ofis sütununu en uzun gördüğü için hatalı sanır; 8 doğrudur.", "C": "6 değerini iki sütunda görür, hastaneninkini yanlış sayar; öğretmen hastane için 'six' diyor.", "D": "En kısa sütunu hatalı sanır; öğretmen çiftlik için 'two' diyor."},
  "Dinlenen her sayı, grafikteki aynı iş yerinin sütunuyla karşılaştırılır.", "Öğretmen: office 8, hospital 6, shop 4, farm 2. Grafik: shop sütunu 6.", "Yanlış çizilen sütun 'shop' sütunudur.", kurgu="KG4"),
6: R({"A": "'House' ve 'flat' farkını bilmez; ikinci resim bahçeli müstakil evdir.", "B": "'City centre' bilgisini atlar; üçüncü ev köy evidir.", "D": "Ahşap eve bakar; 'fifth floor' ve 'lift' bu evde olamaz."},
  "'Flat' bir apartmandaki dairedir; kat, asansör ve daire sayısı bunu gösterir.", "'flat on the fifth floor', 'twenty flats in our building', 'a lift'.", "Çok katlı bina birinci resimdedir.", kurgu="KG8"),
7: R(sec("A", "He is a factory worker.", [("He is a car mechanic.", "'Cars' sözcüğüne bakar; tamirci araba yapmaz, onarır."), ("He is a firefighter.", "'Helmet' ayrıntısını itfaiyeciyle eşler, 'factory' sözcüğünü atlar."), ("He is a taxi driver.", "'Cars' sözcüğünden araba kullandığını düşünür.")]),
  "Meslek, tek sözcükten değil iş yeri + iş + giysi ipuçlarının birleşiminden bulunur.", "'works in a factory', 'makes cars', 'wears a helmet'.", "Yusuf'un amcası fabrika işçisidir.", kurgu="KG15"),
8: R(sec("B", "She works on Thursday but not on Sunday.", [("She works on Monday but not on Tuesday.", "Tabloda salı gününün tik işaretini görmez."), ("She works on Saturday but not on Friday.", "Haftanın günlerini bir gün kaydırarak okur."), ("She works on Friday, and she finishes early.", "'On Wednesdays I finish early' bilgisini cumaya taşır.")]),
  "Tablodaki işaretlerle duyulan 'from Monday to Friday' bilgisi birleştirilir.", "Pazartesi–cuma çalışıyor, cumartesi ve pazar çalışmıyor; erken bitirdiği gün çarşamba.", "İki kaynağa da uyan cümle B'dir.", kurgu="KG15"),
9: R(sec("D", "start, finish, uniform", [("rain, wind, cloudy", "12.00'deki 'Weather and Traffic' programının sözcüklerini seçer."), ("goal, match, team", "11.00'deki 'Sports News' programının sözcüklerini seçer."), ("song, guitar, singer", "9.00'daki 'Morning Music' programının sözcüklerini seçer.")]),
  "Programın adı ve kısa açıklaması, duyulacak sözcükleri tahmin ettirir.", "'A Day at Work': bir hemşire, pilot ve aşçı işlerini anlatacak.", "İşe başlama, bitirme ve iş giysisi sözcükleri D'dedir.", kurgu="KG9"),
10: R({"B": "'Then' sözcüğünü atlar, işe gidişi kahvaltıdan önceye koyar.", "C": "Hastalarla ilgilenmeyi hastaneye gitmeden önce yazar.", "D": "'In the morning' ile 'in the afternoon' ifadelerini yer değiştirir."},
  "Sıra 'then', 'in the morning' ve 'in the afternoon' sözlerinden bulunur.", "Kahvaltı (2) → arabayla işe (4) → hasta kontrolü (1) → toplantı (3).", "Doğru sıra 2 – 4 – 1 – 3'tür.", kurgu="KG17"),
11: N("KG15", "taşınma günü eşya yerleştirme", "Cevap resimdeki evin duvarına bakınca bulunuyor, dinleme gerekmiyordu",
  "It is moving day. Ali's mum talks to the men who are carrying the furniture:\n\n<i>\"The bookshelf goes to the big room upstairs. The carpet is for the living room downstairs. Please put the mirror next to the bookshelf. And the old refrigerator isn't coming with us; it's for our neighbour.\"</i>\n\n**Which two things do the men carry upstairs?**",
  sec("A", "the bookshelf and the mirror", [("the bookshelf and the carpet", "'Downstairs' ile 'upstairs' sözcüklerini karıştırır."), ("the carpet and the refrigerator", "Üst kata gitmeyen iki eşyayı seçer; soruyu ters anlar."), ("the mirror and the refrigerator", "Komşuya verilecek eşyanın da taşındığını sanır.")]),
  "Bir eşyanın yeri, başka bir eşyaya göre de söylenebilir.", "bookshelf → upstairs; mirror → 'next to the bookshelf', yani o da üst katta. carpet → downstairs; refrigerator → komşuya.", "Üst kata kitaplık ve ayna çıkar.",
  uyaran="metin"),
12: R(sec("C", "Because he protects the shopping centre after it closes.", [("Because he sells things in a shop until midnight.", "'Shopping centre' sözüne bakıp onu satıcı sanır."), ("Because he protects the shops when people are inside.", "'When it is closed' ifadesini açık saatler diye anlar."), ("Because he cleans the shopping centre before it opens.", "'Security guard' mesleğini temizlik görevlisiyle karıştırır.")]),
  "Neden 'because' ile söylenir; karttaki saatler de bunu destekler.", "Baba: 'I protect the shopping centre when it is closed.' Kart: dükkânlar 22.00'de kapanıyor, mesaisi 22.00–06.00.", "Baba, kapanan alışveriş merkezini koruduğu için gece çalışır.", kurgu="KG17"),
13: R({"A": "Çocukların iş yerlerini birer sıra kaydırarak eşler.", "B": "'Grows vegetables' sözünü fırınla, ekmeği çiftlikle eşler.", "C": "Ece'nin bilgisayar bilgisini Zeynep'e verir."},
  "Her çocuğun söylediği iş, tablodaki nesneyle ve iş yeriyle eşlenir.", "computers → office (Ece); vegetables → farm (Emre); bread → bakery (Zeynep).", "Üçünü de doğru veren eşleşme D'dir.", kurgu="KG7"),
14: N("KG3", "dinleme öncesi anahtar sözcükler", "Resmin adını söyleme işi; şıklarda uzay gibi ilgisiz yerler vardı",
  "Before a listening activity, Ms Kaya writes five words on the board: <b>key – boxes – new address – furniture – neighbours</b>. She says, \"You will hear these words in a family's story.\"\n\n**What is the story probably about?**",
  sec("B", "A family who is moving to another home", [("A family who is packing for a beach holiday", "'Boxes' sözcüğünü bavul gibi düşünür; tatilde mobilya taşınmaz."), ("A family who is buying a present for a neighbour", "'Boxes' ve 'neighbours' sözcüklerini hediye ile birleştirir."), ("A family who is waiting for a letter at home", "'Address' sözcüğünden mektup beklendiğini çıkarır.")]),
  "Sözcüklerin hepsini birden açıklayan konu en olası konudur.", "Anahtar, koliler, yeni adres, mobilya ve komşular birlikte taşınmayı anlatır.", "Öykü büyük olasılıkla başka bir eve taşınan bir aile hakkındadır.",
  uyaran="metin"),
15: R({"A": "'I can't see my family' cümlesindeki olumsuzluğu kaçırır.", "C": "Aileyle telefonla konuşmayı görüşmek sayar, deneyleri atlar.", "D": "'I call them' sözünden ailesini gördüğünü çıkarır."},
  "Cümlelerin her biri, astronotun sözleriyle ayrı ayrı karşılaştırılır.", "'I do experiments every day' → I. 'I can't see my family' → II yanlış. 'I live on a space station' → III.", "Doğru cümleler I ve III'tür.", kurgu="KG3"),
16: R(sec("C", "He is a baker.", [("He is a waiter.", "'Here you are' sözünü lokantada söylenmiş sanır."), ("He is a cook.", "'Bake' sözcüğünü 'cook' ile aynı sayar; adam yalnız ekmek pişirip satıyor."), ("He is a farmer.", "'At four every morning' ifadesinden erken kalkan çiftçiyi düşünür.")]),
  "Meslek adı söylenmediğinde yapılan iş ve satılan ürün ipucu verir.", "'Two loaves of bread', 'I bake them at four every morning.'", "Ekmeği pişirip satan kişi fırıncıdır (baker).", kurgu="KG6"),
17: R({"B": "'The day after Tuesday' ifadesini atlayıp salı gününü (8) okur.", "C": "Bir gün fazla ilerler ve perşembeyi (6) okur.", "D": "Haftanın ilk sütunu olan pazartesiyi (10) okur."},
  "Önce sözü edilen gün bulunur, sonra o günün sütunu okunur.", "Salıdan sonraki gün çarşamba; 'one hour less' → 8 − 1 = 7; grafikte çarşamba 7.", "Can'ın annesi o gün yedi saat çalışır.", kurgu="KG15"),
18: N("KG6", "radyoda meslek bulmacası", "Soru sözcüğü boşluğu Dil Bilgisi birimindeki sorularla aynı; balon cevabı veriyordu",
  "On a radio game, listeners guess the speaker's job:\n\n<i>\"I ask people a lot of questions, but I'm not a detective or a teacher. I write their answers while they are speaking. In the evening, I send my text to the newspaper, and you read it the next morning.\"</i>\n\n**What is the speaker's job?**",
  sec("D", "a journalist", [("a detective", "'Ask a lot of questions' ipucuna bakar, 'I'm not a detective' sözünü kaçırır."), ("a lawyer", "Soru sorma ve yazma işlerini avukatla eşler, gazeteyi atlar."), ("an author", "'Write' ve 'read' sözcüklerini kitap yazarına yorar.")]),
  "Bir ipucu birçok mesleğe uyabilir; hepsine birden uyan meslek seçilir.", "Soru sorar, cevapları yazar, metni gazeteye gönderir; dedektif ya da öğretmen değildir.", "Konuşan kişi gazetecidir (journalist).",
  uyaran="metin"),
19: R({"A": "'Detached house' ifadesini daire sanır.", "B": "Bahçeyi doğru bulur, 'flat' ile 'detached house' farkını bilmez.", "D": "Yatak odası sayısını doğru okur, ev türünü yanlış anlar."},
  "Dinlenen bilgi ile evin planı aynı cümleyi destekliyorsa cümle doğrudur.", "Ece: detached house, garden, three bedrooms. Planda bahçe ve üç yatak odası var.", "Ev müstakil olduğu için II yanlış; I ve III doğrudur.", kurgu="KG15"),
20: R(sec("B", "A retired teacher still helps children.", [("Children should read a book every Saturday.", "'Every Saturday' ayrıntısını konuşmanın verdiği öğüt sanır."), ("The library is looking for new teachers.", "'Teacher' ve 'library' sözcüklerinden iş ilanı çıkarır."), ("Old people have lots of free time.", "Emekli olma bilgisini genelleyip ana düşünce yapar.")]),
  "Ana düşünce, konuşmanın bütün cümlelerini kapsar.", "Nine emekli öğretmen; kütüphanede gönüllü; her cumartesi çocuklara öykü okuyor.", "Emre, ninesinin emekli olsa da çocuklara yardım ettiğini anlatıyor.", kurgu="KG3"),
}
O = {
1: Y("KG8", "komşunun evine göz kulak olma", "İtfaiyeci bilgisi T1, T4 ve başka birimlerde de var; iki alt soru da tek sözcük istiyordu",
  "Mrs Arslan is going to a festival in Adana for a week. Before she leaves, she talks to Defne at the entrance of the building:\n\n<i>\"Can you look after my flat, please? The plants need water on Monday and Thursday. Don't open the curtains; the sun is bad for my carpet. While I'm away, the heating stays off. Oh, and my sister is coming on Friday. She's got a key, so please make her feel at home!\"</i>",
  [("Write two things that Defne should do.", "She should water the plants on Monday and Thursday. She should be nice to Mrs Arslan's sister on Friday.", 4, (2, "Doğru yazılan her iş 2 puandır.")),
   ("Explain why Defne shouldn't open the curtains.", "Because the sun is bad for the carpet.", 2, (1, "Yalnız \"the sun\" yazıp halıyı belirtmeyen cevap 1 puan alır.")),
   ("On Friday, Defne hears a noise in the flat, but she isn't worried. Explain why.", "Because Mrs Arslan's sister is there. She has got a key.", 3, (1, "\"It's Friday\" yazıp kız kardeşi belirtmeyen cevap 1 puan alır."))]),
2: P("KG7", [
  ("Write the most common home type and the number of students.", "Flat. Twelve students live in flats.", 2, (1, "Yalnız ev türünü ya da yalnız sayıyı yazan cevap 1 puan alır.")),
  ("Compare detached houses and village houses. Write one sentence with \"more … than\".", "More students live in detached houses than in village houses.", 3, (1, "İki ev türünü yazıp \"than\" ile karşılaştırmayan cevap 1 puan alır.")),
  ("A student says, \"There are twenty-five students in the survey.\" Decide if this is right. Use the numbers to explain.", "It isn't right. 12 + 5 + 3 = 20 students.", 3, (1, "\"It isn't right\" yazıp toplamı göstermeyen cevap 1 puan alır."))]),
3: P("KG17", [
  ("Write what the farmer does at six o'clock and in the afternoon.", "He milks the cows at six. He sells vegetables at the market in the afternoon.", 4, (2, "İki işten yalnız birini zamanıyla doğru yazan cevap 2 puan alır.")),
  ("The farmer says, \"I go to bed at nine.\" Explain why. Use his routine.", "He goes to bed early because he gets up at five and works all day.", 3, (1, "\"He is tired\" yazıp erken kalkmasını ya da işini belirtmeyen cevap 1 puan alır."))]),
4: P("KG9", [
  ("Write three words that you expect to hear in the talk.", "work, office, meeting (Meslek, iş yeri ya da iş günüyle ilgili her sözcük kabul edilir.)", 3, (2, "Konuya uygun her sözcük 1 puandır; iki uygun sözcük yazan cevap 2 puan alır.")),
  ("Write one question that you want the speaker to answer. Explain why you chose it.", "Where does your mum work? I want to know because the title doesn't tell the workplace.", 4, (2, "Doğru soruyu yazıp neden seçtiğini açıklamayan cevap 2 puan alır."))]),
5: P("KG17", [
  ("Write Ali's mum's job and what she does.", "She is a pilot. She flies to different countries.", 2, (1, "Yalnız mesleği ya da yalnız yaptığı işi yazan cevap 1 puan alır.")),
  ("Explain why Ali's grandma lives with them. Write one full sentence.", "Because his mum is often away for three days, so grandma takes care of the family.", 3, (1, "Yalnız \"his mum is a pilot\" yazan, evde olmadığını belirtmeyen cevap 1 puan alır.")),
  ("Write one good thing and one difficult thing about Ali's mum's job for the family.", "Good: she sees different countries. Difficult: they miss her when she is away.", 4, (2, "Yalnız iyi yönü ya da yalnız zor yönü yazan cevap 2 puan alır."))]),
}
T[6]["istem"] = "Four separate panels side by side, each showing one home standing firmly on the ground with a little scenery. Panel 1: a tall modern block of flats with many windows in a city street. Panel 2: a two-floor detached house with a red roof and a garden. Panel 3: a stone village house among hills. Panel 4: a two-floor wooden house near a forest. No people. Leave an empty strip under each panel for a number."
T[7]["istem"] = "Inside a car factory. One man aged about 35 with a white helmet and an orange safety vest stands next to a blue car on an assembly line and holds a tool. Robot arms and unfinished cars in the background. No fire, no taxi sign, no other people in front."
T[16]["istem"] = "Early morning in a small bakery shop. A man with a white apron stands behind a wooden counter and gives two loaves of bread in a paper bag to a woman in an orange jumper. Shelves full of bread and an oven behind the man. All the bread is on shelves, on the counter or in the bag. No vegetables, no other customers."
O[3]["istem"] = "An open-air village market in the afternoon. A farmer aged about 60 with a flat cap and a checked shirt stands behind a wooden stall with carrots, potatoes and tomatoes in boxes and talks to three students aged 11 with school bags. No clock, no price tags, no cows."
