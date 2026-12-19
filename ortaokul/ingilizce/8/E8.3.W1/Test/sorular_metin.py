# E8.3.W1 · 20 soru (bağlaçlarla süreç yazma).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())

import sys as _s, os as _o; _s.path.insert(0, _o.path.join(BURA, "..", "..", "_onarim")); import onar8 as O8   # denetim ing78 onarımı
# 1
Q("Adımlar → yazı", "kolay", "resim",
  "Selin is writing how to make a cup of tea. Look at the steps.\n**Which paragraph should she write?**",
  "First, boil the water. Then, put a tea bag in a cup. After that, pour the water. Finally, add some sugar.",
  [("First, add sugar. Then, boil the water. Finally, put a tea bag in a cup.", "Sıra yanlış."), ("Boil the water because the tea bag is in the cup.", "Bağlaç yanlış."),
   ("I like tea very much, and I drink it every morning.", "Süreç değil.")],
  "Görsel sıra + sıralama bağlaçları.", "1 kaynat, 2 poşet, 3 dök, 4 şeker.", "Doğru paragraf.",
  g=lambda n: O8.adim_cay(GD, n),
  cizim="Çay adımları.", beceri="görselden süreç yazma", uzun=True)

# 2
Q("Bağlaç", "kolay", "metin",
  "\"Wash the apples. ______, cut them into small pieces.\"\n**Which linker completes the sentence?**",
  "Then",
  [("Because", "Neden değil."), ("Finally", "İki adımlı sürecin ortası."), ("But", "Zıtlık yok.")],
  "İkinci adım için 'Then'.", "Yıka → kes.", "Then.", g=None, beceri="bağlaç")

# 3
Q("Eksik adım · yazı", "orta", "resim",
  "Kaan is writing how to make a sandwich. Step 3 is missing in his text.\n\"First, take two slices of bread. Next, spread some butter on them. ______ Finally, close the sandwich and enjoy it!\"\n**Which sentence completes the text?**",
  "After that, put some cheese and tomatoes on one slice.",
  [("First, go to the bakery.", "Başta olur; 'First' ikinci kez."), ("Finally, eat it with your friends.", "'Finally' sonda zaten var."), ("Because bread is cheap.", "Adım değil.")],
  "Eksik adım + uygun bağlaç.", "Ekmek, tereyağı, ?, kapat.", "After that…",
  g=lambda n: adimlar(n, ["ekmek", "tereyagi_paket", None, "sandvic"], adlar=("1", "2", "3 ?", "4")),
  cizim="Sandviç adımları; 3 boş.", beceri="eksik adım yazma")

# 4
Q("Hata bulma", "orta", "metin",
  "Read Deniz's text.\n(I) First, put the pasta in boiling water. (II) Finally, cook it for ten minutes. (III) After that, drain the water. (IV) Then, add the sauce and serve.\n**Which sentence has the WRONG linker?**",
  "II",
  [("I", "Doğru."), ("III", "Doğru."), ("IV", "Doğru.")],
  "'Finally' son adım içindir.", "II 'Finally' yerine 'Next' olmalı.", "II.", g=None, beceri="bağlaç denetimi")

# 5
Q("Grafik → cümle", "orta", "grafik",
  "Ela is writing the ingredients part of her muffin recipe.\n**Which sentence matches the graph?**",
  "You need 200 grams of flour, 100 grams of sugar and 50 grams of butter.",
  [("You need 100 grams of flour and 200 grams of sugar.", "Ters."), ("You need the same amount of sugar and butter.", "100 ve 50."), ("You need 50 grams of flour.", "Un 200.")],
  "Grafik değerleri yazıya aktarılır.", "un 200, şeker 100, tereyağı 50.", "Doğru cümle.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [200, 100, 50], ["ekmek", "kup_seker", "tereyagi_paket"], 220, 11, adlar=["flour (g)", "sugar (g)", "butter (g)"]),
  cizim="Muffin malzeme grafiği.", beceri="miktar yazma")

