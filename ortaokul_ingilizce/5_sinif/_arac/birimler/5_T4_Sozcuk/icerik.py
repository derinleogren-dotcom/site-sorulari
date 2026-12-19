# 5. sınıf · Theme 4 Family Life · Sözcük (V1) · 20 test + 5 OYSS
exec(open(KOK + "/birimler/_t4ortak.py", encoding="utf-8").read())

# 1
T("Görsel seçenek", "kolay", "V1",
  "Ali's grandmother has a special hobby. Ali writes about her in his diary:\nMy grandmother loves <b>knitting</b>. She makes warm scarves for us every winter.\n\n**Which picture shows the hobby in bold?**",
  "III",
  [("I", "Bahçe işini seçme."), ("II", "Yüzmeyi seçme."), ("IV", "Resim yapmayı seçme.")],
  "'knitting' örgü örmek demektir; atkı ipucudur.", "I sulama kabı, II mayo, III atkı, IV boya paleti.", "Cevap III.",
  g=ikon_satiri(["sulama_kabi", "mayo", "atki", "boya_paleti"], ["I", "II", "III", "IV"]),
  cizim="Dört ikon kartı: sulama kabı, mayo, atkı, boya paleti.", uyaran="resim", beceri="hobi sözcüğünü resimle eşleme")

# 2
T("K6 Eşleştirme", "orta", "V1",
  "A family magazine shows four hobby pictures (I–IV) and four hobby words.\n1. gardening  2. knitting  3. cooking  4. cycling\n\n**Which option matches the words with the pictures correctly?**",
  "1 – III, 2 – I, 3 – IV, 4 – II",
  [("1 – I, 2 – III, 3 – IV, 4 – II", "Örgü ile bahçe işini karıştırma."),
   ("1 – III, 2 – I, 3 – II, 4 – IV", "Yemek ile bisikleti karıştırma."),
   ("1 – IV, 2 – I, 3 – III, 4 – II", "Bahçe ile yemeği karıştırma.")],
  "Her hobi sözcüğünü ilgili nesneyle eşle.", "I atkı (örgü), II bisiklet, III saksı ve sulama kabı, IV çorba.", "1–III, 2–I, 3–IV, 4–II.",
  g=panel([p_orgu(), p_bisiklet(), p_sula(), p_yemek()],
          2, 2, ["I", "II", "III", "IV"]),
  cizim="4 panel: elinde şişlerle atkı ören büyükanne, bisiklete binen çocuk, sulama kabıyla çiçek sulayan büyükbaba, kepçeyle çorba pişiren anne.", uyaran="resim", beceri="hobi sözcükleri")

# 3
T("K8 Boşluk doldurma", "kolay", "V1",
  "Ali is making a family album. He writes a short text under the cards.\nMy mother's brother is my ______. His name is Murat. He has two children. They are my cousins.\n\n**According to the album cards, which word completes Ali's text?**",
  "uncle",
  [("aunt", "Kadın akraba; 'brother' ve 'His' ile çelişir."), ("grandfather", "Annenin babası; kardeşi değil."), ("cousin", "Kuzen, dayının çocuğudur.")],
  "Annenin erkek kardeşi 'uncle'dır.", "mother's brother, His name.", "uncle.",
  g=V.kartlar([dict(baslik="Leyla", avatar="anne", satirlar=["**Ali's mother**"], renk=V.PEMBE), dict(baslik="Murat", avatar="baba", satirlar=["**Leyla's brother**", "2 children"], renk=V.MAVI),
               dict(baslik="Ali", avatar="ali", satirlar=["**Murat is my …?**"], renk=V.YESIL)], sutun=3, punto=38),
  cizim="Albüm kartları: Leyla (Ali'nin annesi), Murat (Leyla'nın erkek kardeşi, 2 çocuk), Ali (Murat is my …?).", uyaran="kart", beceri="akrabalık sözcükleri")

