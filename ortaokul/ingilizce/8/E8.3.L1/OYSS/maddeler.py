# E8.3.L1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Listen to (read) Aunt Leyla.\n\"Let's make a cheese toast. First, take two slices of bread. Then put some cheese between them. Next, put the toast in the toaster for three minutes. Finally, cut it in half and serve it with tea.\"",
  [p("a", "What is Aunt Leyla making?", "A cheese toast.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Write the numbers of the pictures in the correct order.", "3 – 1 – 4 – 2", 2, "Doğru sıra: 2 puan.", "İki adım doğru yerde: 1 puan.", "Yanlış: 0 puan."),
   p("c", "How long does the toast stay in the toaster?", "For three minutes.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan.")],
  "Süreci dinleyip ürün ve sıra belirleme.",
  g=lambda n: adimlar(n, ["peynir_dilim", "cay_takimi", "ekmek", "saat_3"], adlar=("1", "2", "3", "4")),
  cizim="Karışık tost adımları (1 peynir, 2 çay, 3 ekmek, 4 süre).", beceri="süreç sırası")

O("orta", "resim", "Listen to (read) the cooking show.\n\"Today's dish is menemen. Chop two tomatoes and a green pepper. Fry the pepper in olive oil for two minutes. Add the tomatoes and cook for five minutes. Break three eggs into the pan and stir gently.\"",
  [p("a", "Write the FOUR ingredients you hear.", "tomatoes, green pepper, olive oil, eggs", 2, "Dört malzeme: 2 puan.", "İki-üç malzeme: 1 puan.", "Bir ya da hiç: 0 puan."),
   p("b", "How many eggs do you need?", "Three.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("c", "Which ingredient is cooked first? Which verb is used?", "The pepper; fry.", 2, "Malzeme + fiil: 2 puan.", "Yalnız biri: 1 puan.", "Yanlış: 0 puan.")],
  "Süreçten malzeme ve sıra bilgisi.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("baba", "yan_gosteren", 0.3, 0.9)], nesneler=[("sebze_tabak", 0.6, 0.72, 0.15), ("yumurta_ikili", 0.75, 0.72, 0.1), ("zeytinyagi_sise", 0.88, 0.7, 0.15)])),
  cizim="Mutfakta menemen yapan baba.", beceri="malzeme dinleme")

O("orta", "metin", "Listen to (read) Selin.\n\"Last week I learned how to make lemonade at my cooking course. It was easy, but the most important part is to wait. You must keep it in the fridge for two hours before you drink it.\"",
  [p("a", "What is the main idea of Selin's talk?", "She learned to make lemonade, and waiting is the most important part.", 2, "Ürün + ana nokta: 2 puan.", "Yalnız biri: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Where did she learn it?", "At her cooking course.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("c", "Why do you think she must keep it in the fridge?", "Because lemonade tastes better cold.", 2, "Mantıklı gerekçe: 2 puan.", "Eksik gerekçe: 1 puan.", "Yok: 0 puan.")],
  "Ana fikir ve çıkarım.", beceri="ana fikir")

O("zor", "resim", "Listen to (read) the recipe for 4 people.\n\"You need 400 grams of rice, 2 onions, 1 litre of water and 50 grams of butter.\"\nThe graph shows the amounts for 2 people.",
  [p("a", "Is the graph correct for 2 people? Check each bar.", "Rice 200 – correct; butter 25 – correct.", 2, "İki çubuğun doğru değerlendirmesi: 2 puan.", "Biri doğru: 1 puan.", "Yanlış: 0 puan."),
   p("b", "How much rice do you need for 8 people?", "800 grams.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("c", "Write the first TWO steps of cooking rice using 'First' and 'Then'.", "First, wash the rice. Then, melt the butter in a pot.", 2, "İki mantıklı adım + bağlaç: 2 puan.", "Bir adım: 1 puan.", "Yok: 0 puan.")],
  "Miktarları ölçekleme ve adım yazma.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [200, 25], ["pirinc_kase", "tereyagi_paket"], 220, 11, adlar=["rice (g)", "butter (g)"]),
  cizim="2 kişilik miktar grafiği.", beceri="miktar hesaplama")

O("zor", "metin", "Listen to (read) the short talk.\n\"In many Turkish homes, families make tarhana in summer. They mix flour, yoghurt, tomatoes and peppers. They leave the mixture for some days. Then they dry it in the sun and keep it for winter soups.\"",
  [p("a", "When do families make tarhana?", "In summer.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Put the process in order in THREE short phrases.", "mix the ingredients → leave it for some days → dry it in the sun", 3, "Üç adım doğru sırada: 3 puan.", "Her doğru adım 1 puan.", "Yok: 0 puan."),
   p("c", "Why do they keep it?", "To make soup in winter.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan.")],
  "Kültürel süreç dinleme.", beceri="süreç özetleme")