# 6
Q("Sıralama", "orta", "metin",
  "Put the sentences in order to write a short process text. The pictures show sentences a–d.\na) Next, plant the seeds in the soil.\nb) First, fill a pot with soil.\nc) Finally, put the pot in a sunny place.\nd) Then, water them a little.\n**Which is the correct order?**",
  "b – a – d – c",
  [("a – b – d – c", "'First' başta."), ("b – d – a – c", "Ekmeden sulanmaz."), ("b – a – c – d", "'Finally' sonda.")],
  "Bağlaçlar ve mantık sırası.", "Saksı → tohum → su → güneş.", "b – a – d – c.",
  g=lambda n: adimlar(n, ["tohum_cimlenme", "saksi_bos", "gunes_disk", "sulama_kabi"], adlar=("a", "b", "c", "d")), cizim="a–d adım görselleri.", beceri="paragraf sırası")

# 7
Q("Panel → yazı", "zor", "resim",
  "Look at pictures I–III. Tuna writes how olive oil is made.\n**Which text is the best?**",
  "First, the olives are picked. Then they are taken to the factory. Finally, the oil is put into bottles.",
  [("First, the oil is put into bottles. Then the olives are picked.", "Sıra ters."), ("The olives are picked because the factory is big.", "Bağlaç yanlış."),
   ("Olive oil is healthy and delicious.", "Süreç değil.")],
  "Panel sırası + edilgen + bağlaç.", "I toplama, II fabrika, III şişe.", "Doğru metin.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(bg="ap_koy", kisiler=[("baba", "yan_gosteren", 0.35, 0.9)], nesneler=[("zeytin", 0.72, 0.45, 0.25, "merkez"), ("sepet", 0.75, 0.92, 0.15)]),
      dict(bg="ap_sehir", nesneler=[("fabrika", 0.5, 0.85, 0.6)]), dict(bg="ap_market", nesneler=[("zeytinyagi_sise", 0.5, 0.8, 0.4)])]), 1800, 700,
      ogeler=[bant(3, 1, 0.14, ["I", "II", "III"])]),
  cizim="I toplama, II fabrika, III şişe.", beceri="edilgen süreç yazma", uzun=True)

# 8
Q("Birleştirme", "orta", "metin",
  "Look at the pictures.\n\"Put the cake in the oven. Wait for forty minutes.\"\n**Which is the best way to join the sentences?**",
  "Put the cake in the oven and wait for forty minutes.",
  [("Put the cake in the oven but wait for forty minutes.", "Zıtlık yok."), ("Put the cake in the oven because wait for forty minutes.", "Dilbilgisi hatası."), ("Put the cake in the oven or wait for forty minutes.", "Seçenek değil.")],
  "Ardışık adımlar 'and' ile.", "İki eylem art arda.", "and.",
  g=lambda n: adimlar(n, ["kek", "kum_saati"], adlar=("oven", "40 minutes"), W=1400, H=900), cizim="Kek ve 40 dk.", beceri="cümle birleştirme")

# 9
Q("Sahne → yazı", "kolay", "resim",
  "Look at the picture. Elif is writing the first step of her salad recipe.\n**Which sentence fits?**",
  "First, wash all the vegetables carefully.",
  [("Finally, serve the salad cold.", "İlk adım değil."), ("Salad is my favourite food.", "Süreç değil."), ("First, bake the vegetables for an hour.", "Salata fırınlanmaz.")],
  "Görsel: sebze + musluk.", "Tezgâhta sebzeler.", "Yıkamak.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("elif", "yan_duz", 0.3, 0.9)], nesneler=[("sebze_tabak", 0.62, 0.62, 0.15), ("musluk_lavabo_acik", 0.82, 0.68, 0.22)])),
  cizim="Mutfakta Elif, sebzeler, musluk.", beceri="ilk adım yazma")