# 4
T("K3 Olumsuz kök", "orta", "V1", kt="olumsuz",
  kok="Every school day, Elif follows the same morning routine. Her mum puts it on a chart with times.\n\n**Which phrase does <u>NOT</u> describe a picture on the chart?**",
  dogru="go to bed",
  celd=[("brush my teeth", "I. resimde diş fırçası var."), ("go to school by bus", "II. resimde okul servisi/otobüs var."),
        ("have breakfast", "III. resimde kahvaltı sofrası var.")],
  ilke="Her ifadeyi resimlerle karşılaştır.", veri="Şerit: 07.00 diş fırçası, 07.15 kahvaltı sofrası, 07.45 okul servisi.",
  sonuc="Yatmak sabah rutininde yok.",
  g=rutin([(7, 0), (7, 15), (7, 45)], ["dis_fircasi", "yemek_sofrasi", "okul_servisi"], ["I", "II", "III"]),
  cizim="Sabah rutini şeridi: 07.00 diş fırçası, 07.15 kahvaltı sofrası, 07.45 okul servisi.", uyaran="resim", beceri="rutin ifadeleri")

# 5
T("K2 En uygun", "kolay", "V1",
  "Kerem is talking about his little sister.\n<i>Kerem:</i> My sister is only two. She sleeps in a small ______ in my parents' room.\n\n**Which word completes Kerem's sentence?**",
  "bed",
  [("bike", "Uyumakla ilgisiz."), ("kitchen", "Uyunacak eşya değil, oda."), ("garden", "Yer; uyuma eşyası değil.")],
  "Uyunan eşya: bed (yatak/beşik).", "sleeps in a small ___ in my parents' room.", "bed.",
  g=sahne(dict(bg="ap_salon", nesneler=[("besik", 0.6, 0.95, 0.35)], kisiler=[("kerem", "on_gosteren", 0.25, 0.55)])),
  cizim="Salonda beşik ve gösteren Kerem.", uyaran="resim", beceri="ev ve aile sözcükleri")

# 6
T("Tip3k Karar", "orta", "V1",
  "Ece's family shares the housework at home. Ece makes a table about it (✓ = every day) and says: \"My ______ <b>always</b> washes the dishes, but he <b>never</b> cleans the floor.\"\n\n**According to the table, who is Ece talking about?**",
  "grandfather",
  [("father", "Baba yer de temizliyor; 'never' ile çelişir."), ("mother", "'he' zamiriyle çelişir."), ("grandmother", "'he' zamiriyle çelişir.")],
  "Zamir (he) ve iki sıklık bilgisini birlikte kullan.", "Satırlar: Mum, Dad, Grandma, Grandpa; Dad bulaşık ✓, yer ✓; Grandpa bulaşık ✓, yer ✗.", "Grandpa.",
  g=tablo_resim(["anne", "baba", "nine", "dede"], ["lavabo_cocuk", "supurge"], [["tik", "tik"], ["tik", "tik"], ["carpi", "tik"], ["tik", "carpi"]]),
  cizim="Ev işi tablosu: satırlar anne, baba, büyükanne, büyükbaba; sütunlar bulaşık (lavabo), süpürge.", uyaran="tablo", beceri="sıklık zarfları")

# 7
T("K5 Çok sütunlu", "zor", "V1",
  "Yusuf writes about his and his sister's habits. He also makes a table for one week.\nYusuf <b>never</b> drinks coffee. He drinks tea <b>every morning</b>.\nHis sister <b>sometimes</b> plays the piano, but she <b>always</b> plays the guitar after dinner.\n\n**Which option is correct according to Yusuf's text and table?**",
  ["tea", "the guitar"],
  [(["coffee", "the guitar"], "'never' anlamını ters alma."), (["tea", "the piano"], "'sometimes' ile 'always'ı karıştırma."), (["coffee", "the piano"], "İki sıklık zarfını da ters okuma.")],
  "Her gün/her zaman yapılanı bul.", "Yusuf her sabah çay; kardeşi her akşam gitar.", "tea – the guitar.",
  sutun=["Yusuf drinks … every day.", "His sister always plays …"],
  g=V.tablo(["", "Mon", "Tue", "Wed", "Thu", "Fri"], [["Yusuf · tea", "✓", "✓", "✓", "✓", "✓"], ["Yusuf · coffee", "✗", "✗", "✗", "✗", "✗"], ["Sister · piano", "✗", "✓", "✗", "✗", "✓"], ["Sister · guitar", "✓", "✓", "✓", "✓", "✓"]],
             baslik="Yusuf's Week", renk=V.MOR, punto=34, sol_gen=420),
  cizim="Haftalık tablo: Yusuf çay her gün, kahve hiç; kız kardeş piyano bazen, gitar her gün.", uyaran="tablo", beceri="sıklık zarfları")

