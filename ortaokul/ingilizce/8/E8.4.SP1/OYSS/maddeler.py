# E8.4.SP1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))
BOS = "______________"

O("kolay", "resim", "Look at the picture. Ali calls Defne. Defne decides to help him at that moment.",
  [p("a", "Write Defne's answer in the empty box. Use 'will'.", "Don't worry! I'll lend you my umbrella.", 2,
     "Uygun karar + will: 2 puan.", "Karar uygun, will yok: 1 puan.", "Uygunsuz: 0 puan."),
   p("b", "Explain why we use 'will' and not 'going to' here.", "Because Defne decides at the moment of speaking; she didn't plan it before.", 2,
     "Anlık karar açıklaması: 2 puan.", "Kısmen: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Write Ali's answer.", "Thank you so much!", 1, "Uygun yanıt: 1 puan.", "—", "Yok: 0 puan.")],
  "Anlık karar: will.",
  g=lambda n: arama(n, "ali", "defne", "ap_okul_bahce", "ap_sinif", "It's raining a lot, and I don't have an umbrella!", BOS),
  cizim="Ali okul bahçesinde, Defne sınıfta.", beceri="anlık karar yazma")

O("orta", "metin", "Write a decision with 'I'll' for each situation.\n1. Your friend: \"I'm hungry.\"\n2. Your mum: \"The phone is ringing, but my hands are wet.\"\n3. Your teacher: \"It's dark in the classroom.\"",
  [p("a", "Write THREE responses.", "1. I'll make you a sandwich. / 2. I'll answer it. / 3. I'll turn on the lights.", 3,
     "Üç uygun yanıt: 3 puan.", "Her uygun yanıt 1 puan.", "Yok: 0 puan."),
   p("b", "Write ONE plan you made before (use 'going to') for next weekend.", "I'm going to visit my grandparents next weekend.", 2,
     "Doğru going to cümlesi: 2 puan.", "Yapı hatalı: 1 puan.", "Yok: 0 puan.")],
  "will / going to ayrımı.", beceri="anlık karar")

O("orta", "grafik", "The graph shows the weather forecast for the weekend picnic days. You and your friend are deciding on the phone.",
  [p("a", "Write which day you will choose for the picnic and why. Use 'will'.", "We'll have the picnic on Saturday, because it will be sunny and warm (25°C).", 3,
     "Gün + gerekçe + will: 3 puan.", "Gün doğru, gerekçe eksik: 2 puan; yalnız gün: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write what you will take with you.", "I'll take sandwiches and a ball.", 2, "Uygun karar cümlesi: 2 puan.", "Anlaşılır ama hatalı: 1 puan.", "Yok: 0 puan.")],
  "Grafikten anlık karar.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [25, 12, 15], ["gunes_disk", "yagmur_bulutu", "bulut"], 30, 6, adlar=["Sat 25°C", "Sun 12°C", "Mon 15°C"]),
  cizim="Hafta sonu sıcaklık tahmini.", beceri="grafikten karar")

O("zor", "resim", "Look at the menu. You are at the café with 100 liras. You want to eat something AND drink something.",
  [p("a", "Write what you say to the waiter. Use 'I'll have…'.", "I'll have a sandwich and an orange juice, please.", 3,
     "İki ürün + toplam ≤100 + I'll have: 3 puan.", "Bütçe aşılmış ya da tek ürün: 1-2 puan.", "Yok: 0 puan."),
   p("b", "Calculate how much you will pay and write it.", "I'll pay 80 liras (50 + 30).", 2, "Doğru toplam: 2 puan.", "İşlem hatası: 1 puan.", "Yok: 0 puan.")],
  "Menüye göre karar.",
  g=lambda n: ilan(n, dict(bg="ap_mutfak", nesneler=[("sandvic", 0.85, 0.9, 0.2)]), (0.08, 0.1, 0.62, 0.78),
                   "CAFÉ MENU\nPizza ......... 90 TL\nSandwich ...... 50 TL\nSoup .......... 40 TL\nOrange juice .. 30 TL\nTea ........... 20 TL"),
  cizim="Kafe menüsü.", beceri="bilgiye dayalı karar")

O("orta", "resim", "Look at the picture. Elif and Can planned to go to the park, but the park is closed today.",
  [p("a", "Write a short phone conversation (FOUR lines). They make a new decision.",
     "Elif: Can, the park is closed today! / Can: Oh no! What shall we do? / Elif: I know! We'll go to the library. / Can: Good idea. I'll meet you there at three.", 4,
     "Dört uygun satır + will kararı: 4 puan.", "Her uygun satır 1 puan.", "İlgisiz: 0 puan."),
   p("b", "Underline the decisions in your conversation.", "We'll go to the library. / I'll meet you there.", 1, "Doğru işaretleme: 1 puan.", "—", "Yok: 0 puan.")],
  "Yeni karar konuşması.",
  g=lambda n: ilan(n, dict(bg="ap_park"), (0.2, 0.15, 0.6, 0.4), "PARK CLOSED TODAY"),
  cizim="Parkta 'kapalı' tabelası.", beceri="diyalog yazma")