# 10
Q("Emir kipi", "kolay", "metin",
  "**Which sentence is written correctly for a recipe?**",
  "Then, add two spoons of honey.",
  [("Then, adds two spoons of honey.", "Emir kipi -s almaz."), ("Then, adding two spoons of honey.", "Emir değil."), ("Then, to add two spoons of honey.", "Emir değil.")],
  "Talimat: yalın fiil.", "Emir kipi.", "add.", g=None, beceri="emir kipi")

# 11
Q("Mesaj → düzeltme", "orta", "resim",
  "Read Ali's message. He forgot the linkers.\n**Which version is the best?**",
  "First, cut the potatoes. Then, add oil and salt. Finally, bake them for forty minutes.",
  [("Finally, cut the potatoes. First, add oil and salt. Then, bake them.", "Bağlaçlar yanlış yerde."), ("Cut the potatoes, but add oil and salt, or bake them.", "Bağlaçlar anlamsız."),
   ("Because cut the potatoes. So add oil. And bake.", "Dilbilgisi hatalı.")],
  "Sıralama bağlaçları doğru yerde.", "Kes → yağ/tuz → fırın.", "Doğru sürüm.",
  g=lambda n: sohbet_genis(n, "ali", "kerem", [("sol", "Cut the potatoes. Add oil and salt. Bake them for forty minutes."), ("sag", "Thanks! Can you write it with linkers for my homework?")]),
  cizim="Ali–Kerem mesajı.", beceri="bağlaç ekleme")

# 12
Q("Uygun olmayan", "orta", "metin",
  "(I) First, mix the flour, eggs and milk. (II) My brother loves football. (III) Then, pour the mixture into a hot pan. (IV) Finally, turn the pancake and cook the other side.\n**Which sentence should be removed?**",
  "II",
  [("I", "Uygun."), ("III", "Uygun."), ("IV", "Uygun.")],
  "Paragraf birliği.", "II konu dışı.", "II.", kt="olumsuz", g=None, beceri="paragraf birliği")

# 13
Q("Adımlar → cümle", "orta", "resim",
  "Look at the steps for making a fruit smoothie.\n**Which sentence describes steps 2 and 3 correctly?**",
  "After that, add a glass of milk and then a spoon of honey.",
  [("After that, add some salt and then some oil.", "Görselde yok."), ("Finally, cut the banana.", "1. adım."), ("Then, put it in the oven.", "Fırın yok.")],
  "Adım 2 süt, adım 3 bal.", "1 muz, 2 süt, 3 bal, 4 karıştır.", "Doğru cümle.",
  g=lambda n: adimlar(n, ["muz", "sut_bardak", "bal_kavanoz", "meyve_suyu"]),
  cizim="Smoothie adımları.", beceri="adım yazma")

# 14
Q("Bağlaç seti", "orta", "metin",
  "\"______ you start, wash your hands. ______ the water boils, add the rice. Cook it ______ the water is gone.\"\n**Which set completes the text?**",
  "Before – When – until",
  [("After – Before – when", "Anlam bozuk."), ("Until – After – before", "Anlam bozuk."), ("When – Until – after", "Anlam bozuk.")],
  "Zaman bağlaçları: before / when / until.", "Başlamadan önce; kaynayınca; su bitene kadar.", "Before – When – until.", g=None, beceri="zaman bağlaçları")

# 15
Q("Sahne · yazı", "zor", "resim",
  "Look at the picture. Can wants to write how he makes his breakfast.\n**Which text matches the picture best?**",
  "First, I boil two eggs. Then I cut some bread and cheese. Finally, I pour a glass of milk.",
  [("First, I make pizza. Then I bake a cake.", "Görselde yok."), ("I never eat breakfast because I am late.", "Süreç değil; görselle çelişir."),
   ("First, I fry fish. Then I make soup.", "Görselde yok.")],
  "Görseldeki yiyecekler + bağlaç.", "Yumurta, ekmek, peynir, süt.", "Doğru metin.",
  g=lambda n: adimlar(n, ["yumurta_ikili", "ekmek", "peynir_dilim", "sut_bardak"], kisi=("can", "on_gosteren")),
  cizim="Can'ın kahvaltı malzemeleri.", beceri="görselden yazma", uzun=True)