# 8
T("K7 Sıralama", "kolay", "V1",
  "Put Dad's evening routine in order.\nI. have dinner\nII. come home from work\nIII. go to bed\nIV. watch the news\n\n**Which is the most logical order?**",
  "II – I – IV – III",
  [("I – II – IV – III", "Eve gelmeden yemek yeme."), ("II – IV – III – I", "Yattıktan sonra yemek yeme."), ("III – II – I – IV", "Yatmayı başa koyma.")],
  "Akşam rutini: eve gelme → yemek → haberler → yatma.", "come home, have dinner, watch the news, go to bed.", "II – I – IV – III.",
  g=ikon_satiri(["yemek_sofrasi", "kapi_on", "yatak_yan", "televizyon"], ["I", "II", "III", "IV"]),
  cizim="Kökteki sırayla (I–IV) dört eylem kartı: sofra, kapı, yatak, televizyon; saat ve ok yok (sırayı vermez).", uyaran="resim", beceri="rutin sözcükleri")

# 9
T("K2 En uygun (grafik)", "orta", "V1", grafik=True,
  kok="The chart shows the favourite hobbies of the grandparents of the students in 5/A.\n\n**Which hobby is the most popular?**",
  dogru="gardening",
  celd=[("knitting", "İkinci en yüksek sütunu seçme."), ("cycling", "Sütun sırasına bakma."), ("playing chess", "En kısa sütunu seçme.")],
  ilke="En yüksek sütunu ikonla eşle.", veri="bahçe 9, örgü 7, bisiklet 5, satranç 3.", sonuc="gardening.",
  g=cubuk([9, 7, 5, 3], ["sulama_kabi", "atki", "bisiklet", "satranc"], ["9", "7", "5", "3"], 10, 5),
  cizim="Sütun grafiği: sulama kabı 9, atkı 7, bisiklet 5, satranç 3.", uyaran="grafik", beceri="hobi sözcükleri ve grafik")

# 10
T("K13 Görüş değerlendirme", "zor", "V1", kt="görüş", grafik=True,
  kok="Ms Demir shows the same survey results on a new chart, and four students comment on it.\n<i>Ali:</i> Knitting is more popular than cycling.\n<i>Elif:</i> Playing chess is the least popular hobby.\n<i>Can:</i> Nine grandparents like cycling.\n<i>Zeynep:</i> Gardening and chess together are as popular as knitting and cycling together.\n\n**According to the new chart, whose comments are correct?**",
  dogru="Ali, Elif and Zeynep",
  celd=[("Ali and Can", "Bahçe sütununu balık sanma."), ("Elif and Can", "Can'ın yorumunu sınamama."), ("Ali and Elif", "9+3=12, 7+5=12 toplamasını yapmama.")],
  ilke="Her yorumu grafikle sına.", veri="bahçe 9, örgü 7, bisiklet 5, satranç 3.", sonuc="Ali, Elif, Zeynep doğru; Can yanlış.",
  g=V.grafik(["gardening", "knitting", "cycling", "playing chess"], [9, 7, 5, 3], 10, 1, baslik="5/A · Grandparents' Favourite Hobbies", ikonlar=["sulama_kabi", "atki", "bisiklet", "satranc"], eksen="grandparents"),
  cizim="Etiketli sütun grafiği: gardening 9, knitting 7, cycling 5, playing chess 3.", uyaran="grafik", beceri="grafik yorumu")

