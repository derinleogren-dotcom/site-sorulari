# E8.1.R2 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
O("kolay", "belge", "Read the invitation card.",
  [p("a", "What is the party for?", "It is a graduation party (for Kerem).", 2, "Doğru tür: 2 puan.", "Kısmen (party): 1 puan.", "Yanlış: 0 puan."),
   p("b", "Where and when is the party? Write one sentence.", "It is at the Sun Café on Friday, 18 June, at 6 p.m.", 3,
     "Yer + gün + saat doğru: 3 puan.", "İkisi doğru: 2 puan; biri doğru: 1 puan.", "Hiçbiri: 0 puan."),
   p("c", "What should guests do if they can't come?", "They should send a message to Kerem by Tuesday.", 2,
     "Doğru eylem + tarih: 2 puan.", "Yalnız biri: 1 puan.", "Yanlış: 0 puan.")],
  "Davetiyeden tür, yer-zaman ve LCV bilgisi.",
  belge=dict(baslik="YOU'RE INVITED!", satirlar=["Kerem has finished middle school!", "Come to his graduation party.", "Place: Sun Café, 15 Deniz Street",
                                                  "Day and time: Friday, 18 June, 6 p.m.", "Can't come? Please send a message to Kerem by Tuesday."]), beceri="davetiye okuma")

O("orta", "resim", "Read the messages between Emre and Elif.",
  [p("a", "What is Emre inviting Elif to?", "A basketball match / the school basketball final.", 2, "Doğru etkinlik: 2 puan.", "Kısmen (match): 1 puan.", "Yanlış: 0 puan."),
   p("b", "What problem does Elif have? Write one sentence.", "She has a piano lesson at 4 p.m.", 2, "Doğru sorun cümlesi: 2 puan.", "Kısmen: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Can Elif watch the whole match? Explain with information from the messages.", "No. The match starts at 3 and ends at 5, but her lesson starts at 4. She can watch only the first hour.", 3,
     "Doğru yanıt + iki saat bilgisiyle açıklama: 3 puan.", "Doğru yanıt + tek bilgi: 2 puan; yalnız 'No': 1 puan.", "Yanlış: 0 puan.")],
  "Mesajlardaki saatleri karşılaştırarak çıkarım.",
  g=lambda n: U.sohbet_genis(n, "emre", "elif", [("sol", "Hi Elif! Our school team is in the basketball final on Saturday. Do you want to come and watch?"),
                                                ("sag", "I'd love to! What time is it?"), ("sol", "It starts at 3 p.m. and finishes at 5 p.m."),
                                                ("sag", "Oh no, my piano lesson starts at 4 p.m.")]),
  cizim="Emre–Elif mesajları.", beceri="mesajdan çıkarım")

O("orta", "resim", "Defne invited 20 classmates to her party. The graph shows their answers.",
  [p("a", "How many classmates are coming?", "12 classmates.", 1, "Doğru sayı: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "How many classmates haven't answered yet?", "3 classmates.", 1, "Doğru sayı: 1 puan.", "—", "Yanlış: 0 puan."),
   p("c", "Write a short message from Defne to the classmates who haven't answered.", "Hi! Can you come to my party on Saturday? Please let me know by Thursday.", 3,
     "Hatırlatma + yanıt isteği, anlaşılır: 3 puan.", "Eksik ama anlaşılır: 2 puan; tek sözcük: 1 puan.", "İlgisiz: 0 puan.")],
  "Grafik okuma + yanıt hatırlatma mesajı.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [12, 5, 3], ["hediye_kutusu", "mektup", "davetiye_bos"], 15, 15, adlar=["Yes", "No", "No answer"]),
  cizim="Davet yanıtları sütun grafiği.", beceri="grafik + yazma")

O("zor", "resim", "Read Can's e-mail to his friends.",
  [p("a", "Why is Can organizing this event?", "Because Ali is moving to another city / to say goodbye to Ali.", 2, "Doğru neden: 2 puan.", "Kısmen: 1 puan.", "Yanlış: 0 puan."),
   p("b", "What must the guests NOT do? Why?", "They must not tell Ali, because it is a surprise.", 3, "Yasak + neden: 3 puan.", "Yalnız yasak: 2 puan; ilgisiz neden: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Write TWO things the guests should bring.", "A photo with Ali and some food/drinks.", 2, "İki doğru öğe: 2 puan.", "Bir öğe: 1 puan.", "Yok: 0 puan.")],
  "E-postadan amaç, yasak ve istenenler.",
  g=lambda n: U.sohbet_genis(n, "can", "kerem", [("sol", "Hi everyone! Ali is moving to Bursa next week. Let's have a surprise goodbye party for him!"),
                                                ("sol", "Saturday, 2 p.m., in the park near the school."),
                                                ("sol", "Please bring a photo of you with Ali and some food or drinks."), ("sol", "Don't tell Ali – it's a surprise!"),
                                                ("sag", "Great idea! I'll be there.")]),
  cizim="Can'ın grup mesajı.", beceri="davet mesajı okuma")

O("zor", "metin", "Read the two invitations.\nA: \"Science Club Trip – Planetarium, Saturday 10 a.m.–1 p.m. Cost: 40 TL. Bring a notebook.\"\nB: \"Elif's Birthday Lunch – Saturday 12:30 p.m., Pizza House. No presents, please!\"",
  [p("a", "Can a student go to both events? Explain.", "No, because the trip finishes at 1 p.m. but the lunch starts at 12:30.", 3,
     "Doğru yanıt + saat karşılaştırması: 3 puan.", "Doğru yanıt, eksik açıklama: 2 puan; yalnız 'No': 1 puan.", "Yanlış: 0 puan."),
   p("b", "Choose one invitation and write a short reply to accept it.", "Dear Elif, thank you for the invitation. I'd love to come to your birthday lunch!", 3,
     "Uygun hitap + teşekkür + kabul: 3 puan.", "İki öğe: 2 puan; yalnız 'Yes': 1 puan.", "Ret ya da ilgisiz: 0 puan.")],
  "İki davetin saatlerini karşılaştırma; kabul yanıtı.", beceri="iki daveti karşılaştırma")
