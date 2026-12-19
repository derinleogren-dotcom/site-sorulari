# E8.1.W1 · 5 OYSS maddesi (yazma; TAM / KISMİ / SIFIR).
O("orta", "belge", "Read Zeynep's invitation.",
  [p("a", "You can't go to the party. Write a short letter (4–6 sentences) to Zeynep. Thank her, apologize, give a reason, and add a good wish. Sign your letter.",
     "Dear Zeynep, Thank you for inviting me to your pool party. I'm really sorry, but I can't come because I'm going to my cousin's wedding on Saturday. I hope you have a great time! Love, …", 8,
     "Selamlama, teşekkür, özür, gerekçe, iyi dilek ve imza tam; dil anlaşılır: 8 puan.",
     "Her eksik öğe için 1 puan düşülür; anlamı bozmayan dil hataları için en çok 1 puan düşülür (en az 2 puan).", "Ret mektubu değil ya da ilgisiz: 0 puan.")],
  "Davet mektubuna yanıt: özür + gerekçe + iyi dilek.",
  belge=dict(baslik="POOL PARTY!", satirlar=["Come and swim with me!", "Saturday, 1 p.m. – Aqua Club", "Please reply by Thursday. – Zeynep"]), beceri="özür mektubu yazma")

O("kolay", "resim", "Look at the pictures. Each friend can't come to Defne's party for a different reason.",
  [p("a", "Write a sentence for picture I. Use 'because'.", "I can't come because I'm going on a trip with my family by plane.", 2,
     "Resme uygun gerekçe + because: 2 puan.", "Gerekçe doğru, because yok: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write a sentence for picture III. Use 'have to'.", "I can't come because I have to study for my exam.", 2,
     "Resme uygun + have to: 2 puan.", "Gerekçe doğru, yapı eksik: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Write a sentence for picture IV.", "Sorry, I can't come. I have a football tournament.", 2,
     "Resme uygun gerekçe: 2 puan.", "Kısmen (football): 1 puan.", "Yanlış: 0 puan.")],
  "Resimden gerekçe cümlesi yazma.",
  g=lambda n: U.gorsel(n, "ING8_E81W_G02", [bant(2, 2, 0.1, ["I", "II", "III", "IV"])]), cizim="4 panel gerekçe.", beceri="gerekçe cümlesi")

O("orta", "resim", "Read Can's short message to Elif. It has some problems.",
  [p("a", "What is missing in Can's message? Write TWO things.", "An apology and a reason (also a greeting/good wish).", 2,
     "İki doğru eksik: 2 puan.", "Bir doğru eksik: 1 puan.", "Yok: 0 puan."),
   p("b", "Rewrite the message. Make it polite and complete.", "Hi Elif! Thanks for the invitation. I'm sorry, but I can't come because I have a piano exam. Have a great party! Can", 4,
     "Teşekkür + özür + gerekçe + iyi dilek: 4 puan.", "Her eksik öğe için 1 puan düşülür.", "Kibar değil ya da ilgisiz: 0 puan.")],
  "Eksik mesajı düzeltme.",
  g=lambda n: U.sohbet_genis(n, "elif", "can", [("sol", "Hi Can! Will you come to my party on Sunday?"), ("sag", "No. Bye.")]),
  cizim="Elif–Can kısa mesaj.", beceri="mesajı geliştirme")

O("zor", "metin", "Ece's letter is mixed up.\n(1) I hope you have a great birthday! (2) Dear Kerem, (3) I'm sorry, but I can't come to your party. (4) Love, Ece (5) My family is moving to a new flat that day.",
  [p("a", "Write the numbers in the correct order.", "2 – 3 – 5 – 1 – 4", 2, "Tam doğru sıra: 2 puan.", "Bir yer değiştirme hatası: 1 puan.", "Diğer: 0 puan."),
   p("b", "Add ONE sentence to make the letter better. Say where to put it.", "After (2): Thank you for inviting me. / Before (4): I'll give you your present at school.", 2,
     "Uygun cümle + doğru yer: 2 puan.", "Uygun cümle, yer yok: 1 puan.", "İlgisiz: 0 puan.")],
  "Mektup bölümlerinin sırası ve geliştirme.", beceri="mektup düzeni")

O("zor", "resim", "Look at Can's plan for next week (guitar = guitar lesson, book = book club, cake = Defne's party, plane = family trip, ball = football match). Elif invites him to a picnic on Saturday.",
  [p("a", "Write Can's reply to Elif in 3–4 sentences. Use information from the plan.", "Hi Elif, thanks for inviting me. I'm sorry, but I can't come on Saturday because I'm going on a trip with my family. Have fun! Can", 5,
     "Teşekkür/özür + plana uygun gerekçe + iyi dilek: 5 puan.", "Gerekçe plana uymuyor: en çok 3 puan; öğe eksikleri için 1'er puan düşülür.", "Kabul eder ya da ilgisiz: 0 puan."),
   p("b", "Suggest another day for the picnic. Explain why.", "How about Wednesday? I'm free then.", 2, "Boş gün + açıklama: 2 puan.", "Yalnız gün: 1 puan.", "Dolu gün: 0 puan.")],
  "Plana dayalı gerekçe ve alternatif öneri.",
  g=lambda n: U.gorsel(n, "ING8_E81W_G07", [kutu(0.04 + i * 0.1314, 0.25, 0.1314, 0.08, g, kalin=True, maks=28) for i, g in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])]),
  cizim="Haftalık plan.", beceri="plandan yanıt yazma")