# 11
T("K1 Öncüllü", "orta", "V1",
  "Can draws his family tree for a school project. Can is the boy at the bottom left.\n\nI. Ayşe is Can's aunt.\nII. Hasan is Can's grandfather.\nIII. Mert is Can's cousin.\n\n**According to the family tree, which statements are correct?**",
  "II and III",
  [("I only", "Annesini teyze sanma."), ("I and II", "Ayşe'nin Can'ın annesi olduğunu kaçırma."), ("I, II and III", "I'i sınamama.")],
  "Aile ağacındaki ilişkileri adım adım çöz.", "Hasan–Nur büyükanne-büyükbaba; çocukları Ayşe (Can'ın annesi) ve Ömer (dayı); Mert Ömer'in oğlu.",
  "II ve III doğru.",
  g=sahne(dict(ham=[lambda W, H: K.ikon("dede_on_duz")(0.38 * W, 0.15 * H, 0.18 * H) + K.ikon("nine_on_duz")(0.62 * W, 0.15 * H, 0.18 * H)
                    + K.line(0.5 * W, 0.2 * H, 0.5 * W, 0.33 * H, sw=4) + K.line(0.28 * W, 0.33 * H, 0.72 * W, 0.33 * H, sw=4)
                    + K.line(0.28 * W, 0.33 * H, 0.28 * W, 0.42 * H, sw=4) + K.line(0.72 * W, 0.33 * H, 0.72 * W, 0.42 * H, sw=4)
                    + K.ikon("anne_on_duz")(0.28 * W, 0.5 * H, 0.18 * H) + K.ikon("baba_on_duz")(0.72 * W, 0.5 * H, 0.18 * H)
                    + K.line(0.28 * W, 0.6 * H, 0.28 * W, 0.7 * H, sw=4) + K.line(0.72 * W, 0.6 * H, 0.72 * W, 0.7 * H, sw=4)
                    + K.ikon("can_on_duz")(0.28 * W, 0.79 * H, 0.18 * H) + K.ikon("emre_on_duz")(0.72 * W, 0.79 * H, 0.18 * H)]),
        [kutu(0.18, 0.12, 0.12, 0.06, "Hasan", kalin=True, maks=34), kutu(0.7, 0.12, 0.12, 0.06, "Nur", kalin=True, maks=34),
         kutu(0.1, 0.45, 0.12, 0.06, "Ayşe", kalin=True, maks=34), kutu(0.78, 0.45, 0.12, 0.06, "Ömer", kalin=True, maks=34),
         kutu(0.1, 0.74, 0.12, 0.06, "Can", kalin=True, maks=34), kutu(0.78, 0.74, 0.12, 0.06, "Mert", kalin=True, maks=34)]),
  cizim="Aile ağacı: Hasan–Nur; çocukları Ayşe ve Ömer; Ayşe'nin oğlu Can, Ömer'in oğlu Mert.", uyaran="şema", beceri="akrabalık sözcükleri")

# 12
T("K9 D/Y dizisi", "orta", "V1",
  "Can's teacher checks his family tree in question 11 and writes four sentences.\n1. Nur is Mert's grandmother.\n2. Ömer is Can's uncle.\n3. Can and Mert are brothers.\n4. Ayşe is Hasan's daughter.\n\n**Which shows True (T) and False (F) for the teacher's sentences in order?**",
  "T – T – F – T",
  [("T – T – T – T", "Kuzeni kardeş sanma."), ("F – T – F – T", "Nur'u Mert'in büyükannesi saymama."), ("T – F – F – T", "Ömer'i dayı saymama.")],
  "Her cümleyi aile ağacıyla karşılaştır.", "Nur iki çocuğun büyükannesi; Ömer Can'ın dayısı; Can-Mert kuzen; Ayşe Hasan'ın kızı.", "T – T – F – T.",
  uyaran="şema", beceri="akrabalık sözcükleri")

# 13
T("K10 Hata bulma", "orta", "V1", kt="olumsuz",
  kok="Elif wrote sentences about her family's hobbies. One sentence has a wrong word.\n(I) My father plays tennis at the weekend.\n(II) My mother reads novels in the evening.\n(III) My grandmother plays a cake every Sunday.\n(IV) My brother goes swimming on Fridays.\n\n**Which sentence has a <u>wrong</u> word?**",
  dogru="III",
  celd=[("I", "'play tennis' doğru eşdizim."), ("II", "'read novels' doğru."), ("IV", "'go swimming' doğru.")],
  ilke="Fiil-isim eşdizimini kontrol et.", veri="'plays a cake' yanlış; 'makes/bakes a cake' olmalı.", sonuc="III hatalı.",
  g=ikon_satiri(["masa_tenisi_raket", "kitap_acik", "kek", "mayo"], ["I", "II", "III", "IV"]),
  cizim="Dört ikon kartı: raket, kitap, pasta, mayo.", uyaran="resim", beceri="fiil-isim eşdizimi")

