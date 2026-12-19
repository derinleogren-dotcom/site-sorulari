# E8.3.SP1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Look at the steps for making a fruit salad.",
  [p("a", "Describe the process in FOUR sentences. Use 'first', 'then', 'after that' and 'finally'.",
     "First, wash the fruit. Then, peel the bananas and oranges. After that, chop them into pieces. Finally, put them in a bowl and add honey.", 4,
     "Dört doğru adım + dört bağlaç: 4 puan.", "Her doğru adım 1 puan; bağlaç eksikse yarım puan düşülür.", "İlgisiz: 0 puan."),
   p("b", "Is fruit salad healthy? Write ONE sentence with a reason.", "Yes, because fruit has a lot of vitamins.", 1, "Görüş + neden: 1 puan.", "—", "Yok: 0 puan.")],
  "Görsel adımlardan süreç anlatma.",
  g=lambda n: adimlar(n, ["musluk_lavabo_acik", "muz", "portakal", "bal_kavanoz"], adlar=("1 wash", "2 peel", "3 chop", "4 bowl & honey")),
  cizim="Meyve salatası adımları.", beceri="süreç anlatma")

O("orta", "resim", "The graph shows the ingredients for a pancake recipe (for 4 people). You also need 2 eggs.",
  [p("a", "Describe the ingredients in ONE sentence with the amounts.", "We need 250 grams of flour, 500 ml of milk and 2 eggs.", 2, "Üç doğru miktar: 2 puan.", "İki doğru: 1 puan.", "Yanlış: 0 puan."),
   p("b", "How much flour do you need for 8 people?", "500 grams.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("c", "Describe how to cook the pancakes in TWO steps.", "First, mix everything in a bowl. Then fry them in a hot pan.", 2, "İki mantıklı adım: 2 puan.", "Bir adım: 1 puan.", "Yok: 0 puan.")],
  "Grafikten miktar ve süreç.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [250, 500], ["ekmek", "sut_bardak"], 550, 11, adlar=["flour (g)", "milk (ml)"]),
  cizim="Krep malzemesi grafiği (yumurta: 2, metinde).", beceri="miktar anlatma")

O("orta", "metin", "Your foreign friend wants to make Turkish tea. Here are the notes:\n• kettle: boil water\n• teapot: 2 spoons of tea + hot water\n• wait 15 minutes\n• serve in glasses",
  [p("a", "Write the process as a short description (4 sentences) using imperatives.", "Boil the water in the kettle. Put two spoons of tea in the teapot and add hot water. Wait for fifteen minutes. Serve it in tea glasses.", 4,
     "Dört doğru emir cümlesi: 4 puan.", "Her doğru cümle 1 puan.", "İlgisiz: 0 puan."),
   p("b", "Add ONE tip for your friend.", "Don't let the tea get too strong.", 1, "Uygun öneri: 1 puan.", "—", "Yok: 0 puan.")],
  "Notlardan talimat yazma.", beceri="emir kipiyle süreç")

O("zor", "resim", "Pictures I–III show how bread is made in a village.",
  [p("a", "Describe each picture in one sentence. Use the passive (is/are + V3) at least once.", "The wheat is grown in the fields. Flour is made in the mill. The bread is baked in the oven.", 3,
     "Üç doğru cümle + en az bir edilgen: 3 puan.", "Her doğru cümle 1 puan.", "Yok: 0 puan."),
   p("b", "Which step do you think is the most difficult? Why?", "Growing the wheat, because it takes months.", 2, "Seçim + gerekçe: 2 puan.", "Yalnız seçim: 1 puan.", "Yok: 0 puan.")],
  "Tarladan sofraya süreç.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(bg="ap_tarla", nesneler=[("bugday_tarla", 0.5, 0.85, 0.5)]), dict(bg="ap_koy", nesneler=[("un_fabrikasi", 0.5, 0.85, 0.6)]),
      dict(bg="ap_mutfak", nesneler=[("ekmek", 0.5, 0.75, 0.3)])]), 1800, 700,
      ogeler=[bant(3, 1, 0.14, ["I", "II", "III"])]),
  cizim="I buğday tarlası, II un değirmeni, III ekmek.", beceri="edilgen süreç")

O("zor", "metin", "Think about your favourite food or drink that you can prepare.",
  [p("a", "Write its name and the ingredients.", "Menemen: eggs, tomatoes, peppers, oil.", 1, "Ad + malzeme: 1 puan.", "—", "Yok: 0 puan."),
   p("b", "Describe how to make it in at least FIVE steps with sequence words.", "First, chop the peppers… Finally, serve it with bread.", 5,
     "Beş mantıklı adım + bağlaçlar: 5 puan.", "Her doğru adım 1 puan.", "İlgisiz: 0 puan.")],
  "Kişisel süreç anlatımı.", beceri="özgün süreç")
