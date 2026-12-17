from kit6 import *
# Tema 3 Personal Life: vücut bölümleri, dış görünüş, kıyafetler, kişilik

def kisiler4(adlar, poz="on_duz"):
    return dict(zemin_renk=K.P["acik_gri"], kisiler=[(a, poz, 0.14 + i * 0.24, 0.8) for i, a in enumerate(adlar)])

# 1
Q("L1", "K2 Tahmin", "kolay",
  "Look at the picture before you listen.\n\n**What will the speakers probably talk about?**",
  "What the children are wearing",
  [("What they eat for breakfast", "Yiyecek yok."),
   ("Their favourite sports", "Spor yok."),
   ("Their homework", "Ödev yok.")],
  "Resim dinleme konusunu tahmin ettirir.", "Farklı kıyafetli dört çocuk.", "Kıyafetler.",
  g=SC(kisiler4(["ayse", "kerem", "ece", "yusuf"], "on_montlu_bereli")), tarif="Montlu bereli dört çocuk.", beceri="dinlemeye hazırlık")
# 2
Q("L2", "K6 Kişi seçme", "orta",
  "Listen to Kerem describing his friend.\n\nKerem: \"My best friend has got long red hair. She is wearing a red jacket and blue jeans.\"\n\n**Who is Kerem's best friend?**",
  "the fourth girl",
  [("the first girl", "Pembe elbise."),
   ("the second girl", "Sarı kazak."),
   ("the third girl", "Açık mavi kazak.")],
  "Saç + kıyafet ayrıntısı birlikte kullanılır.", "kırmızı ceket, kot, uzun kızıl saç.", "Dördüncü kız.",
  g=SC(kisiler4(["ece", "elif", "zeynep", "defne"])), tarif="Dört kız yan yana.", beceri="betimleme dinleme")
# 3
Q("L3", "K1 Öncüllü", "orta",
  "Listen to Ayşe talking about her brother.\n\nAyşe: \"My brother Yusuf is tall and slim. He has got short black hair and brown eyes. He is very funny but sometimes lazy.\"\n\n**I.** Yusuf has got long hair.\n**II.** Yusuf is funny.\n**III.** Yusuf has got brown eyes.\n\n**Which are correct?**",
  "II and III",
  [("Only II", "III de doğru."),
   ("I and II", "Saç kısa."),
   ("I, II and III", "I yanlış.")],
  "Dinlenen bilgi yargılarla karşılaştırılır.", "short black hair, funny, brown eyes.", "II ve III.",
  g=SC(dict(bg="ap_salon", kisiler=[("ayse", "on_duz", 0.3, 0.55), ("yusuf", "on_duz", 0.65, 0.62)])), tarif="Ayşe ve ağabeyi.", beceri="ayrıntı dinleme")
# 4
Q("L2", "K8 Kıyafet", "kolay",
  "Listen to Ece's mum.\n\n\"It's very cold today, Ece. Wear your coat, your scarf and your gloves.\"\n\n**Which picture shows the things Ece must wear?**",
  "B",
  [("A", "Yaz kıyafetleri."),
   ("C", "Spor kıyafeti."),
   ("D", "Yağmurluk ve şemsiye.")],
  "Dinlenen kıyafetler resimle eşlenir.", "coat, scarf, gloves.", "B.",
  g=SC(dict(tur="panel", sutun=2, satir=2, paneller=[
      dict(zemin_renk=K.P["acik_sari"], nesneler=[("tisort", 0.3, 0.7, 0.4), ("sort", 0.6, 0.7, 0.35), ("gunes_gozlugu", 0.85, 0.5, 0.12)]),
      dict(zemin_renk=K.P["acik_mavi"], nesneler=[("mont", 0.3, 0.8, 0.5), ("atki", 0.6, 0.7, 0.3), ("eldiven_kis", 0.85, 0.7, 0.25)]),
      dict(zemin_renk=K.P["acik_gri"], nesneler=[("tisort", 0.3, 0.7, 0.4), ("spor_ayakkabi", 0.65, 0.8, 0.2)]),
      dict(zemin_renk=K.P["acik_gri"], nesneler=[("yagmurluk", 0.35, 0.85, 0.55), ("semsiye_acik", 0.7, 0.8, 0.5)])]), [bant(2, 2, 0.12, ["A", "B", "C", "D"])]),
  tarif="4 panel kıyafet setleri.", beceri="kıyafet sözcükleri dinleme")