# 14
T("K2 En uygun", "zor", "V1", uzun=True,
  kok="Your friend from England asks you: \"What does your family usually do on Friday evenings?\"\n\n**Which answer uses the target words correctly and answers the question?**",
  dogru="We usually have dinner together, and then my father and I play chess in the living room.",
  celd=[("My father is a doctor, and my mother is a teacher at a primary school in our town.", "Meslek bildirir; etkinlik sorusuna cevap değil."),
        ("We never have dinner together, and we always have dinner together on Friday evenings.", "'never' ve 'always' çelişkili."),
        ("I usually goes to bed early and my sister always play the piano in her bedroom.", "Özne-fiil uyumu hatalı ('I goes', 'sister play').")],
  ilke="Soruya uygun, sıklık zarfını ve etkinlik sözcüklerini doğru kullanan cümleyi seç.", veri="Soru: Cuma akşamları aile ne yapar?", sonuc="İlk seçenek tutarlı ve doğrudur.",
  uyaran="durum", beceri="sözcükleri bağlamda kullanma")

# 15
T("K8 Boşluk doldurma", "kolay", "V1",
  "Can and his cousin are texting.\n\n**Which word completes Can's message?**",
  "twins",
  [("parents", "Anne-baba; yaşları aynı iki kardeşi anlatmaz."), ("cousins", "Kardeş değil, amca/dayı çocukları."), ("grandparents", "Büyükanne-büyükbaba; 'ten years old' ile çelişir.")],
  "Aynı gün doğan iki kardeşe 'twins' denir.", "Can: 'My sisters are ______. They are both ten and their birthday is on the same day!'", "twins.",
  g=sohbet("emre", "can", [("sol", "How old are your sisters?"), ("sag", "My sisters are ______. They are both ten and their birthday is on the same day!"), ("sol", "Wow! That's cool!")]),
  cizim="Can ile kuzeninin mesajlaşma ekranı.", uyaran="sohbet ekranı", beceri="aile sözcükleri")

# 16
T("K3 Olumsuz kök", "kolay", "V1", kt="olumsuz",
  kok="Grandma has three favourite hobbies, and Ali draws them for his class poster.\n\n**Which hobby is <u>NOT</u> on Ali's poster?**",
  dogru="playing the piano",
  celd=[("knitting", "Atkı resmi var."), ("gardening", "Saksı resmi var."), ("reading", "Kitap resmi var.")],
  ilke="Her sözcüğü resimlerle karşılaştır.", veri="Resimler: atkı, saksı, kitap.", sonuc="Piyano yok.",
  g=ikon_satiri(["atki", "saksi_bitki", "kitap_acik"], ["", "", ""], H=480),
  cizim="Üç ikon kartı: atkı, saksı, kitap.", uyaran="resim", beceri="hobi sözcükleri")

# 17
T("K1 Öncüllü", "zor", "V1",
  "Deniz writes about her parents' jobs for a class project. She adds a table for one week.\nMy mother is a nurse. She works at night, so she <b>sometimes</b> sleeps in the afternoon. My father is a chef. He <b>usually</b> cooks at the restaurant, but he <b>never</b> cooks at home!\n\n"
  "I. The mother works at a hospital.\nII. The father often cooks dinner at home.\nIII. The mother does not sleep every afternoon.\n\n**According to Deniz's text and table, which statements are correct?**",
  "I and III",
  [("I only", "'sometimes' anlamından III'ü çıkaramama."), ("II and III", "'never' anlamını ters alma."), ("I, II and III", "II'yi sınamama.")],
  "Meslek sözcüğünden iş yerini, sıklık zarflarından sıklığı çıkar.", "nurse→hospital; never cooks at home; sometimes sleeps.", "I ve III doğru.",
  g=V.tablo(["", "Mon", "Tue", "Wed", "Thu", "Fri"], [["Mum · sleeps in the afternoon", "✓", "✗", "✗", "✓", "✗"], ["Dad · cooks at the restaurant", "✓", "✓", "✓", "✗", "✓"], ["Dad · cooks at home", "✗", "✗", "✗", "✗", "✗"]],
             baslik="Deniz's Parents · One Week", renk=V.YESIL, punto=32, sol_gen=520, satir_ikon=["ikon:anne_on_duz", "ikon:baba_on_duz", "ikon:baba_on_duz"]),
  cizim="Haftalık tablo: anne öğleden sonra uyur (Pzt, Per); baba restoranda çoğu gün, evde hiç.", uyaran="tablo", beceri="meslek ve sıklık sözcükleri")

