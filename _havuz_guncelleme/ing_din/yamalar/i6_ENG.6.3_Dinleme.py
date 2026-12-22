# İngilizce 6 · ENG.6.3_Dinleme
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
def esya(*l):
    """Panel içi: nesneler yan yana."""
    return lambda x, y, w, h: "".join(F.K.ikon(a)(x + w * (i + .5) / len(l), y + h * .55, min(w / len(l) * .85, h * .62)) for i, a in enumerate(l))
T = {
1: R(sec("B", "What the children are wearing", [("What the children eat at school", "Okul bahçesi bilgisinden yemek saatini düşünür; resimde yiyecek yoktur."), ("Which games the children play", "Bahçe sözcüğünden oyun çıkarır; çocuklar yalnız ayakta duruyor."), ("Where the children go on holiday", "Kışlık giysileri tatil hazırlığı sayar; resimde yolculuk ipucu yoktur.")]),
  "Dinlemeden önce resimdeki ortak öge, konuşmanın konusunu tahmin ettirir.", "Dört çocuk ayrı renkte mont, bere, atkı ve eldiven giyiyor.", "Konuşmacılar büyük olasılıkla çocukların giysilerinden söz edecek.", kurgu="KG3"),
2: R({"A": "'Best friend' sözüyle yetinip ilk resmi seçer; bu kız pembe elbise giyiyor.", "B": "Saçın uzunluğuna bakar, rengini ve ceketi kontrol etmez.", "C": "Yalnız 'blue jeans' bilgisini arar; bu kızda kırmızı ceket yoktur."},
  "Dinlenen her ayrıntı (saç, ceket, pantolon) resimlerle tek tek karşılaştırılır.", "Uzun kızıl saç, kırmızı ceket ve mavi kot birlikte yalnız dördüncü kızda var.", "Kerem'in en yakın arkadaşı dördüncü kızdır.", kurgu="KG8"),
3: R({"A": "Podcast'teki 'funny' sözcüğünü duyar, 'brown eyes' bilgisini kaçırır.", "B": "'Short brown hair' ifadesindeki 'short' sözcüğünü duymaz.", "D": "Üç cümlede de tanıdık sözcük duyunca hepsini doğru sayar."},
  "Her cümle, duyulan metindeki ilgili ayrıntıyla karşılaştırılır.", "Ayşe: 'short brown hair and brown eyes', 'very funny but sometimes lazy' diyor.", "Saç kısa olduğu için I yanlış; II ve III doğrudur.", kurgu="KG15"),
4: N("KG8", "karlı günde dağ evine gidiş", "Şık harfleri panel harfleriyle çakışıyordu (A şıkkı 'B'); üç sözcük duyup resmi bulma işi",
  "It is a snowy morning, and Ece is ready to go to the mountains with her uncle. Her mum calls her from the kitchen:\n\n<i>\"Put on your coat, Ece. Don't take your scarf, because it's still wet. Wear your gloves. And take your boots, not your trainers. The snow is deep.\"</i>\n\n**Which picture shows the things Ece should wear?**",
  sec("A", "Picture 1", [("Picture 2", "'Scarf' sözcüğünü duyar, önündeki 'Don't take' uyarısını kaçırır."), ("Picture 3", "'Trainers' sözcüğünü duyar, 'not' ile dışarıda bırakıldığını anlamaz."), ("Picture 4", "Adı geçen her giysiyi alır; istenmeyen atkıyı ve spor ayakkabıyı ayırmaz.")]),
  "Dinlerken yalnız nesne adları değil, 'don't' ve 'not' gibi olumsuzluklar da izlenir.", "Giyilecekler: coat, gloves, boots. Giyilmeyecekler: scarf, trainers.", "Üç doğru eşyayı birlikte gösteren 1. resimdir.",
  uyaran="resim", gorsel_islev="Seçilecek giysi takımları yalnız resimlerdedir.",
  g=lambda y: F.paneller(y, [esya("mont", "eldiven_kis", "bot"), esya("mont", "atki", "bot"), esya("mont", "eldiven_kis", "ayakkabi_cift_kirmizi"), esya("mont", "atki", "ayakkabi_cift_kirmizi")], etiketler=["1", "2", "3", "4"], H=760)),
5: R(sec("B", "He has hurt his arm.", [("He has hurt his ankle.", "'Fell off my bike' sözünden ayağını incittiğini varsayar."), ("He has got a stomachache.", "'My arm hurts' cümlesindeki vücut bölümünü mide ile karıştırır."), ("He has lost his bike.", "'Bike' sözcüğünü duyar, bisikletin kaza bilgisinde geçtiğini anlamaz.")]),
  "Doktorun sorusuna verilen cevapta vücut bölümü ve 'hurts' fiili sorunu bildirir.", "Kerem: 'My arm hurts. I fell off my bike yesterday.'", "Kartın boş satırına kolunu incittiği yazılır.", kurgu="KG15",
  kok="Kerem is at the doctor's. The nurse is filling in his patient card, but one line is empty.\n\nDoctor: \"What's the matter, Kerem?\"\nKerem: \"My arm hurts. I fell off my bike yesterday.\"\n\n**What should the nurse write on the empty line?**"),
6: N("KG4", "sesli mesajdan profil notu", "3 ve 16 ile aynı 'metinle çelişen cümle' kalıbı; kişi bilgisinin neden dinlendiği belli değildi",
  "Mia and Elif are going to meet for the first time. Elif sends Mia a voice message: <i>\"You can find me easily. I've got curly hair and green eyes. I'm not very tall, and I always wear glasses.\"</i>\nMia listens and writes four short notes, but she makes one mistake.\n\n**Which note should Mia change?**",
  sec("A", "Hair: straight", [("Eyes: green", "Göz ve saç bilgisini karıştırır; mesajda 'green eyes' geçiyor."), ("Height: not tall", "'I'm not very tall' cümlesinde 'not' sözcüğünü kaçırıp uzun boylu sanır."), ("Face: glasses", "'Glasses' sözcüğünü yüzle ilgili bir bilgi saymaz.")]),
  "Not, dinlenen bilgiyle aynı anlama gelmelidir; çelişen not düzeltilir.", "Mesaj: curly hair, green eyes, not very tall, glasses.", "'Curly' kıvırcık, 'straight' düz demektir; saç notu yanlıştır.",
  uyaran="metin"),
7: R({"A": "A konuşmacısının 'I always help' sözünü B'ye ait sanır.", "C": "'Laugh' sözcüğünü C konuşmacısından alıp B'ye bağlar.", "D": "'I never give up' sözünü B'nin cümlesi sanır; bu D'nindir."},
  "Kişilik sıfatı, kişinin anlattığı davranıştan çıkarılır.", "B: 'I don't talk much in class.' Az konuşan, çekingen kişi 'shy' olur.", "B konuşmacısını anlatan sözcük 'shy'dır.", kurgu="KG18"),
8: R({"A": "Kahverengi gözün sayısını (12) yeşil göz için alır.", "B": "'Blue' ve 'green' sayılarını karıştırır; sekiz mavi gözün sayısıdır.", "D": "Son söylenen sayıyı (4) seçer; bu siyah gözün sayısıdır."},
  "Duyulan sayı, ait olduğu renkle birlikte not edilir ve grafikte aranır.", "Can: 'Six have got green eyes.' Grafikte 6 değerini III. sütun gösterir.", "Yeşil gözü gösteren sütun III'tür.", kurgu="KG7"),
9: N("KG17", "havuz kuralları", "'Finally' sözcüğünü bulunca biten sıralama; piknik ve giyinme olayı sık tekrarlı",
  "It is the first swimming lesson. The teacher tells the children what to do in the changing room:\n\n<i>\"First, take off your jewellery and put on your swimsuits. Don't put on your swimming caps yet. You need a shower before that. When your caps are on, come to the pool.\"</i>\n\n**What do the children do just before they come to the pool?**",
  sec("D", "put on their caps", [("take off their jewellery", "İlk söylenen işi son adım sanır; 'First' sözcüğünü atlar."), ("put on their swimsuits", "'Just before' ifadesini 'önce' diye anlayıp baştaki işi seçer."), ("have a shower", "'Before that' ifadesini havuza giriş için düşünür; duş boneden öncedir.")]),
  "Sıra, söyleniş sırasından değil 'first', 'before that' ve 'when' sözcüklerinden bulunur.", "Takı çıkar → mayo giy → duş al → bone tak → havuza gel.", "Havuza gelmeden hemen önceki iş bone takmaktır.",
  uyaran="metin"),
10: R(sec("C", "Personality is more important than appearance.", [("Appearance is more important than personality.", "Karşılaştırmanın yönünü ters çevirir; 'than' sözcüğünden önce 'being kind' var."), ("Kind people aren't usually beautiful.", "'More important than' ifadesini 'biri varsa öteki yoktur' diye yorumlar."), ("Beautiful people are usually kinder.", "İki sıfatı aynı kişide birleştirir; Kerem böyle bir ilişki kurmaz.")]),
  "'Kind' kişiliği, 'beautiful' görünüşü anlatır; 'more important than' ilkini öne çıkarır.", "Kerem: 'being kind is more important than being beautiful.'", "Bu görüş 'kişilik görünüşten önemlidir' demektir.", kurgu="KG7"),
11: N("KG6", "takı tezgâhı", "Resimdeki elbise havada duruyor; cevap yalnız resme bakınca bulunuyordu",
  "Ayşe is at a jewellery shop with her brother. They want to buy a present for their grandma.\n\nShop assistant: \"Would you like to see this one? You wear it around your neck.\"\nAyşe: \"No, thank you. Grandma has already got one. We'd like something for her arm, just above her hand.\"\n\n**What do Ayşe and her brother want to buy?**",
  sec("A", "a bracelet", [("a necklace", "Satıcının gösterdiği takıyı alır; Ayşe'nin 'No, thank you' cevabını atlar."), ("a wallet", "'Hand' sözcüğünden elde taşınan bir eşya düşünür."), ("an earring", "Takı olduğunu anlar ama 'arm' ile 'ear' sözcüklerini karıştırır.")]),
  "Adı söylenmeyen eşya, takıldığı vücut bölümünden bulunur.", "'Around your neck' kolyeyi anlatır ve istenmez; 'for her arm, just above her hand' bileziği anlatır.", "Almak istedikleri takı bileziktir (bracelet).",
  uyaran="metin"),
12: R(sec("C", "Picture 3", [("Picture 1", "'White hair' bilgisini nine için alır; bu resim dedeyi gösterir."), ("Picture 2", "'Moustache' ile anlatılan babayı seçer."), ("Picture 4", "Kadın olduğu için bu resmi seçer; saçı gri değildir.")]),
  "Kişi, kendisi için söylenen iki ayrıntının birlikte bulunduğu resimde aranır.", "Nine: gri saçlı ve gözlüklü. Bu iki özellik birlikte 3. resimde var.", "Yusuf'un ninesi 3. resimdeki kişidir.", kurgu="KG8",
  gorsel_islev="Aile bireylerinin görünüşü yalnız resimlerdedir.",
  g=lambda y: F.izgara(y, ["dede_on_duz", "baba_on_duz", "nine_on_duz", "anne_on_duz"], ["1", "2", "3", "4"], boy_oran=0.8)),
13: R(sec("D", "homework", [("curly", "Saç biçimini bir insan betimlemesi saymaz."), ("patient", "'Patient' sözcüğünü yalnız 'hasta' anlamıyla bilir; sabırlı demektir."), ("moustache", "Yüzle ilgili sözcüğü tanımadığı için konu dışı sanır.")]),
  "Başlık, hangi sözcük alanının duyulacağını gösterir: görünüş ve kişilik.", "curly saç, moustache yüz, patient kişilik sözcüğüdür; homework okul işidir.", "Videoda duyulması beklenmeyen sözcük 'homework'tür.", kurgu="KG9"),
14: N("KG8", "alışveriş merkezi kayıp çocuk anonsu", "Resimde şapka ve gözlük havada duruyordu; şıklar panel harfleriyle çakışıyordu",
  "Ece is in a big shopping centre when she hears this announcement:\n\n<i>\"We are looking for a five-year-old boy. He is wearing a yellow raincoat and red trainers. He has got a toy in his hand. It's a car, not a teddy bear.\"</i>\n\n**Which picture shows the boy's things?**",
  sec("B", "Picture 2", [("Picture 1", "'Teddy bear' sözcüğünü duyar, 'not' ile dışlandığını kaçırır."), ("Picture 3", "'Raincoat' ile 'coat' sözcüklerini karıştırıp kırmızı montu seçer."), ("Picture 4", "'Trainers' sözcüğünü bot anlamında kullanır; öteki iki eşya doğrudur.")]),
  "Üç ayrıntının (yağmurluk, spor ayakkabı, oyuncak) aynı resimde bulunması gerekir.", "yellow raincoat + red trainers + toy car (not a teddy bear).", "Üçünü birden gösteren 2. resimdir.",
  uyaran="resim", gorsel_islev="Çocukların eşyaları yalnız resimlerdedir.",
  g=lambda y: F.paneller(y, [esya("yagmurluk", "ayakkabi_cift_kirmizi", "oyuncak_ayi"), esya("yagmurluk", "ayakkabi_cift_kirmizi", "araba_mavi"), esya("mont", "ayakkabi_cift_kirmizi", "araba_mavi"), esya("yagmurluk", "bot", "araba_mavi")], etiketler=["1", "2", "3", "4"], H=760)),
15: N("KG8", "podcast sonrası yorumlar", "'Hastayım, partine gelemem' olayı birçok birimde var; çıktı dinleneni kendi yaşamına bağlamayı istiyor",
  "Class 6B listens to a podcast. A girl says: <i>\"I was very shy at my old school. Last year I joined the drama club, and now I'm more social.\"</i>\nMs Kaya says, \"Now connect the podcast with your own life.\" Four students write a comment.\n\n**Which comment does what Ms Kaya wants?**",
  sec("B", "I'm quiet too, so I want to join the chess club and meet new people.", [("The girl joined the drama club last year, and she is more social now.", "Dinlenen metni özetlemeyi kendi yaşamıyla bağ kurmak sanır."), ("The girl speaks very clearly, and I think she has got a lovely voice.", "'I think' görünce kişisel sanır; yorum konuşmacının sesiyle ilgilidir."), ("Shy students should join a club, because clubs are good for everyone.", "Genel bir öneriyi seçer; yazan kişi kendinden söz etmez.")]),
  "Kendi yaşamına bağlamak, dinlenen durumla kişinin kendi durumu arasında ilişki kurmaktır.", "A özet, C ses hakkında görüş, D genel öneri; B'de öğrenci kendi çekingenliğini ve planını anlatır.", "İstenen yorum B'dir.",
  uyaran="metin"),
16: R(sec("C", "Ece's row", [("Kerem's row", "Yeşil tişörtü duyduğu hâlde satırı yeniden kontrol etmez; satır doğrudur."), ("Yusuf's row", "'Trousers' ile 'T-shirt' sözcüklerini karıştırır; satır doğrudur."), ("Can's row", "'Trainers' sözcüğünü duymadığını sanır; öğretmen son cümlede söyler.")]),
  "Tablodaki her satır, öğretmenin o öğrenci için söylediğiyle karşılaştırılır.", "Öğretmen Ece için 'a yellow skirt' diyor, tabloda 'yellow T-shirt' yazıyor.", "Düzeltilmesi gereken satır Ece'nin satırıdır.", kurgu="KG4",
  kok="The drama teacher tells the students what to wear in the play:\n\n<i>\"Kerem, you've got the green T-shirt. Ece, you're wearing the yellow skirt. Yusuf, the black trousers are for you. And Can, wear your white trainers.\"</i>\n\nA student writes the information in a table.\n\n**Which row should the student correct?**",
  uyaran="tablo", gorsel_islev="Öğrencinin yazdığı bilgiler yalnız tablodadır.",
  g=lambda y: F.tablo(y, "Clothes for the Play", ["Student", "Clothes"], [["Kerem", "green T-shirt"], ["Ece", "yellow T-shirt"], ["Yusuf", "black trousers"], ["Can", "white trainers"]], avatarlar=["kerem", "ece", "yusuf", "can"], boy=38)),
17: R(sec("A", "She is a calm and intelligent girl.", [("She is a noisy and lazy girl.", "'Quiet' ve 'clever' sözcüklerinin zıt anlamlarını seçer."), ("She is a clever girl with short hair.", "'Ponytail' sözcüğünü bilmez; at kuyruğu uzun saçla yapılır."), ("She is a quiet girl with a computer.", "'She's reading a book' cümlesini kaçırıp başka bir eşya seçer.")]),
  "Duyulan sıfatlar yakın anlamlı sözcüklerle yeniden söylenebilir.", "'Quiet' sakin (calm), 'very clever' zeki (intelligent) demektir.", "Yeni öğrenci sakin ve zeki bir kızdır.", kurgu="KG7"),
18: R(sec("A", "Drink a lot of water and stay in bed.", [("Do a lot of sport and get up early.", "Sağlıklı yaşam önerisini hasta öğrenciye verilecek öneri sanır."), ("Go to school and study for your exam.", "'Student' sözcüğüne bakıp okulla ilgili bir cümle bekler."), ("Eat some chips and play computer games.", "Evde dinlenmeyi oyun oynamak olarak düşünür; afişte bunlar yoktur.")]),
  "Konuşan kişi, dinleyen kişi ve afiş, duyulacak cümleleri tahmin ettirir.", "Doktor hasta öğrenciyle konuşacak; afişte 'Drink a lot of water. Rest in bed.' yazıyor.", "Duyulması beklenen cümle A'dır.", kurgu="KG15"),
19: R({"A": "Görünüş ile kişiliği yer değiştirir; aynı olan görünüşleridir.", "B": "İkizlerin özelliklerini birbirine karıştırır; dışa dönük olan Ece'dir.", "C": "'Long brown hair' ayrıntısını duymaz, tersini seçer."},
  "'But' sözcüğü, benzerlikten farklılığa geçildiğini gösterir.", "Aynı: long brown hair, brown eyes. Farklı: Ece 'outgoing', Ayşe 'shy'.", "Görünüşleri aynı, kişilikleri farklıdır.", kurgu="KG2"),
20: R(sec("D", "white", [("black", "Ayakkabının rengini gömleğin rengi sanır."), ("blue", "'Blue' sözcüğünü duyar, önündeki 'Don't wear' uyarısını kaçırır."), ("red", "Şapkanın rengini gömlek satırına yazar.")]),
  "Not alırken duyulan renk, ait olduğu giysiyle eşlenir.", "Öğretmen: 'Don't wear your blue school shirt. Wear a white one …'; 'one' gömleğin yerini tutar.", "Notun 'shirt' satırına 'white' yazılır.", kurgu="KG15",
  kok="The teacher talks about the school play, and Kerem writes a note:\n\nTeacher: <i>\"Don't wear your blue school shirt for the play. Wear a white one, with black shoes and a red cap.\"</i>\n\n**Which word completes Kerem's note?**"),
}
O = {
1: P("KG8", [
  ("Write the names under pictures 1–4.", "1 Ms Kaya, 2 Dad, 3 Grandpa, 4 Mr Demir", 4, (2, "Doğru yazılan her ad 1 puandır; iki kişiyi doğru eşleştiren cevap 2 puan alır.")),
  ("Dad and Mr Demir have both got black hair and a moustache. Explain how you know which picture is Dad.", "Dad is wearing a checked shirt, but Mr Demir is wearing a green apron.", 3, (1, "Yalnız resim numarasını yazıp giysi farkını belirtmeyen cevap 1 puan alır."))],
  kok="Ece is talking about four people in her family photos:\n<i>\"Mr Demir is our neighbour. He has got a moustache and he is wearing a green apron. Ms Kaya has got long hair. Grandpa has got a walking stick. Dad has got a moustache too, and he is wearing a checked shirt.\"</i>"),
2: Y("KG8", "okul radyosu sınıf temsilcisi adayları", "Hastalık ve öneri işi Konuşma ve Yazma birimlerinde de var",
  "On the school radio, two students want to be the class president. Class 6A listens to them:\n\nSelin: <i>\"I'm organised and I'm always on time. But I'm a little shy.\"</i>\nMert: <i>\"I'm social and I've got lots of friends. But my desk is never tidy!\"</i>",
  [("Write one strong side and one weak side of each student.", "Selin: organised, shy. Mert: social, not tidy.", 4, (2, "Doğru yazılan her özellik 1 puandır; yalnız bir öğrencinin iki özelliğini yazan cevap 2 puan alır.")),
   ("The president has to talk to every student and to the teachers. Choose the better student for this job. Give a reason from the radio talk.", "Mert is better because he is social and has got lots of friends. / Selin is better because she is organised and always on time. (Radyodaki bilgiye dayanan her iki seçim kabul edilir.)", 4, (2, "Bir öğrenci seçip gerekçesini radyodaki bilgiye bağlamayan cevap 2 puan alır."))]),
3: P("KG15", [
  ("Complete the two empty rows of the table with the information in the programme.", "Personality: Ece – outgoing, Ayşe – shy. Hobby: Ece – dancing, Ayşe – reading.", 4, (2, "Doğru doldurulan her kutu 1 puandır; iki kutuyu dolduran cevap 2 puan alır.")),
  ("Write one similarity and one difference between the twins. Use \"both\" and \"but\".", "They have both got long brown hair, but Ece is outgoing and Ayşe is shy.", 4, (2, "Yalnız benzerliği ya da yalnız farkı doğru yazan cevap 2 puan alır.")),
  ("Write which twin is more like you. Give a reason.", "I'm more like Ayşe because I like reading too.", 2, (1, "Yalnız ad yazıp gerekçe göstermeyen cevap 1 puan alır."))]),
4: Y("KG8", "tiyatro kulübü kostüm sandığı", "T4 ile aynı 'kar yağıyor' olayı; resmin sağındaki tişört kesik", 
  "The drama club needs clothes for a play about a farmer. The teacher leaves a phone message for Aunt Sevgi, who has got a box of old clothes:\n\n<i>\"We need a big hat, a pair of boots and a checked shirt. We've already got trousers. The hat is for the sun, so it can't be a woolly one.\"</i>",
  [("Write the three things that the drama club needs.", "a (sun) hat, boots, a checked shirt", 3, (2, "Doğru yazılan her eşya 1 puandır; iki eşyayı yazan cevap 2 puan alır.")),
   ("Aunt Sevgi brings a woolly hat and a pair of trousers. Explain why the club can't use them.", "The hat is for the sun, so a woolly hat isn't right. They have already got trousers.", 4, (2, "Yalnız şapkanın ya da yalnız pantolonun nedenini yazan cevap 2 puan alır."))]),
5: P("KG9", [
  ("Write three words that you expect to hear in the text.", "kind, funny, tall (Görünüş, kişilik ya da arkadaşlıkla ilgili her sözcük kabul edilir.)", 3, (2, "Konuya uygun her sözcük 1 puandır; iki uygun sözcük yazan cevap 2 puan alır.")),
  ("Choose one of your words. Explain why you expect it.", "I expect \"kind\" because people talk about their friend's personality.", 3, (1, "Sözcüğü yineleyip başlıkla ilgisini kurmayan cevap 1 puan alır."))]),
}
