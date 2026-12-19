# E8.3.W1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

import sys as _s, os as _o; _s.path.insert(0, _o.path.join(BURA, "..", "..", "_onarim")); import onar8 as O8   # denetim ing78 onarımı
O("kolay", "resim", "Look at the steps for making menemen.",
  [p("a", "Write the process in FOUR sentences. Use 'first', 'then', 'after that' and 'finally'.",
     "First, chop the peppers and tomatoes. Then, fry the peppers in oil. After that, add the tomatoes. Finally, break the eggs and stir.", 4,
     "Dört doğru adım + bağlaçlar: 4 puan.", "Her doğru adım 1 puan; bağlaç eksikse yarım puan düşülür.", "İlgisiz: 0 puan."),
   p("b", "Add ONE sentence about how to serve it.", "Serve it hot with fresh bread.", 1, "Uygun cümle: 1 puan.", "—", "Yok: 0 puan.")],
  "Görsel adımlardan bağlaçlı süreç yazma.",
  g=lambda n: O8.adim_menemen(U.GD, n),
  cizim="Menemen adımları.", beceri="süreç yazma")

O("orta", "metin", "Ali wrote this text, but he didn't use any linkers:\n\"Wash the rice. Fry it in butter. Add hot water and salt. Cook it for fifteen minutes. Wait for five minutes before you serve it.\"",
  [p("a", "Rewrite the text with at least FOUR linkers.", "First, wash the rice. Then, fry it in butter. After that, add hot water and salt. Next, cook it for fifteen minutes. Finally, wait for five minutes before you serve it.", 4,
     "Dört bağlaç doğru yerde: 4 puan.", "Her doğru bağlaç 1 puan.", "Bağlaçsız: 0 puan."),
   p("b", "Write a title for the text.", "How to Cook Rice", 1, "Uygun başlık: 1 puan.", "—", "Yok: 0 puan.")],
  "Bağlaç ekleyerek yeniden yazma.", beceri="bağlaç kullanımı")

O("orta", "resim", "Look at pictures I–III. They show how bread gets to our table.",
  [p("a", "Write ONE sentence for each picture. Use the passive (is/are + V3) and linkers.", "First, wheat is grown in the fields. Then, it is made into flour in a mill. Finally, bread is baked in the oven.", 3,
     "Üç doğru edilgen cümle + bağlaç: 3 puan.", "Her doğru cümle 1 puan.", "Yok: 0 puan."),
   p("b", "Join two of your sentences with 'and' or 'after'.", "After the flour is made, bread is baked.", 2, "Doğru birleştirme: 2 puan.", "Yapı hatalı: 1 puan.", "Yok: 0 puan.")],
  "Edilgen + bağlaçla süreç.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(bg="ap_tarla", kisiler=[("ciftci", "yan_duz", 0.3, 0.9)], nesneler=[("bugday_tarla", 0.65, 0.85, 0.45)]), dict(bg="ap_koy", nesneler=[("un_fabrikasi", 0.5, 0.85, 0.6)]),
      dict(bg="ap_mutfak", nesneler=[("ekmek", 0.5, 0.75, 0.3)])]), 1800, 700,
      ogeler=[bant(3, 1, 0.14, ["I", "II", "III"])]),
  cizim="I tarla ve çiftçi, II değirmen, III ekmek.", beceri="edilgen süreç")

O("zor", "resim", "Read the notice. Write a short text for the school website explaining how to join.",
  [p("a", "Write at least FOUR steps with linkers.", "First, fill in the form in the library. Then, give it to Ms Aydın. After that, bring an apron on Wednesday. Finally, come to the kitchen at 3 p.m.", 4,
     "Dört adım + bağlaç, duyuruyla tutarlı: 4 puan.", "Her doğru adım 1 puan.", "İlgisiz: 0 puan."),
   p("b", "Add ONE sentence to encourage students to join.", "Don't miss this fun workshop!", 1, "Uygun cümle: 1 puan.", "—", "Yok: 0 puan.")],
  "Duyurudan süreç metni yazma.",
  g=lambda n: ilan(n, dict(bg="ap_sinif", nesneler=[("kek", 0.85, 0.88, 0.12)]), (0.18, 0.06, 0.64, 0.46),
                   "BAKING CLUB. Fill in the form in the library. Give it to Ms Aydın. Bring an apron on Wednesday. We meet in the school kitchen at 3 p.m."),
  cizim="Sınıfta pastacılık kulübü duyurusu.", beceri="süreç metni")

O("zor", "metin", "Choose ONE: (a) how to make your favourite sandwich, (b) how to plant a flower, (c) how to wash your hands properly.",
  [p("a", "Write a short paragraph (at least 5 sentences). Use at least FOUR different linkers (first, then, next, after that, finally, before, when).",
     "To plant a flower, first fill a pot with soil. Then, make a small hole. After that, put the seed in it. Next, water it. Finally, put the pot in a sunny place.", 6,
     "Konu girişi + 5 mantıklı adım + 4 bağlaç: 6 puan.", "Eksik adım ya da bağlaç başına 1 puan düşülür.", "İlgisiz ya da tek cümle: 0 puan.")],
  "Özgün süreç yazma.", beceri="özgün süreç paragrafı")