# 5
Q("L3", "K10 Bağlam", "orta",
  "Listen to the dialogue at the doctor's.\n\nDoctor: \"What's the matter, Kerem?\"\nKerem: \"My arm hurts. I fell off my bike yesterday.\"\n\n**What is Kerem's problem?**",
  "He has a pain in his arm.",
  [("He has a headache.", "Baş değil kol."),
   ("He has a stomachache.", "Mide değil."),
   ("He has a broken bike.", "Sorun kolunda.")],
  "Vücut bölümü + ağrı ifadesi.", "My arm hurts.", "Kol ağrısı.",
  g=SC(dict(bg="ap_hastane", kisiler=[("doktor", "yan_duz", 0.7, 0.72, True), ("kerem", "yan_duz", 0.35, 0.55)])), tarif="Kerem doktorda.", beceri="vücut bölümleri")
# 6
Q("L2", "K9 Doğru/Yanlış", "orta",
  "Listen to Elif describing herself.\n\n\"I've got curly hair and green eyes. I'm wearing glasses. I'm not very tall.\"\n\n**Which of the following is <u>NOT</u> correct about Elif?**",
  "She has got straight hair.",
  [("She has got green eyes.", "Doğru."),
   ("She wears glasses.", "Doğru."),
   ("She isn't very tall.", "Doğru.")],
  "Olumsuz kökte çelişen bilgi.", "curly hair.", "Düz saç değil.",
  kt="olumsuz", uyaran="metin", beceri="betimleme dinleme")
# 7
Q("L3", "K6 Kişilik", "orta",
  "Listen to four students talking about themselves.\n\nA: \"I always help my friends.\"  B: \"I don't talk much in class.\"  C: \"I make everyone laugh.\"  D: \"I never give up.\"\n\n**Which word describes speaker B?**",
  "shy",
  [("helpful", "A."),
   ("funny", "C."),
   ("hard-working", "D.")],
  "Davranış → kişilik sıfatı.", "don't talk much.", "shy.",
  g=SC(dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_sinif", kisiler=[("ali", "on_duz", 0.5, 0.62)]), dict(bg="ap_sinif", kisiler=[("ayse", "on_uzgun", 0.5, 0.62)]),
      dict(bg="ap_sinif", kisiler=[("can", "on_sevinc_zipla", 0.5, 0.62)]), dict(bg="ap_sinif", kisiler=[("yusuf", "on_duz", 0.5, 0.62)])]), [bant(4, 1, 0.14, ["A", "B", "C", "D"])], boyut=(1800, 700)),
  tarif="4 konuşmacı paneli.", beceri="kişilik sıfatları")
# 8
Q("L2", "Grafikli", "orta",
  "Listen to the class survey results.\n\n\"Twelve students have got brown eyes. Eight students have got blue eyes. Six have got green eyes and four have got black eyes.\"\n\n**Which bar shows green eyes?**",
  "III",
  [("I", "Kahverengi 12."),
   ("II", "Mavi 8."),
   ("IV", "Siyah 4.")],
  "Sayı → çubuk.", "I 12, II 8, III 6, IV 4.", "III.",
  g=CUBUK([12, 8, 6, 4], ["kerem_on_duz", "ece_on_duz", "ayse_on_duz", "yusuf_on_duz"], 14, 7, adlar=["I", "II", "III", "IV"], baslik="Eye colours in 6C"), uyaran="grafik", tarif="Göz rengi grafiği.", beceri="sayı + grafik")
# 9
Q("L3", "K7 Sıralama", "zor",
  "Listen to Ece getting ready.\n\n\"First, I put on my T-shirt. Then I put on my jeans. After that, I put on my socks and shoes. Finally, I put on my cap.\"\n\n**What does Ece put on last?**",
  "her cap",
  [("her T-shirt", "İlk."),
   ("her jeans", "İkinci."),
   ("her shoes", "Üçüncü.")],
  "Finally = son.", "cap.", "Şapka.",
  g=SC(dict(_boyut=(1600, 600), ham=[lambda W, H: "".join(K.ikon(a)((i + 0.5) * W / 4, 0.5 * H, 0.55 * H) for i, a in enumerate(["tisort", "pantolon", "spor_ayakkabi", "sapka"]))])),
  tarif="Tişört, pantolon, ayakkabı, şapka.", beceri="sıra dinleme")
# 10
Q("L4", "K2 Görüş", "zor",
  "After listening to a story about a kind girl, Kerem says: \"I think being kind is more important than being beautiful.\"\n\n**Which statement matches Kerem's opinion?**",
  "Personality is more important than appearance.",
  [("Appearance is everything.", "Tersi."),
   ("Kind people are not beautiful.", "Söylemiyor."),
   ("Stories are boring.", "İlgisiz.")],
  "Dinleme sonrası görüş.", "kind > beautiful.", "Kişilik önemli.",
  uyaran="metin", beceri="görüş")