# 16
Q("Edilgen", "orta", "metin",
  "Our class is writing how paper is recycled.\n\"First, old paper ______. Then it ______ to a factory.\"\n**Which pair is correct?**",
  "is collected – is taken",
  [("collects – takes", "Edilgen gerekir."), ("collected – taken", "'is' eksik."), ("is collecting – is taking", "Edilgen değil.")],
  "Süreç yazısında edilgen.", "Kâğıt toplanır, götürülür.", "is collected – is taken.", g=None, beceri="edilgen")

# 17
Q("Duyuru → yazı", "orta", "resim",
  "Read the notice. Efe writes the steps for his classmates.\n**Which sentence is correct?**",
  "First, sign up in Room 3. Then, bring an empty jar on Thursday.",
  [("First, bring a jar on Monday. Then, sign up.", "Sıra ve gün yanlış."), ("Sign up because jam is sweet.", "Bağlaç yanlış."), ("Finally, sign up in Room 3.", "İlk adım.")],
  "Duyurudaki sıra ve bilgiler.", "Oda 3 kayıt; perşembe kavanoz.", "Doğru cümle.",
  g=lambda n: ilan(n, dict(bg="ap_okul_bahce", nesneler=[("bal_kavanoz", 0.85, 0.88, 0.12)]), (0.18, 0.06, 0.64, 0.46),
                   "JAM WORKSHOP! Step 1: Sign up in Room 3. Step 2: Bring an empty jar on Thursday. Step 3: Make jam with us and take it home!"),
  cizim="Okulda reçel atölyesi duyurusu.", beceri="duyurudan yazma")

# 18
Q("Kapanış", "orta", "metin",
  "\"First, mix yoghurt and water. Then, add a little salt. Next, whisk it until it's foamy. ______\"\n**Which is the best final sentence?**",
  "Finally, pour it into glasses and enjoy your ayran!",
  [("First, buy some yoghurt.", "Başlangıç adımı."), ("Ayran is from Türkiye.", "Bilgi; adım değil."), ("Then, put it in the oven.", "Ayran fırınlanmaz.")],
  "Son adım + 'Finally'.", "Ayran süreci.", "Kapanış adımı.", g=None, beceri="kapanış")

# 19
Q("Tablo → yazı", "orta", "resim",
  "The table shows which jobs Defne (row 1) does when she helps cook dinner (✓). (Columns: wash the vegetables, set the table, use the oven, wash the dishes)\n**Which sentence is correct for her text?**",
  "I wash the vegetables and set the table, but I don't use the oven.",
  [("I use the oven and wash the vegetables.", "Fırın ✗."), ("I don't help in the kitchen.", "Yardım ediyor."), ("I only use the oven.", "Fırın ✗.")],
  "Tablo ✓/✗ yazıya aktarılır.", "sebze ✓, masa ✓, fırın ✗, bulaşık ✗.", "Doğru cümle.",
  g=lambda n: tablo(n, ["defne"], ["sebze_tabak", "catal", "firin_kurek", "musluk_lavabo_acik"], [["tik", "tik", "carpi", "carpi"]], H=600),
  cizim="Defne'nin mutfak görevleri.", beceri="tablodan yazma")

# 20
Q("En iyi metin", "zor", "metin",
  "**Which is the best short text describing a process?**",
  "To make lemonade, first squeeze four lemons. Then add a litre of water and some sugar. After that, stir it well. Finally, add ice and serve.",
  [("Lemonade is cold. Lemons are yellow. I like summer.", "Süreç yok."), ("Finally squeeze lemons. First add ice. Then water.", "Bağlaçlar yanlış."),
   ("To make lemonade, squeezes four lemons and adds water.", "Emir kipi hatalı.")],
  "Amaç cümlesi + sıralı adımlar + bağlaç.", "Dört metin.", "Doğru metin.", g=None, beceri="süreç metni", uzun=True)
