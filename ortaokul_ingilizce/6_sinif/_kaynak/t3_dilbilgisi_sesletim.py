from kit6 import *

# 1
Q("G1", "K8 have/has got", "kolay",
  "\"My sister ______ got long hair and blue eyes.\"\n\n**Which word completes it?**",
  "has",
  [("have", "3. tekil."),
   ("is", "got ile has."),
   ("does", "Yapı yanlış.")],
  "he/she/it → has got.", "My sister.", "has.",
  g=SC(dict(bg="ap_salon", kisiler=[("elif", "on_duz", 0.5, 0.6)])), tarif="Kız kardeş portresi.", beceri="have/has got")
# 2
Q("G1", "K2 Soru farkı", "orta",
  "Kerem: \"What is your brother like?\"\n\n**Which answer is correct?**",
  "He's friendly and funny.",
  [("He's tall and slim.", "Görünüş: What does he look like?"),
   ("He likes pizza.", "Sevdiği şey."),
   ("He's wearing a cap.", "Kıyafet.")],
  "What is he like? = kişilik.", "like (karakter).", "friendly and funny.",
  g=SOHBET("kerem", "yusuf", [("sol", "What is your brother like?"), ("sag", "______")]), tarif="Kerem-Yusuf mesajı.", beceri="What is…like?")
# 3
Q("G1", "K8 Şimdiki zaman", "kolay",
  "Look at the picture.\n\n**Which sentence is correct?**",
  "Kerem is wearing a coat and a hat.",
  [("Kerem wears shorts now.", "Şimdiki eylem + kıyafet yanlış."),
   ("Kerem are wearing a coat.", "is."),
   ("Kerem is wear a coat.", "wearing.")],
  "Şu an giyilen: is wearing.", "Montlu bereli Kerem.", "is wearing.",
  g=SC(dict(bg="ap_park", kisiler=[("kerem", "on_montlu_bereli", 0.5, 0.62)])), tarif="Kerem montlu bereli parkta.", beceri="present continuous")
# 4
Q("G1", "K2 should", "orta",
  "Ayşe: \"I've got a cold.\"\n\n**Which advice is correct?**",
  "You should drink warm tea and rest.",
  [("You should go swimming.", "Uygunsuz."),
   ("You shouldn't stay in bed.", "Ters."),
   ("You should to drink tea.", "should + yalın.")],
  "should + yalın fiil.", "cold.", "Doğru tavsiye.",
  g=SC(dict(bg="ap_salon", kisiler=[("ayse", "on_uzgun", 0.4, 0.6)], nesneler=[("cay_takimi", 0.75, 0.8, 0.15)])), tarif="Ayşe hasta, çay.", beceri="should")
# 5
Q("G1", "K8 Olumsuz", "orta",
  "**Which sentence is correct?**",
  "Yusuf hasn't got curly hair.",
  [("Yusuf haven't got curly hair.", "3. tekil hasn't."),
   ("Yusuf hasn't curly hair got.", "Dizim."),
   ("Yusuf doesn't got curly hair.", "Yapı.")],
  "Olumsuz: hasn't got.", "he.", "hasn't got.",
  uyaran="metin", beceri="have got olumsuz")
# 6
Q("G1", "K1 Öncüllü", "zor",
  "Look at the picture.\n\n**I.** The girl is wearing a skirt.\n**II.** The boy is holding an umbrella.\n**III.** They are wearing raincoats.\n\n**Which are correct?**",
  "Only II",
  [("Only I", "Kızın eteği yok (pantolon)."),
   ("II and III", "Yağmurluk yok."),
   ("I, II and III", "I ve III yanlış.")],
  "Resim dikkatle incelenir.", "Kerem şemsiyeli; Ece şemsiyeli değil.", "Yalnız II.",
  g=SC(dict(bg="ap_sokak", kisiler=[("kerem", "yan_semsiyeli", 0.35, 0.6), ("ece", "yan_yuruyen", 0.65, 0.55, True)])), tarif="Şemsiyeli Kerem ve Ece.", beceri="present continuous")