# 11
Q("L3", "K8 Boşluk doldurma", "orta",
  "Listen and complete.\n\nAyşe: \"Excuse me, how much is this ______?\"\nShop assistant: \"It's 250 liras.\"\n\n**Look at the picture. Which word completes it?**",
  "dress",
  [("skirt", "Resimde elbise."),
   ("hat", "Resimde yok."),
   ("T-shirt", "Resimde yok.")],
  "Resimdeki nesne boşluğa.", "Elbise.", "dress.",
  g=SC(dict(bg="ap_market", kisiler=[("ayse", "yan_duz", 0.3, 0.55), ("esnaf", "yan_duz", 0.75, 0.7, True)], nesneler=[("elbise", 0.52, 0.6, 0.3, "merkez")])), tarif="Mağazada elbise.", beceri="alışveriş diyaloğu")
# 12
Q("L2", "K6 Eşleştirme", "zor",
  "Listen to Yusuf.\n\n\"My grandfather has got white hair and a beard. My grandmother has got grey hair and she wears glasses. My father has got short black hair and a moustache.\"\n\n**Which picture shows Yusuf's grandmother?**",
  "B",
  [("A", "Dede."),
   ("C", "Baba."),
   ("D", "Anne.")],
  "Betimleme kişiye eşlenir.", "Nine: gri saç, gözlük.", "B.",
  g=SC(dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(zemin_renk=K.P["acik_gri"], kisiler=[("dede", "on_duz", 0.5, 0.75)]), dict(zemin_renk=K.P["acik_gri"], kisiler=[("nine", "on_duz", 0.5, 0.75)]),
      dict(zemin_renk=K.P["acik_gri"], kisiler=[("baba", "on_duz", 0.5, 0.8)]), dict(zemin_renk=K.P["acik_gri"], kisiler=[("anne", "on_duz", 0.5, 0.78)])]), [bant(4, 1, 0.14, ["A", "B", "C", "D"])], boyut=(1800, 700)),
  tarif="Aile bireyleri portreleri.", beceri="betimleme")
# 13
Q("L1", "K5 Farklı olan", "kolay",
  "You are going to watch a video called \"Describing People\".\n\n**Which word will you probably <u>NOT</u> hear?**",
  "kitchen",
  [("curly", "Saç."),
   ("tall", "Boy."),
   ("friendly", "Kişilik.")],
  "Başlık beklenen sözcükleri belirler.", "Describing people.", "kitchen.",
  kt="olumsuz", uyaran="metin", beceri="dinlemeye hazırlık")
# 14
Q("L3", "Görsel seçenek", "orta",
  "Listen: \"There is a sun hat and a pair of sunglasses near the boy. There is also a ball next to him.\"\n\n**Which picture is it?**",
  "Picture C",
  [("Picture A", "Şapka yok."),
   ("Picture B", "Top yok."),
   ("Pictures A and B", "Yalnız C.")],
  "Tüm ayrıntılar kontrol edilir.", "Şapka + gözlük + top.", "C.",
  g=SC(dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(bg="ap_sahil", kisiler=[("kerem", "on_duz", 0.4, 0.62)], nesneler=[("futbol_topu", 0.75, 0.97, 0.12)]),
      dict(bg="ap_sahil", kisiler=[("kerem", "on_duz", 0.4, 0.62)], nesneler=[("gunes_sapkasi", 0.4, 0.2, 0.1, "merkez"), ("gunes_gozlugu", 0.75, 0.6, 0.08, "merkez")]),
      dict(bg="ap_sahil", kisiler=[("kerem", "on_duz", 0.4, 0.62)], nesneler=[("gunes_sapkasi", 0.4, 0.2, 0.1, "merkez"), ("gunes_gozlugu", 0.75, 0.6, 0.08, "merkez"), ("futbol_topu", 0.75, 0.97, 0.12)])]), [bant(3, 1, 0.14, ["A", "B", "C"])]),
  tarif="3 panel: top / şapka-gözlük / hepsi.", beceri="ayrıntı dinleme")
