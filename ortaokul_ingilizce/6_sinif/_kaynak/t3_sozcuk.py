from kit6 import *

def izgara(ikonlar, su=4):
    n = len(ikonlar); sa = math.ceil(n / su); W, H = 1600, 450 * sa
    def h(W_, H_):
        o = []; cw, ch = W_ / su, H_ / sa
        for i, a in enumerate(ikonlar):
            r, c = divmod(i, su); x, y = c * cw, r * ch
            o.append(K.rect(x + 10, y + 10, cw - 20, ch - 20, "#FFFFFF", rx=14, sw=3))
            o.append(K.ikon(a)(x + cw / 2, y + ch * 0.5, min(cw, ch) * 0.55))
        return "".join(o)
    ek = [kutu((i % su) * (1 / su) + 0.01, (i // su) * (1 / sa) + 0.02, 0.06, 0.16 / sa, str(i + 1), kalin=True, maks=64) for i in range(n)]
    return SC(dict(_boyut=(W, H), ham=[h]), ek)

# 1
Q("V1", "K8 Resim ↔ sözcük", "kolay",
  'Ece is packing a bag for a winter trip, and she numbers the things on her bed.\n\n**Which word goes with picture 2?**',
  "scarf",
  [("gloves", "Resim 3."),
   ("boots", "Resim 4."),
   ("hat", "Resim 1.")],
  "Kıyafet adı.", "1 bere, 2 atkı, 3 eldiven, 4 bot.", "scarf.",
  g=izgara(["bere", "atki", "eldiven_kis", "bot"]), tarif="4 kış kıyafeti.", beceri="kıyafetler",
  surum=2)
# 2
Q("V1", "K8 Vücut", "kolay",
  'In the Science lesson, the teacher points to the top part of the skeleton model.\n\n**Which body part is it?**',
  "head",
  [("knee", "Bacakta."),
   ("foot", "En altta."),
   ("elbow", "Kolda.")],
  "Vücut bölümü.", "En üst: baş.", "head.",
  g=SC(dict(zemin_renk=K.P["acik_gri"], nesneler=[("insan_iskeleti_on", 0.5, 0.97, 0.9)], ham=[lambda W, H: f'<path d="M{0.53*W},{0.12*H} L{0.72*W},{0.12*H}" stroke="#C0392B" stroke-width="8"/>' + K.circle(0.53 * W, 0.12 * H, 10, "#C0392B", sw=2)])), tarif="İskelet, baş okla gösteriliyor.", beceri="vücut bölümleri",
  surum=2)
# 3
Q("V1", "K6 Zıt anlam", "kolay",
  'Kerem\'s family made a height chart on the wall. Kerem says: "My dad is ______, but my little brother Can is ______."\n\n**Which pair of opposite words completes Kerem\'s sentence?**',
  "tall – short",
  [("thin – slim", "Eş anlam."),
   ("pretty – beautiful", "Eş anlam."),
   ("kind – nice", "Eş anlam.")],
  "Zıt sıfat.", 'Boy çizelgesi: baba en uzun, Can en kısa.', "tall – short.",
  g=SC(dict(zemin_renk="#EEE", ham=[lambda W, H: K.boy_siralamasi(W, H, ["baba", "kerem", "can"], [0.84, 0.6, 0.44])] + AD_ETIKET([("Dad", 0.167, 0.965), ("Kerem", 0.5, 0.965), ("Can", 0.833, 0.965)])[0]), AD_ETIKET([("Dad", 0.167, 0.965), ("Kerem", 0.5, 0.965), ("Can", 0.833, 0.965)])[1]), tarif='Boy çizelgesi: baba, Kerem, küçük kardeş Can.', beceri="zıt sıfatlar",
  surum=2,
  uyaran='grafik')
# 4
Q("V1", "K8 Kişilik", "orta",
  'Ms Kaya reads a sentence about Ali: "Ali always shares his snacks and toys with his friends."\n\n**Which word describes Ali?**',
  "generous",
  [("lazy", "Paylaşmakla ilgisiz."),
   ("selfish", "Tersi."),
   ("rude", "Tersi.")],
  "Davranış → sıfat.", "shares.", "generous.",
  g=SC(dict(bg="ap_park", kisiler=[("ali", "yan_gosteren", 0.36, 0.55), ("emre", "yan_duz", 0.62, 0.55, True)], ham=[lambda W, H: K.nesne("kurabiye", 0.435 * W, 0.51 * H, h=0.07 * H, capa="merkez")])), tarif="Ali kurabiye paylaşıyor.", beceri="kişilik sıfatları",
  surum=2)
# 5
Q("V1", "K3 Kategori", "orta",
  'Defne sorts words into groups in her vocabulary notebook.\n\n**Which group shows only personality words?**',
  "honest – lazy – friendly",
  [("curly – straight – bald", "Saç."),
   ("tall – slim – short", "Görünüş."),
   ("jacket – skirt – boots", "Kıyafet.")],
  "Kategori ayırma.", "personality.", "honest-lazy-friendly.",
  uyaran="metin", uzun=True, beceri="kategori",
  surum=2)
# 6
Q("V1", "K5 Farklı olan", "orta",
  'Zeynep puts five things for the trip on the floor and numbers them.\n\n**Which one is <u>NOT</u> worn on the feet?**',
  "3",
  [("1", "Ayakkabı."),
   ("2", "Sandalet."),
   ("4", "Bot.")],
  "Kategori farkı.", "1 spor ayakkabı, 2 sandalet, 3 bere, 4 bot.", "3.",
  g=izgara(["spor_ayakkabi", "sandalet", "bere", "kar_ayakkabisi"]), kt="olumsuz", tarif="4 nesne.", beceri="kıyafet kategorisi",
  surum=2)
# 7
Q("V1", "K8 Boşluk doldurma", "orta",
  'Yusuf is describing his grandfather to his class:\n\n"My grandfather hasn\'t got any hair. He is ______."\n\n**Which word completes Yusuf\'s sentence?**',
  "bald",
  [("curly", "Saçı var demek."),
   ("blond", "Saç rengi."),
   ("fair", "Saç rengi.")],
  "Bağlamdan sözcük.", "hasn't got any hair.", "bald.",
  uyaran="metin", beceri="görünüş sözcükleri",
  surum=2)
# 8
Q("V1", "K6 Eşleştirme", "orta",
  'Kerem visits the school nurse for an eye test. He can read only the first two lines of the chart, and he says: "I can\'t see the board well."\n\n**Which body part is Kerem\'s problem about?**',
  "eyes",
  [("ears", "Duymak."),
   ("teeth", "Diş."),
   ("legs", "Yürümek.")],
  "İşlev → vücut bölümü.", "see.", "eyes.",
  g=BELGE("School Nurse · Eye Test", "Line 1:   E\nLine 2:   F  P\nLine 3:   T  O  Z\nLine 4:   L  P  E  D\nKerem's result: Lines 1–2 ✔   Lines 3–4 ✘", ["gozluk" if False else "buyutec"], kisi="kerem", renk="#D7F0FF", punto=56), tarif="Göz testi kartı: harf satırları ve Kerem'in sonucu.", beceri="vücut işlevleri",
  surum=2,
  uyaran='belge')
# 9
Q("V1", "Grafikli", "orta",
  '6A students voted for their favourite clothes, and the results are in a graph.\n\n**Which item is the most popular?**',
  "trainers",
  [("dresses", "8."),
   ("jeans", "10."),
   ("jumpers", "6.")],
  "En yüksek çubuk.", "jeans 10, trainers 14, dresses 8, jumpers 6.", "trainers.",
  g=CUBUK([10, 14, 8, 6], ["pantolon", "spor_ayakkabi", "elbise", "kazak"], 16, 8, baslik="Favourite clothes in 6A"), uyaran="grafik", tarif="Kıyafet tercihi grafiği (ikonlu).", beceri="kıyafet + grafik",
  surum=2)
# 10
Q("V1", "K8 Tanım", "orta",
  'In a word game, Can reads a definition: "A person who works hard and doesn\'t give up."\n\n**Which word matches Can\'s definition?**',
  "hard-working",
  [("lazy", "Tersi."),
   ("shy", "Utangaç."),
   ("funny", "Komik.")],
  "Tanım-sözcük.", "works hard.", "hard-working.",
  uyaran="metin", beceri="tanım",
  surum=2)
# 11
Q("V1", "K1 Öncüllü", "zor",
  'Kerem is going out on a cold day, and his mum takes a photo of him.\n\n**I.** He is wearing sunglasses.\n**II.** He is wearing shorts.\n**III.** He is wearing a coat.\n\n**Which of the sentences about the photo are correct?**',
  "Only III",
  [("Only I", "Güneş gözlüğü yok."),
   ("I and II", "Şort yok."),
   ("II and III", "Şort yok.")],
  "Kıyafetler resimden doğrulanır.", "Bereli, montlu, pantolonlu.", "Yalnız III.",
  g=SC(dict(bg="ap_sokak", kisiler=[("kerem", "on_montlu_bereli", 0.5, 0.62)])), tarif="Kerem montlu bereli.", beceri="kıyafetler",
  surum=2)
# 12
Q("V1", "K8 Boşluk doldurma", "zor",
  'Ece is describing a classmate in her diary:\n\n"Elif never says \'please\' or \'thank you\'. She is ______."\n\n**Which word completes Ece\'s sentence?**',
  "impolite",
  [("polite", "Tersi."),
   ("helpful", "İlgisiz."),
   ("patient", "İlgisiz.")],
  "Davranış → olumsuz sıfat.", "never says please.", "impolite.",
  uyaran="metin", beceri="olumsuz sıfat",
  surum=2)
# 13
Q("V1", "K8 Resim ↔ sözcük", "orta",
  'Ayşe numbers the things in her bathroom for a vocabulary poster.\n\n**Which word goes with picture 4?**',
  "toothbrush",
  [("soap", "Resim 1."),
   ("towel", "Resim 2."),
   ("comb", "Yok.")],
  "Kişisel bakım nesnesi.", "1 sabun, 2 havlu, 3 lavabo, 4 diş fırçası.", "toothbrush.",
  g=izgara(["sabun", "havlu", "lavabo_cocuk", "dis_fircasi"]), tarif="4 bakım nesnesi.", beceri="kişisel bakım",
  surum=2)
# 14
Q("V1", "K2 En uygun", "orta",
  'Ece asks Can about his sister: "What does your sister look like?" Can shows the card in his family album.\n\n**Which answer is correct according to the card?**',
  "She's tall and she has got long blond hair.",
  [("She's kind and funny.", 'Kişilik; görünüş sorulmuş.'),
      ("She's short and she has got short black hair.", 'Kartta uzun boylu, uzun sarı saçlı.'),
      ("She's a doctor.", 'Meslek; görünüş değil.')],
  "look like = görünüş.", "What does … look like?", "Görünüş cevabı.",
  g=KARTLAR([(None, "Can's sister · Selin", [("Height:", "tall"), ("Hair:", "long, blond"), ("Eyes:", "blue"), ("Job:", "student")], "kamera")], su=1, W=900, H=640, punto=42, renk="#FFF3C4"), tarif='Albüm kartı: Selin uzun boylu, uzun sarı saç, mavi göz.', beceri="görünüş sorusu",
  surum=2,
  uyaran='belge')
# 15
Q("V1", "K9 Tanım", "zor",
  'Zeynep makes a picture dictionary of clothes and writes definitions for them.\n\n**Which definition is <u>NOT</u> correct?**',
  "gloves: you wear them on your feet",
  [("scarf: you wear it around your neck", "Doğru."),
   ("glasses: they help you see", "Doğru."),
   ("cap: you wear it on your head", "Doğru.")],
  "Tanım kontrolü.", "gloves = eller.", "gloves yanlış.",
  g=TABLO(["Zeynep's Picture Dictionary", "Picture"], [["scarf", "!atki"], ["gloves", "!eldiven_kis"], ["glasses", "!gunes_gozlugu"], ["cap", "!sapka"]], renk="#E2F7D5", punto=44), kt="olumsuz", tarif='Resimli sözlük: atkı, eldiven, gözlük, şapka.', beceri="tanım",
  surum=2,
  uyaran='tablo')
# 16
Q("V1", "K6 Eşleştirme", "orta",
  'Three people are waiting at the bus stop in pictures I–III.\n\n**Which words describe the people?**',
  "I: a pink dress   II: a waistcoat and grey hair   III: a ponytail and a blue jumper",
  [("I: a waistcoat   II: a pink dress   III: a ponytail", "I ve II ters."),
   ("I: a ponytail   II: a pink dress   III: grey hair", "Karışık."),
   ("I: a red coat   II: a black beard   III: a hat", "Resimlerde yok.")],
  "Görünüş/kıyafet sözcükleri.", "I pembe elbise, II yelek-gri saç, III at kuyruğu-mavi kazak.", "Doğru eşleşme.",
  g=SC(dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(zemin_renk=K.P["acik_sari"], kisiler=[("ece", "on_duz", 0.5, 0.75)]), dict(zemin_renk=K.P["acik_sari"], kisiler=[("dede", "on_duz", 0.5, 0.8)]), dict(zemin_renk=K.P["acik_sari"], kisiler=[("zeynep", "on_duz", 0.5, 0.75)])]),
      [bant(3, 1, 0.14, ["I", "II", "III"])]), uzun=True, tarif="3 kişi portresi.", beceri="saç sözcükleri",
  surum=2)
# 17
Q("V1", "K8 Boşluk doldurma", "orta",
  'Mum says to Elif before the picnic: "Wear your ______. It\'s very sunny today."\n\n**Which word completes Mum\'s sentence?**',
  "sunglasses",
  [("gloves", "Soğuk."),
   ("raincoat", "Yağmur."),
   ("scarf", "Soğuk.")],
  "Hava → aksesuar.", "sunny.", "sunglasses.",
  g=SC(dict(bg="ap_sahil", kisiler=[("yusuf", "on_duz", 0.4, 0.6)], nesneler=[("gunes_gozlugu", 0.68, 0.93, 0.06)])), tarif="Güneşli sahil.", beceri="aksesuarlar",
  surum=2)
# 18
Q("V1", "K2 En uygun", "zor",
  'Defne is in a long queue at the supermarket, and she is talking to her friends.\n\n**Which word describes Defne in the picture?**',
  "impatient",
  [("calm", "Tersi."),
   ("patient", "Tersi."),
   ("quiet", "İlgisiz.")],
  "Davranış → sıfat.", "can't wait.", "impatient.",
  g=SAHNE_BALON(dict(bg="ap_market", kisiler=[("ali", "yan_duz", 0.25, 0.56), ("ece", "yan_duz", 0.4, 0.55), ("defne", "on_gosteren", 0.6, 0.58), ("can", "yan_duz", 0.8, 0.56, True)]), [(0.45, 0.03, 0.52, 0.26, 0.62, 0.36, "Why is this queue so long? I can't wait! I'm angry!")], ad_etiket=[("Defne", 0.6, 0.96)]), tarif="Kuyrukta bekleyen öğrenciler; Defne'nin balonu: 'I can't wait! I'm angry!'", beceri="kişilik",
  surum=2)
# 19
Q("V1", "K3 Kategori", "orta",
  'Kerem is labelling a picture of three girls with different hairstyles.\n\n**Which words are about hair?**',
  "curly – straight – wavy",
  [("slim – fat – tall", "Vücut."),
   ("shy – kind – rude", "Kişilik."),
   ("blue – green – brown eyes", "Göz.")],
  "Kategori.", "hair.", "curly-straight-wavy.",
  uyaran="metin", beceri="kategori",
  surum=2)
# 20
Q("V1", "K8 Resim ↔ sözcük", "orta",
  "Ayşe is holding her face and she can't eat her lunch.\n\n**What's the matter with her?**",
  "She has got a toothache.",
  [("She has got a backache.", "Elini yanağına koymuş/diş."),
   ("She has got a sore knee.", "Diz değil."),
   ("She has got a broken arm.", "Kol değil.")],
  "Resimden rahatsızlık.", "Diş fırçası ve üzgün yüz.", "Diş ağrısı.",
  g=SC(dict(bg="ap_salon", kisiler=[("ayse", "on_uzgun", 0.4, 0.6)], dusunce=[(0.55, 0.05, 0.35, 0.28, 0.45, 0.3, ["dis", "yuz:uzgun"])])), tarif="Ayşe üzgün; düşüncede diş.", beceri="rahatsızlıklar",
  surum=2)

# ---------------- OYSS
OY("V1", "OYSS (görselli)", "kolay",
   "Six clothes are on Ayşe's bed for a trip. **Write** their names.",
   [P("**Write** the names of 1–6.", "1 T-shirt, 2 skirt, 3 jacket/coat, 4 socks, 5 trousers/jeans, 6 dress", 6, "Her doğru 1 puan.")],
   "Kıyafet adları.", g=izgara(["tisort", "etek", "mont", "corap", "pantolon", "elbise"], 3), tarif="6 kıyafet.", beceri="kıyafetler",
  surum=2)

OY("V1", "OYSS (bağlam)", "orta",
   'In a word game, students write the opposite of each word.',
   [P("tall", "short", 1), P("kind", "unkind / rude", 1), P("lazy", "hard-working", 1), P("curly", "straight", 1), P("shy", "outgoing", 1)],
   "Zıt anlam.", uyaran="metin", beceri="zıt anlam",
  surum=2)

OY("V1", "OYSS (görselli)", "orta",
   'Three people are in the picture. **Write** one sentence for each.',
   [P("**Write** what each person looks like.", "I: She is wearing a red jacket and jeans. II: She has got grey hair. III: She is wearing a yellow jumper.", 6, "Her doğru cümle 2 puan.")],
   "Görünüş betimleme.", g=SC(dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
       dict(zemin_renk=K.P["acik_mavi"], kisiler=[("defne", "on_duz", 0.5, 0.75)]), dict(zemin_renk=K.P["acik_mavi"], kisiler=[("nine", "on_duz", 0.5, 0.78)]), dict(zemin_renk=K.P["acik_mavi"], kisiler=[("elif", "on_duz", 0.5, 0.75)])]),
       [bant(3, 1, 0.14, ["I", "II", "III"])]), tarif="3 kişi.", beceri="görünüş",
  surum=2)

OY("V1", "OYSS (bağlam)", "orta",
   'Kerem describes his friends, but four words are missing. Complete his sentences with: **generous – patient – honest – cheerful**',
   [P("\"She always tells the truth. She is ______.\"", "honest", 1), P("\"He shares everything. He is ______.\"", "generous", 1),
    P("\"She is always happy. She is ______.\"", "cheerful", 1), P("\"He can wait calmly. He is ______.\"", "patient", 1)],
   "Bağlamda sözcük.", uyaran="metin", beceri="kişilik",
  surum=2)

OY("V1", "OYSS (bağlam)", "kolay",
   'The Science teacher asks the class about body parts.',
   [P("We see with our ______.", "eyes", 1), P("We hear with our ______.", "ears", 1), P("We walk with our ______.", "legs/feet", 1)],
   "Vücut bölümleri.", uyaran="metin", beceri="vücut",
  surum=2)