# 7
Q("P1", "K5 Sessiz harf", "zor",
  "**In which word is the letter \"k\" silent?**",
  "knee",
  [("kind", "k okunur."),
   ("kite", "k okunur."),
   ("skirt", "k okunur.")],
  "kn- başında k okunmaz.", "knee /niː/.", "knee.",
  g=SC(dict(_boyut=(1600, 700), ham=[lambda W, H: "".join(K.rect((0.03 + i * 0.245) * W, 0.05 * H, 0.2 * W, 0.9 * H, "#FFFFFF", rx=18, sw=3) for i in range(4)),
                                      lambda W, H: K.ikon("hediye_kutusu")(0.13 * W, 0.42 * H, 0.42 * H) + K.ikon("ucurtma")(0.375 * W, 0.42 * H, 0.46 * H) + K.ikon("etek")(0.62 * W, 0.42 * H, 0.42 * H),
                                      lambda W, H: K.kisi("can", "yan_duz", 0.865 * W, 0.76 * H, 0.66 * H) + K.circle(0.868 * W, 0.6 * H, 0.05 * H, "none", sw=5).replace('stroke="#3A3A3A"', 'stroke="#E8453C"')]),
       [kutu(0.03 + i * 0.245, 0.79, 0.2, 0.12, t, kalin=True, maks=44) for i, t in enumerate(["kind", "kite", "skirt", "knee"])]), tarif="Dört resimli sözcük kartı: kind, kite, skirt, knee (diz işaretli).", beceri="sessiz harf")
# 8
Q("G1", "K8 Soru", "orta",
  "\"______ your mother got brown eyes?\" – \"Yes, she has.\"\n\n**Which word completes the question?**",
  "Has",
  [("Have", "3. tekil."),
   ("Does", "Cevap has."),
   ("Is", "got ile has.")],
  "Soru: Has + özne + got.", "Yes, she has.", "Has.",
  uyaran="metin", beceri="have got soru")
# 9
Q("G1", "Grafikli", "zor",
  "The graph shows how many students in 6C are wearing each colour today.\n\n**Which sentence is correct?**",
  "More students are wearing blue than red.",
  [("Most students are wearing green.", "Yeşil en az."),
   ("The same number are wearing red and black.", "7 ≠ 5."),
   ("Nobody is wearing black.", "5 kişi.")],
  "Grafik + present continuous.", "blue 11, red 7, black 5, green 3.", "Mavi > kırmızı.",
  g=CUBUK([11, 7, 5, 3], ["tisort", "mont", "pantolon", "etek"], 12, 6, adlar=["blue", "red", "black", "green"], baslik="Colours we are wearing today"), uyaran="grafik", tarif="Renk grafiği.", beceri="karşılaştırma")
# 10
Q("G1", "K7 Dizim", "orta",
  "**Put the words in order.** long / she / has / hair / got / black",
  "She has got long black hair.",
  [("She has got black long hair.", "Sıfat sırası: uzunluk önce."),
   ("She long black hair has got.", "Dizim."),
   ("Has she got hair long black.", "Dizim.")],
  "Sıfat sırası: boyut + renk + isim.", "long black hair.", "Doğru dizim.",
  uyaran="metin", beceri="sıfat sırası")
# 11
Q("G1", "K2 shouldn't", "orta",
  "Look at the sign at the dentist's.\n\n**Which sentence is correct?**",
  "You shouldn't eat a lot of sweets.",
  [("You should eat a lot of sweets.", "Yasak işareti."),
   ("You shouldn't brush your teeth.", "Ters."),
   ("You shouldn't to eat sweets.", "Yapı.")],
  "Yasak → shouldn't.", "Şeker yasak işareti.", "shouldn't eat.",
  g=SC(dict(bg="ap_hastane", kisiler=[("doktor", "yan_gosteren", 0.3, 0.72)], ham=[lambda W, H: K.yasak_isareti(0.75 * W, 0.3 * H, 0.15 * H, "cikolata_kare")])), tarif="Dişçide şeker yasak işareti.", beceri="shouldn't")