# 18
T("K7 Sıralama", "orta", "V1",
  "Order the frequency words from the most often to the least often.\nI. sometimes  II. always  III. never  IV. usually\n\n**Which is the correct order?**",
  "II – IV – I – III",
  [("IV – II – I – III", "'usually'yi 'always'tan sık sanma."), ("II – I – IV – III", "'sometimes'ı 'usually'den sık sanma."), ("III – I – IV – II", "Sırayı tersten kurma.")],
  "Sıklık: always (100%) > usually > sometimes > never (0%).", "always, usually, sometimes, never.", "II – IV – I – III.",
  uyaran="metin", beceri="sıklık zarfları")

# 19
T("K13 Görüş değerlendirme", "zor", "V1", kt="görüş",
  kok="On Sunday evening, the whole family is in the living room. Four students describe the scene.\n<i>Ali:</i> The grandmother is knitting.\n<i>Can:</i> The grandfather is reading a newspaper.\n<i>Ece:</i> The children are playing chess.\n<i>Emre:</i> The cat is sleeping on the sofa.\n\n**According to the picture, whose descriptions are correct?**",
  dogru="Ali, Can and Ece",
  celd=[("Ali and Can", "Çocukların etkinliğini kontrol etmeme."), ("Can, Ece and Emre", "Kedinin yerini sınamama."), ("Ali and Emre", "Kedinin yerini yanlış okuma.")],
  ilke="Her betimlemeyi resimle tek tek karşılaştır.", veri="Büyükanne örüyor, büyükbaba gazete okuyor, çocuklar satranç oynuyor, kedi yerde.",
  sonuc="Ali, Can, Ece doğru; Emre yanlış.",
  g=sahne(dict(bg="ap_salon", kisiler=[("nine", "yan_oturan", 0.12, 0.55), ("dede", "yan_oturan", 0.32, 0.55), ("ali", "yan_oturan", 0.6, 0.45), ("elif", "yan_oturan", 0.88, 0.45, True)],
               masa=[(0.66, 0.66, 0.16)], nesneler=[("atki", 0.19, 0.715, 0.12, "merkez"), ("gazete", 0.39, 0.6, 0.11, "merkez", -12), ("satranc", 0.74, 0.665, 0.1), ("kedi", 0.5, 0.97, 0.12)],
               ham=[orgu_sisi(0.185, 0.665, 0.05)])),
  cizim="Salonda örgü ören büyükanne, gazete okuyan büyükbaba, satranç oynayan iki çocuk, yerde kedi.", uyaran="resim", beceri="betimleme sözcükleri")

# 20
T("K6 Eşleştirme", "orta", "V1",
  "Ece is making a word list for her family project. She matches each word with its meaning.\n1. aunt  2. cousin  3. grandparents  4. parents\n"
  "a) your mother and father  b) your mother's or father's sister  c) your aunt's or uncle's child  d) your parents' mother and father\n\n**Which option shows Ece's correct matches?**",
  "1 – b, 2 – c, 3 – d, 4 – a",
  [("1 – c, 2 – b, 3 – d, 4 – a", "Teyze/hala ile kuzeni karıştırma."), ("1 – b, 2 – c, 3 – a, 4 – d", "Büyükanne-büyükbaba ile anne-babayı karıştırma."),
   ("1 – b, 2 – d, 3 – c, 4 – a", "Kuzeni büyük ebeveyn sanma.")],
  "Her akrabalık sözcüğünü tanımıyla eşle.", "aunt=b, cousin=c, grandparents=d, parents=a.", "1–b, 2–c, 3–d, 4–a.",
  uyaran="metin", beceri="akrabalık sözcükleri")