# 15
Q("L4", "K10 Bağlam", "zor",
  "Listen to Ayşe's voice message.\n\n\"I can't come to the party tonight. I've got a sore throat and a high temperature. The doctor says I must stay in bed for two days.\"\n\n**Which is correct?**",
  "Ayşe is ill and she must rest at home.",
  [("Ayşe has a broken leg.", "Boğaz ağrısı ve ateş."),
   ("Ayşe will go to the party.", "Gelemiyor."),
   ("Ayşe must stay in bed for a week.", "İki gün.")],
  "Dinlenen mesaj özetlenir.", "sore throat, temperature, two days.", "Hasta, dinlenmeli.",
  g=SC(dict(bg="ap_yatak_oda", kisiler=[("ayse", "yan_uyuyan", 0.45, 0.3, False, 0.62)], nesneler=[("termometre", 0.8, 0.6, 0.12)])), uzun=True, tarif="Ayşe yatakta hasta.", beceri="mesaj dinleme")
# 16
Q("L2", "K3 Tablo", "orta",
  "Listen: \"Kerem is wearing a green T-shirt. Ece is wearing a yellow skirt. Yusuf is wearing black trousers.\"\n\n**Which row is <u>NOT</u> correct?**",
  "Ece – yellow T-shirt",
  [("Kerem – green T-shirt", "Doğru."),
   ("Yusuf – black trousers", "Doğru."),
   ("None of them", "Ece satırı yanlış.")],
  "Dinleme tabloyla karşılaştırılır.", "Ece: yellow skirt.", "Ece satırı.",
  g=TABLO(["Student", "Clothes"], [["Kerem", "green T-shirt"], ["Ece", "yellow T-shirt"], ["Yusuf", "black trousers"]], ikon_sutun=["kerem_on_duz", "ece_on_duz", "yusuf_on_duz"]), kt="olumsuz", uyaran="tablo", tarif="Kıyafet tablosu.", beceri="tabloyla karşılaştırma")
# 17
Q("L3", "K13 Çıkarım", "zor",
  "Listen.\n\nCan: \"Who is your new classmate?\"\nElif: \"She's the girl next to the window. She's got a ponytail and she's reading a book. She's quiet but very clever.\"\n\n**What can we say about the new classmate?**",
  "She is a calm and intelligent girl.",
  [("She is noisy and lazy.", "quiet, clever."),
   ("She has got short hair.", "ponytail."),
   ("She is playing football.", "Kitap okuyor.")],
  "Sıfatlar eş anlamlılarla yorumlanır.", "quiet ≈ calm, clever ≈ intelligent.", "Sakin ve zeki.",
  g=SC(dict(bg="ap_sinif", kisiler=[("zeynep", "yan_oturan", 0.75, 0.56, True), ("can", "yan_duz", 0.2, 0.55), ("elif", "yan_duz", 0.35, 0.55)], masa=[(0.55, 0.66, 0.3)], nesneler=[("kitap_acik", 0.65, 0.665, 0.08)])), uzun=True,
  tarif="Pencere yanında kitap okuyan kız.", beceri="çıkarım")
# 18
Q("L1", "K2 Tahmin", "orta",
  "Your teacher says: \"Now listen to a doctor giving advice.\"\n\n**Which sentence will you probably hear?**",
  "You should drink a lot of water and rest.",
  [("You should buy a new dress.", "Doktor tavsiyesi değil."),
   ("You should paint your room.", "İlgisiz."),
   ("You should play computer games all day.", "Sağlıksız.")],
  "Konuşmacı ve bağlam içeriği tahmin ettirir.", "doctor advice.", "Sağlık tavsiyesi.",
  g=SC(dict(bg="ap_hastane", kisiler=[("doktor", "yan_gosteren", 0.35, 0.72)])), tarif="Doktor tavsiye veriyor.", beceri="dinlemeye hazırlık")
# 19
Q("L4", "Uzun şıklı", "zor",
  "Listen to the radio programme.\n\n\"Twins Ece and Ayşe look the same: they both have long brown hair and brown eyes. But they are very different. Ece is outgoing and loves dancing. Ayşe is shy and prefers reading.\"\n\n**Which is correct?**",
  "The twins look the same, but their personalities are different.",
  [("The twins look different and they have the same personality.", "Ters."),
   ("Ece is shy and Ayşe loves dancing.", "Ters."),
   ("Both twins have short blond hair.", "Uzun kahverengi.")],
  "Görünüş/kişilik karşıtlığı.", "look the same, but different.", "Görünüş aynı, kişilik farklı.",
  g=SC(dict(bg="ap_salon", kisiler=[("ayse", "on_duz", 0.35, 0.55), ("ayse", "on_duz", 0.65, 0.55)], nesneler=[("radyo", 0.88, 0.97, 0.12)])), uzun=True, tarif="İkizler ve radyo.", beceri="karşılaştırma dinleme")