# 12
Q("P1", "K8 Vurgu", "orta",
  "**In which word is the stress on the second syllable?**",
  "polite",
  [("honest", "HON-est."),
   ("funny", "FUN-ny."),
   ("lazy", "LA-zy.")],
  "Vurgu yeri.", "po-LITE.", "polite.",
  uyaran="metin", beceri="vurgu")
# 13
Q("G1", "K4 Doğru cümle", "orta",
  "**Which sentence is <u>NOT</u> correct?**",
  "They has got blue eyes.",
  [("We have got a cat.", "Doğru."),
   ("He has got a beard.", "Doğru."),
   ("I have got two brothers.", "Doğru.")],
  "have/has uyumu.", "they → have.", "They has yanlış.",
  kt="olumsuz", uyaran="metin", beceri="have got")
# 14
Q("G1", "K8 Tablo", "orta",
  "Look at the table.\n\n**Which sentence is correct?**",
  "Ece has got glasses, but Yusuf hasn't.",
  [("Yusuf has got glasses.", "Çarpı."),
   ("Ece hasn't got a bike.", "Tik."),
   ("Yusuf has got a bike and glasses.", "İkisi de çarpı.")],
  "Tablodan has/hasn't got.", "Ece: glasses ✓ bike ✓; Yusuf: ✗ ✗.", "Doğru.",
  g=TABLO(["", "glasses", "bike"], [["Ece", "@tik", "@tik"], ["Yusuf", "@carpi", "@carpi"]], ikon_sutun=["ece_on_duz", "yusuf_on_duz"]), uyaran="tablo", uzun=True, tarif="Sahiplik tablosu.", beceri="has got / hasn't got")
# 15
Q("G1", "K8 Boşluk doldurma", "zor",
  "\"Look! Ayşe ______ (wear) her new dress today. She usually ______ (wear) jeans.\"\n\n**Which completes it?**",
  "is wearing – wears",
  [("wears – is wearing", "Ters."),
   ("is wearing – is wearing", "usually → geniş zaman."),
   ("wear – wear", "Ek eksik.")],
  "Şimdi vs genellikle.", "Look!, usually.", "is wearing – wears.",
  g=SC(dict(bg="ap_salon", kisiler=[("ece", "on_mutlu", 0.45, 0.62)], ham=AD_ETIKET([("Ayşe", 0.45, 0.28)])[0]), AD_ETIKET([("Ayşe", 0.45, 0.28)])[1]), uzun=True, tarif="Ayşe yeni elbisesiyle.", beceri="zaman karşılaştırma")
# 16
Q("P1", "K5 Ses", "orta",
  "**Which word has a different vowel sound?**",
  "head",
  [("feet", "/iː/."),
   ("knee", "/iː/."),
   ("teeth", "/iː/.")],
  "Ünlü sesleri karşılaştırılır.", "head /e/.", "head.",
  g=SC(dict(zemin_renk=K.P["acik_gri"], nesneler=[("insan_iskeleti_on", 0.5, 0.97, 0.9)])), tarif="İskelet.", beceri="ünlü sesler")
# 17
Q("G1", "K2 En uygun", "orta",
  "Ece is describing her grandfather.\n\n**Which sentence uses the correct grammar?**",
  "He's got grey hair and he's very patient.",
  [("He have got grey hair.", "has."),
   ("He is got grey hair.", "has got."),
   ("He has grey hair got.", "Dizim.")],
  "has got + kişilik.", "Dede.", "Doğru.",
  g=SC(dict(bg="ap_salon", kisiler=[("dede", "yan_oturan", 0.6, 0.62, True), ("ece", "yan_duz", 0.3, 0.55)])), tarif="Ece ve dedesi.", beceri="betimleme dili")
# 18
Q("G1", "K3 Sınıflandırma", "orta",
  "**Which question asks about appearance?**",
  "What does she look like?",
  [("What is she like?", "Kişilik."),
   ("What does she like?", "Sevdikleri."),
   ("Where is she?", "Yer.")],
  "look like = görünüş.", "appearance.", "look like.",
  uyaran="metin", beceri="soru türleri")
