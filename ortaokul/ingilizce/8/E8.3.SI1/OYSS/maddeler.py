# E8.3.SI1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Defne wants to learn how to make ayran from her grandpa. Complete the chat.",
  [p("a", "Write Defne's first question.", "How do you make ayran, Grandpa?", 1, "Uygun süreç sorusu: 1 puan.", "—", "Yok: 0 puan."),
   p("b", "Write Grandpa's answer with TWO steps. Use 'first' and 'then'.", "First, put yoghurt in a jug. Then add cold water and salt.", 2, "İki adım + bağlaç: 2 puan.", "Bir adım: 1 puan.", "Yok: 0 puan."),
   p("c", "Write Defne's follow-up question about salt or water. Use 'How much'.", "How much salt do I need?", 2, "Doğru 'How much' sorusu: 2 puan.", "Yapı hatalı: 1 puan.", "Yok: 0 puan.")],
  "Süreç hakkında soru-yanıt.",
  g=lambda n: U.sohbet_genis(n, "defne", "dede", [("sol", "(a) ......"), ("sag", "(b) ......"), ("sol", "(c) ......"), ("sag", "Just a pinch!")]),
  cizim="Defne–dede boş sohbet.", beceri="süreç sorusu kurma")

O("orta", "resim", "Look at the steps for making a fruit smoothie.",
  [p("a", "Your friend asks: \"What do I need?\" Answer using the pictures.", "You need bananas, milk and honey.", 2, "Görseldeki üç malzeme: 2 puan.", "İki malzeme: 1 puan.", "Yok: 0 puan."),
   p("b", "Your friend asks: \"What do I do after I add the milk?\" Answer.", "Add some honey.", 1, "Doğru adım: 1 puan.", "—", "Yanlış: 0 puan."),
   p("c", "Write ONE question you can ask about this recipe and answer it.", "How long do I mix it? – For one minute.", 2, "Soru + uygun yanıt: 2 puan.", "Yalnız biri: 1 puan.", "Yok: 0 puan.")],
  "Görselden süreç sorusu yanıtlama.",
  g=lambda n: adimlar(n, ["muz", "sut_bardak", "bal_kavanoz", "meyve_suyu"], adlar=("1 bananas", "2 milk", "3 honey", "4 mix & serve")),
  cizim="Smoothie adımları.", beceri="adım soruları")

O("orta", "metin", "Read the interview with a young chef.\nReporter: \"How do you make your famous pizza?\"\nChef Bora: \"First, I prepare the dough and leave it for an hour. Then I add tomato sauce, cheese and mushrooms. Finally, I bake it at 250 degrees for ten minutes.\"",
  [p("a", "How long does Bora leave the dough?", "For an hour.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Write TWO more questions the reporter can ask Bora about the process.", "What do you put in the dough? / Why do you bake it so hot?", 2, "İki uygun soru: 2 puan.", "Bir soru: 1 puan.", "Yok: 0 puan."),
   p("c", "Answer one of your questions as Bora.", "I put flour, water, yeast and salt in the dough.", 2, "Mantıklı yanıt: 2 puan.", "Eksik: 1 puan.", "Yok: 0 puan.")],
  "Röportajda süreç bilgisi alışverişi.", beceri="röportaj")

O("zor", "resim", "Yusuf and his mum are making cookies. Look at the picture and write a short dialogue (4 lines).",
  [p("a", "Yusuf asks about the ingredients; Mum answers.", "Y: What do we need? M: Flour, butter, sugar and an egg.", 2, "Uygun soru + yanıt: 2 puan.", "Yalnız biri: 1 puan.", "Yok: 0 puan."),
   p("b", "Yusuf asks about the baking time; Mum answers.", "Y: How long do we bake them? M: For fifteen minutes.", 2, "Uygun soru + yanıt: 2 puan.", "Yalnız biri: 1 puan.", "Yok: 0 puan."),
   p("c", "Use at least ONE sequence word (first, then, after that).", "First, mix the butter and sugar.", 1, "Doğru kullanım: 1 puan.", "—", "Yok: 0 puan.")],
  "Görselden süreç diyalogu yazma.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("yusuf", "yan_duz", 0.3, 0.9), ("anne", "yan_gosteren", 0.72, 0.9, True)])),
  cizim="Mutfakta Yusuf ve annesi.", beceri="diyalog yazma")

O("zor", "metin", "Two friends disagree.\nSelin: \"Frozen food is great! It's quick and easy to cook.\"\nOzan: \"I prefer fresh food. Cooking from fresh ingredients is healthier.\"",
  [p("a", "What is Selin's idea and her reason?", "Frozen food is great because it's quick and easy.", 2, "Görüş + gerekçe: 2 puan.", "Yalnız biri: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write your own idea and give a reason. Start with 'I agree with… because…'.", "I agree with Ozan because fresh food has more vitamins.", 2, "Görüş + gerekçe: 2 puan.", "Gerekçesiz: 1 puan.", "Yok: 0 puan."),
   p("c", "Ask Ozan ONE question about how he cooks fresh food.", "How do you cook fresh vegetables?", 1, "Uygun soru: 1 puan.", "—", "Yok: 0 puan.")],
  "Fikir alışverişi.", beceri="fikir paylaşma")
