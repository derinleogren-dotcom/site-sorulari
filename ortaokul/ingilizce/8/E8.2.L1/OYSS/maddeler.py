# E8.2.L1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Read the chat between Elif and Ali.",
  [p("a", "What does Ali do on Saturday mornings?", "He goes swimming.", 2, "Doğru etkinlik tam cümleyle: 2 puan.", "Doğru etkinlik, eksik cümle: 1 puan.", "Yanlış: 0 puan."),
   p("b", "How often does Ali visit his grandparents?", "Once a month / every month.", 2, "Doğru sıklık: 2 puan.", "Yakın ama eksik (month): 1 puan.", "Yanlış: 0 puan."),
   p("c", "Write ONE question to ask Ali about his free time.", "What do you do after school? / How often do you play football?", 2,
     "Doğru kurulmuş ilgili soru: 2 puan.", "İlgili ama yapı hatalı: 1 puan.", "İlgisiz: 0 puan.")],
  "Mesajlardan etkinlik ve sıklık bilgisi.",
  g=lambda n: U.sohbet_genis(n, "elif", "ali", [("sol", "What do you do at weekends, Ali?"), ("sag", "I go swimming every Saturday morning."),
                                               ("sol", "And on Sundays?"), ("sag", "I usually stay at home, but once a month I visit my grandparents.")]),
  cizim="Elif–Ali mesajları.", beceri="mesajdan bilgi")

O("orta", "resim", "Look at Defne's week.",
  [p("a", "Write TWO sentences about Defne's week. Use 'every', 'twice' or 'once'.", "She plays the guitar twice a week. She paints once a week.", 4,
     "İki doğru, sıklık ifadeli cümle: 4 puan.", "Bir doğru cümle: 2 puan; sıklık hatası: 1 puan düşülür.", "Tabloyla çelişen: 0 puan."),
   p("b", "Which day is Defne free?", "Sunday.", 1, "Doğru gün: 1 puan.", "—", "Yanlış: 0 puan.")],
  "Haftalık tablodan sıklık cümlesi.",
  g=lambda n: sahne(n, dict(takvim=(0.25, 0.25, 0.72, 0.45, 7, 1, {(0, 0): "gitar", (1, 0): "kamera", (2, 0): "boya_paleti", (3, 0): "gitar", (4, 0): "pizza", (5, 0): "kopek"}),
                            kisiler=[("defne", "on_gosteren", 0.12, 0.8)], bant=[(0.25, 0.25, 0.72, 0.07)]), ogeler=gunler(0.25, 0.25, 0.72, 0.07)),
  cizim="Defne'nin haftalık çizelgesi.", beceri="sıklık yazma")

O("orta", "metin", "Read what three teenagers say.\nKerem: \"I can't stand reading. I prefer playing basketball.\"\nZeynep: \"I'm fond of reading. I read every night before bed.\"\nYusuf: \"I don't mind reading, but I enjoy chess more.\"",
  [p("a", "Who likes reading the most? Give evidence.", "Zeynep. She is fond of reading and reads every night.", 2, "Ad + kanıt: 2 puan.", "Yalnız ad: 1 puan.", "Yanlış: 0 puan."),
   p("b", "What does Yusuf prefer?", "He prefers chess.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("c", "Write about yourself: What do you like and dislike? (2 sentences)", "I love playing volleyball. I hate cleaning my room.", 3,
     "Bir beğeni + bir beğenmeme, doğru yapı: 3 puan.", "Yalnız biri ya da yapı hataları: 1-2 puan.", "İlgisiz: 0 puan.")],
  "Beğeni ifadelerini derecelendirme ve kişisel yazma.", beceri="beğeni ifadeleri")

O("zor", "resim", "The graph shows how many hours a teenager spends on four activities in a week.",
  [p("a", "Which activity takes the most time? How many hours?", "Using the computer – 14 hours.", 2, "Etkinlik + saat: 2 puan.", "Yalnız biri: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write a sentence comparing reading and cycling.", "He spends more time cycling than reading.", 2, "Grafiğe uygun karşılaştırma: 2 puan.", "Doğru bilgi, yapı hatası: 1 puan.", "Çelişen: 0 puan."),
   p("c", "Give him ONE piece of advice about his free time.", "He should spend less time on the computer and read more.", 2, "Grafiğe dayalı uygun öneri: 2 puan.", "Genel öneri: 1 puan.", "Yok: 0 puan.")],
  "Grafikten çıkarım + öneri.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [8, 14, 3, 5], ["televizyon", "bilgisayar", "kitap_acik", "bisiklet"], 15, 15, adlar=["TV", "computer", "reading", "cycling"]),
  cizim="Haftalık saat sütun grafiği.", beceri="grafik + öneri")

O("zor", "metin", "Listen to (read) Selin's talk.\n\"On weekdays, I get up at 6:30 and go to school by bus. After school, I usually have a snack and do my homework. I go to my dance class on Tuesdays and Thursdays. On weekends, I sometimes go shopping with my friends, but I never go to bed early!\"",
  [p("a", "Write THREE things Selin does regularly.", "She gets up at 6:30. She goes to school by bus. She goes to dance class twice a week.", 3,
     "Üç doğru bilgi: 3 puan.", "Her doğru bilgi 1 puan.", "Yok: 0 puan."),
   p("b", "How often does Selin go to her dance class?", "Twice a week (on Tuesdays and Thursdays).", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("c", "Find TWO frequency adverbs in the text.", "usually, sometimes, never", 2, "İki doğru zarf: 2 puan.", "Bir zarf: 1 puan.", "Yok: 0 puan.")],
  "Rutin metninden bilgi ve sıklık zarfları.", beceri="rutin metni anlama")
