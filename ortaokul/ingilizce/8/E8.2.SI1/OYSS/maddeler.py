# E8.2.SI1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Kerem meets Zeynep at the bus stop. Complete their dialogue.",
  [p("a", "Write Zeynep's answer to Kerem's first question.", "I usually play volleyball. / I go to volleyball practice.", 2, "Uygun, geniş zamanlı yanıt: 2 puan.", "Uygun anlam, yapı hatası: 1 puan.", "İlgisiz: 0 puan."),
   p("b", "Write Kerem's second question. Use 'How often'.", "How often do you play volleyball?", 2, "Doğru 'How often' sorusu: 2 puan.", "Soru var, yapı hatası: 1 puan.", "Yok: 0 puan."),
   p("c", "Write Zeynep's answer to the second question.", "Three times a week. / Every Monday and Friday.", 1, "Sıklık bildiren yanıt: 1 puan.", "—", "Yanlış: 0 puan.")],
  "Karşılıklı konuşmada etkinlik ve sıklık sorup yanıtlama.",
  g=lambda n: U.sohbet_genis(n, "kerem", "zeynep", [("sol", "Hi Zeynep! What do you usually do after school?"), ("sag", "(a) ......"), ("sol", "(b) ......"), ("sag", "(c) ......")]),
  cizim="Kerem–Zeynep boş balonlu sohbet.", beceri="soru-yanıt kurma")

O("orta", "resim", "Look at the table. It shows what what Kerem, Defne and Yusuf do at weekends (rows from top: Kerem, Defne, Yusuf; ✓ = yes, ✗ = no).",
  [p("a", "Write ONE thing that all three friends do.", "They all play the guitar.", 1, "Doğru ortak etkinlik: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Ask Kerem a question about his weekend and write his answer from the table.", "Do you paint at weekends? – No, I don't.", 2, "Doğru soru + tabloya uygun yanıt: 2 puan.", "Yalnız biri doğru: 1 puan.", "Yok: 0 puan."),
   p("c", "Write TWO sentences comparing Defne and Yusuf.", "Defne paints, but Yusuf doesn't. Yusuf reads books, but Defne doesn't.", 2, "İki doğru karşılaştırma: 2 puan.", "Bir doğru cümle: 1 puan.", "Tabloyla çelişen: 0 puan.")],
  "Tablodan ortak/farklı etkinlik.",
  g=lambda n: tablo(n, ["kerem", "defne", "yusuf"], ["gitar", "kitap_acik", "boya_paleti", "bisiklet"], [["tik", "tik", "carpi", "carpi"], ["tik", "carpi", "tik", "tik"], ["tik", "tik", "carpi", "tik"]]),
  cizim="3 kişi × 4 etkinlik tablosu.", beceri="tablodan konuşma")

O("orta", "resim", "A class asked 30 students: \"How often do you play computer games?\"",
  [p("a", "How many students play computer games every day?", "12 students.", 1, "Doğru sayı: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Write TWO sentences about the results. Use frequency words.", "Twelve students play every day. Three students never play.", 2, "İki doğru cümle: 2 puan.", "Bir doğru cümle: 1 puan.", "Grafikle çelişen: 0 puan."),
   p("c", "Answer the survey question about yourself in a full sentence.", "I play computer games twice a week.", 2, "Tam cümle, sıklık ifadeli: 2 puan.", "Eksik cümle: 1 puan.", "İlgisiz: 0 puan.")],
  "Anket grafiğinden sıklık cümlesi.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [12, 9, 6, 3], ["bilgisayar"] * 4, 13, 13, adlar=["every day", "at weekends", "once a week", "never"]),
  cizim="Anket sütun grafiği.", beceri="grafik yorumlama")

O("zor", "metin", "Read Ali's message to his new pen friend.\n\"Hi! I'm Ali. I'm 14. On weekdays I go to school, and after school I go to the gym twice a week. I hardly ever watch TV. At weekends I often visit my cousins and we play football together. What about you?\"",
  [p("a", "What does Ali do twice a week?", "He goes to the gym.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Write TWO questions you can ask Ali about his routine.", "How often do you play football? / What time do you go to bed?", 2, "İki doğru soru: 2 puan.", "Bir doğru soru: 1 puan.", "Yok: 0 puan."),
   p("c", "Reply to Ali. Write THREE sentences about your regular activities.", "I usually read books after school. I go swimming on Sundays. I never get up late.", 3,
     "Üç doğru, sıklık ifadeli cümle: 3 puan.", "Her doğru cümle 1 puan.", "İlgisiz: 0 puan.")],
  "Mektup arkadaşına rutin anlatma.", beceri="rutin hakkında etkileşim")

O("zor", "resim", "Look at Defne's Saturday. A reporter wants to interview her.",
  [p("a", "Write TWO questions the reporter can ask Defne.", "What do you do on Saturday mornings? / What time do you go to bed?", 2, "İki uygun soru: 2 puan.", "Bir uygun soru: 1 puan.", "Yok: 0 puan."),
   p("b", "Write Defne's answers to your questions using the pictures.", "I go jogging in the morning. I go to bed at 10.", 2, "Görsele uygun iki yanıt: 2 puan.", "Bir yanıt: 1 puan.", "Çelişen: 0 puan."),
   p("c", "Do you do the same things on Saturdays? Write ONE sentence.", "No, I don't. I usually sleep late on Saturdays.", 1, "Uygun kişisel yanıt: 1 puan.", "—", "Yok: 0 puan.")],
  "Görsel rutin üzerinden röportaj.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(bg="ap_park", kisiler=[("defne", "yan_kosan", 0.5, 0.9)], nesneler=[("saat_8", 0.85, 0.25, 0.2, "merkez")]),
      dict(bg="ap_kutuphane", kisiler=[("defne", "yan_oturan", 0.5, 0.9)], nesneler=[("saat_2", 0.85, 0.25, 0.2, "merkez")]),
      dict(bg="ap_yatak_oda", kisiler=[("defne", "yan_uyuyan", 0.5, 0.8)], nesneler=[("saat_10", 0.85, 0.25, 0.2, "merkez")])]), 1800, 700,
      ogeler=[bant(3, 1, 0.14, ["morning", "afternoon", "night"])]),
  cizim="Defne'nin cumartesi rutini, 3 panel.", beceri="röportaj kurma")