# 19
Q("P1", "K8 Kısaltma", "orta",
  "**Which is the correct short form of \"She has got\"?**",
  "She's got",
  [("She've got", "has → 's."),
   ("Shes got", "Kesme işareti."),
   ("She'd got", "had."),],
  "has → 's.", "She has got.", "She's got.",
  uyaran="metin", beceri="kısaltma")
# 20
Q("G1", "K9 Doğru/Yanlış", "orta",
  "Look at the picture.\n\n**Which sentence is correct?**",
  "The doctor is wearing a white coat.",
  [("The doctor is wearing a red jumper.", "Beyaz önlük."),
   ("The boy is wearing a hat.", "Şapka yok."),
   ("The doctor are wearing glasses.", "is.")],
  "Resimden doğru cümle.", "Beyaz önlüklü doktor.", "white coat.",
  g=SC(dict(bg="ap_hastane", kisiler=[("doktor", "yan_duz", 0.65, 0.72, True), ("yusuf", "yan_duz", 0.3, 0.55)])), tarif="Doktor ve Yusuf.", beceri="present continuous")

# ---------------- OYSS
OY("G1", "OYSS (görselli)", "orta",
   "Look at the people. **Write** two sentences for each with has got / is wearing.",
   [P("**Write** about person I.", "She has got long hair. She is wearing a pink dress.", 3, "Her doğru cümle 1,5 puan; biri doğruysa 1."),
    P("**Write** about person II.", "He has got white hair. He is wearing a waistcoat.", 3, "Her doğru cümle 1,5 puan; biri doğruysa 1.")],
   "has got / is wearing.", g=SC(dict(tur="panel", sutun=2, satir=1, paneller=[dict(zemin_renk=K.P["acik_sari"], kisiler=[("ece", "on_duz", 0.5, 0.78)]), dict(zemin_renk=K.P["acik_sari"], kisiler=[("dede", "on_duz", 0.5, 0.8)])]),
                                    [bant(2, 1, 0.12, ["I", "II"])], boyut=(1600, 800)), tarif="Ece ve dede.", beceri="betimleme")

OY("G1", "OYSS (bağlam)", "orta",
   "**Write** advice with should / shouldn't.",
   [P("\"I've got a headache.\"", "You should rest. You shouldn't watch TV.", 2), P("\"I've got a toothache.\"", "You should go to the dentist.", 2), P("\"I'm tired.\"", "You should go to bed early.", 2)],
   "should/shouldn't.", uyaran="metin", beceri="tavsiye")

OY("G1", "OYSS (bağlam)", "zor",
   "Correct the mistakes.\n\"My brother have got short hair. He are very funny. Today he wear a green T-shirt.\"",
   [P("**Rewrite** correctly.", "My brother has got short hair. He is very funny. Today he is wearing a green T-shirt.", 6, "Her düzeltme 2 puan.")],
   "Dil bilgisi düzeltme.", uyaran="metin", beceri="düzeltme")

OY("P1", "OYSS (bağlam)", "kolay",
   "Read the words: **knee – know – kind – kite – knife – keep**",
   [P("**Write** the words with a silent k.", "knee, know, knife", 3, "Her doğru 1 puan.")],
   "Sessiz harf.", uyaran="metin", beceri="sesletim")

OY("G1", "OYSS (görselli)", "orta",
   "Look at the table. **Write** sentences with has got / hasn't got.",
   [P("**Write** three sentences.", "Kerem has got a dog. Ayşe hasn't got a dog. Ayşe has got a cat.", 6, "Her doğru 2 puan.")],
   "has/hasn't got.", g=TABLO(["", "dog", "cat"], [["Kerem", "@tik", "@carpi"], ["Ayşe", "@carpi", "@tik"]], ikon_sutun=["kerem_on_duz", "ayse_on_duz"], renk="#D9F0D3"), uyaran="tablo", tarif="Evcil hayvan tablosu.", beceri="has got")