# ---------------- OYSS
O("kolay", "V1", "Can makes 'Who's who' cards for his family album. Each card shows how a person is related to the others.",
  [("Write who Hasan is to Can.", "He is Can's grandfather.", 2, None),
   ("Write who Ömer is to Can.", "He is Can's uncle.", 2, None),
   ("Write who Mert is to Can.", "He is Can's cousin.", 2, None)],
  "Aile ağacından akrabalık sözcükleri.",
  g=V.kartlar([dict(baslik="Hasan", avatar="dede", satirlar=["Nur's husband"], renk=V.MAVI), dict(baslik="Nur", avatar="nine", satirlar=["Hasan's wife"], renk=V.PEMBE),
               dict(baslik="Ayşe", avatar="anne", satirlar=["Hasan and Nur's", "daughter"], renk=V.PEMBE), dict(baslik="Ömer", avatar="baba", satirlar=["Hasan and Nur's", "son"], renk=V.MAVI),
               dict(baslik="Can", avatar="can", satirlar=["Ayşe's son"], renk=V.YESIL), dict(baslik="Mert", avatar="emre", satirlar=["Ömer's son"], renk=V.YESIL)], sutun=3, punto=32),
  cizim="'Who's who' kartları: Hasan, Nur, Ayşe (kızları), Ömer (oğulları), Can (Ayşe'nin oğlu), Mert (Ömer'in oğlu).", uyaran="kart", beceri="akrabalık sözcükleri")
O("orta", "V1", "Four family members have different hobbies. Their photos are in the family album (I–IV).",
  [("Write the hobby in picture I.", "knitting", 2, None),
   ("Write the hobby in picture III.", "gardening", 2, None),
   ("Write a sentence about picture IV. Use a frequency word (always, usually, sometimes, never).", "Mum usually cooks soup for dinner. (Hobi 2 + sıklık zarfı 2.)", 4, "Annenin yemek pişirdiği doğru yazılmış ama always/usually/sometimes/never yoksa 2 puan.")],
  "Resimden hobi sözcüğü ve sıklık zarfıyla cümle.",
  g=panel([p_orgu(kx=0.45, kisi="nine"), p_bisiklet(kx=0.45, kisi="yusuf"), p_sula(kx=0.22, kisi="baba"), p_yemek(kx=0.22, tabak=("corba_kase", "makarna_kase"))],
          2, 2, ["I", "II", "III", "IV"]),
  cizim="4 panel aile hobisi.", uyaran="resim", beceri="hobi sözcükleri")
O("orta", "V1", "Elif's evening routine is the same every school day. Her mum makes a chart for her.",
  [("Write what Elif does at 7 p.m.", "She has dinner.", 2, None),
   ("Write what Elif does at 10 p.m.", "She goes to bed.", 2, None),
   ("Write two sentences about your evening routine. Use a time in each sentence.", "I have dinner at seven o'clock. I go to bed at ten o'clock. (Her cümle 2 puan.)", 4, "Saat içeren yalnız bir akşam rutini cümlesi doğruysa 2 puan.")],
  "Rutin şeridinden ifade ve kişisel rutin.",
  g=rutin([(18, 0), (19, 0), (20, 0), (22, 0)], ["kapi_on", "yemek_sofrasi", "televizyon", "yatak_yan"]),
  cizim="Akşam rutini şeridi.", uyaran="resim", beceri="rutin ifadeleri")
O("zor", "V1", "Your teacher writes four frequency words on the board. Use them to write about yourself and your family.\n<b>always – usually – sometimes – never</b>",
  [("Write a sentence about something you always do.", "I always brush my teeth before bed.", 2, None),
   ("Write a sentence about something you never do.", "I never drink coffee.", 2, None),
   ("Write two sentences about a family member's hobby. Use 'usually' or 'sometimes'.", "My grandfather usually goes fishing on Saturdays. He sometimes takes me with him. (Her cümle 2 puan.)", 4, "usually/sometimes içeren yalnız bir hobi cümlesi doğruysa 2 puan.")],
  "Sıklık zarflarını kişisel cümlelerde kullanma.", uyaran="sözcük kutusu", beceri="sıklık zarfları")
O("zor", "V1", "Your English teacher gives you some definitions of family words.",
  [("Write the word: your mother's or father's brother.", "uncle", 2, None),
   ("Write the word: your aunt's or uncle's child.", "cousin", 2, None),
   ("Write a short paragraph (2–3 sentences) about one of your relatives. Use at least two family words.",
    "My aunt is a teacher. She has two children. My cousins and I play football at the weekend. (Akrabalık sözcükleri 2 + içerik 2 + dil 2.)", 6, "Yalnız bir akrabalık sözcüğü (aunt, cousin vb.) kullanılmışsa 4; sözcükler doğru ama cümleler hatalıysa 3 puan.")],
  "Tanımdan sözcük ve akraba anlatımı.", uyaran="tanım", beceri="akrabalık sözcükleri")