# 20
Q("L2", "K8 Boşluk doldurma", "orta",
  "Listen and complete Kerem's note.\n\nTeacher: \"For the school play, wear a white shirt and black shoes.\"\n\nNote: shirt: ______ / shoes: black\n\n**Which word completes it?**",
  "white",
  [("black", "Ayakkabı rengi."),
   ("blue", "Söylenmiyor."),
   ("red", "Söylenmiyor.")],
  "Ayrıntı not edilir.", "white shirt.", "white.",
  g=BELGE("School Play – What to Wear", "shirt: ______\nshoes: black\ntime: 3 pm", ["tisort", "ayakkabi_cift_kirmizi" if False else "spor_ayakkabi"], kisi="kerem", renk="#F3EEFB"),
  uyaran="belge", tarif="Kerem'in notu.", beceri="not alma")

# ---------------- OYSS
OY("L2", "OYSS (görselli)", "orta",
   "Listen to Ece describing four people. **Write** the names under the pictures.\n\"Mr Demir is bald and has got a moustache. Ms Kaya has got long hair. Grandpa has got white hair and a walking stick. Dad has got short black hair.\"",
   [P("**Write** the names.", "Ms Kaya, Dad, Grandpa, Mr Demir (resim sırasına göre)", 4, "Her doğru 1 puan.")],
   "Betimleme eşleme.", g=SC(dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
       dict(zemin_renk=K.P["acik_sari"], kisiler=[("ogrt_k", "on_duz", 0.5, 0.78)]), dict(zemin_renk=K.P["acik_sari"], kisiler=[("baba", "on_duz", 0.5, 0.8)]),
       dict(zemin_renk=K.P["acik_sari"], nesneler=[("dede_beyaz_baston", 0.5, 0.97, 0.78)]), dict(zemin_renk=K.P["acik_sari"], kisiler=[("esnaf", "on_duz", 0.5, 0.78)])]), [bant(4, 1, 0.14, ["1", "2", "3", "4"])], boyut=(1800, 700)),
   tarif="4 yetişkin portresi.", beceri="betimleme dinleme")

OY("L3", "OYSS (bağlam)", "orta",
   "Listen.\nDoctor: \"What's wrong, Yusuf?\" Yusuf: \"I've got a toothache.\" Doctor: \"You should go to the dentist and you shouldn't eat sweets.\"",
   [P("**Write** Yusuf's problem.", "He has got a toothache.", 2), P("**Write** two pieces of advice.", "Go to the dentist. Don't eat sweets.", 4, "Her doğru öneri 2 puan.")],
   "Sağlık diyaloğu.", uyaran="metin", beceri="ayrıntı dinleme")

OY("L4", "OYSS (görselli)", "zor",
   "Listen to the radio programme about twins Ece and Ayşe. **Answer.**\n\"They look the same, but Ece is outgoing and loves dancing. Ayşe is shy and prefers reading.\"",
   [P("**Write** one similarity and one difference.", "Similarity: long brown hair. Difference: Ece is outgoing, Ayşe is shy.", 4, "Her doğru öge 2 puan."),
    P("**Write** which twin is more like you and why.", "Ayşe, because I like reading too.", 2)],
   "Karşılaştırma ve kendine aktarım.", g=SC(dict(bg="ap_park", kisiler=[("ayse", "on_ziplayan", 0.35, 0.55), ("ayse", "yan_oturan", 0.7, 0.5)], nesneler=[("kitap_acik", 0.8, 0.8, 0.08)])), tarif="İkizler parkta.", beceri="dinleme sonrası görüş")

OY("L2", "OYSS (görselli)", "kolay",
   "Listen to Mum. \"Take your hat, your scarf and your boots. It's snowing!\" **Circle** and **write** the three things.",
   [P("**Write** the three things.", "hat, scarf, boots", 3, "Her doğru 1 puan.")],
   "Kıyafet dinleme.", g=SC(dict(_boyut=(1600, 600), ham=[lambda W, H: "".join(K.ikon(a)((i + 0.5) * W / 6, 0.5 * H, 0.5 * H) for i, a in enumerate(["bere", "sort", "atki", "sandalet", "bot", "tisort"]))])),
   tarif="6 kıyafet ikonu.", beceri="kıyafet sözcükleri")

OY("L1", "OYSS (bağlam)", "kolay",
   "You are going to listen to \"My Best Friend\".",
   [P("**Write** three words you expect to hear.", "kind, funny, tall, long hair (herhangi üçü)", 3, "Her uygun sözcük 1 puan.")],
   "Dinlemeye hazırlık.", uyaran="metin", beceri="dinlemeye hazırlık")
