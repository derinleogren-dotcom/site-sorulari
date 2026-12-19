# E8.4.W1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))
BOS = "______________"

O("kolay", "resim", "Look at the picture. Can is calling Elif. Write the missing lines.",
  [p("a", "Write Elif's answer to Can's question.", "Sorry, I can't. I have a piano lesson on Saturday.", 2, "Uygun ve tam yanıt: 2 puan.", "Anlaşılır ama eksik: 1 puan.", "Uygunsuz: 0 puan."),
   p("b", "Write TWO more lines to finish the conversation (one for Can, one for Elif).", "Can: What about Sunday? / Elif: Sunday is fine. See you then!", 3,
     "İki uygun satır + kapanış: 3 puan.", "Bir uygun satır: 1-2 puan.", "Yok: 0 puan.")],
  "Kısa konuşma tamamlama.",
  g=lambda n: U.sohbet_genis(n, "can", "elif", [("sol", "Hi Elif! Would you like to go skating on Saturday?"), ("sag", "......"), ("sol", "......"), ("sag", "......")]),
  cizim="Can–Elif mesajı; üç satır boş.", beceri="konuşma tamamlama")

O("orta", "metin", "Read the conversation. There are THREE mistakes.\nA: hello, can I speak to Mr. Er?\nB: Sorry, he not here now.\nA: Can I leave a message.\nB: Sure. Go ahead!",
  [p("a", "Find and correct the THREE mistakes.", "hello → Hello / he not → he isn't / message. → message?", 3,
     "Üç düzeltme: 3 puan.", "Her doğru düzeltme 1 puan.", "Yok: 0 puan."),
   p("b", "Rewrite the first line more politely.", "Hello, could I speak to Mr. Er, please?", 2, "Kibar ve doğru: 2 puan.", "Kibar ama hatalı: 1 puan.", "Yok: 0 puan.")],
  "Hata düzeltme.", beceri="yazım ve dilbilgisi")

O("orta", "resim", "Look at the role card. Write a short phone conversation.",
  [p("a", "Write the conversation in at least SIX lines. Follow the role card.",
     "Shop: Good morning, Book World. / Ece: Hello. Do you have the book 'Matilda'? / Shop: Yes, we do. / Ece: How much is it? / Shop: It's 120 liras. / Ece: When do you close today? / Shop: At 8 p.m. / Ece: Thank you. Bye!", 5,
     "Kartın üç sorusu + açılış/kapanış: 5 puan.", "Bir öğe eksik: 3-4 puan; iki öğe eksik: 1-2 puan.", "İlgisiz: 0 puan.")],
  "Rol kartıyla konuşma yazma.",
  g=lambda n: ilan(n, dict(bg="ap_kutuphane", nesneler=[("kitap_acik", 0.86, 0.92, 0.2)]), (0.1, 0.1, 0.65, 0.75),
                   "ROLE CARD - Ece\nYou call Book World.\nAsk:\n- if they have the book 'Matilda'\n- the price\n- the closing time today"),
  cizim="Ece'nin rol kartı.", beceri="konuşma yazma")

O("orta", "grafik", "Look at the graph. It shows how many messages Defne sent to her friends last week. Write a short conversation between Defne and her mother about it.",
  [p("a", "Write FOUR lines. Use the information in the graph.",
     "Mum: Who did you send the most messages to? / Defne: To Elif. I sent her 30 messages. / Mum: And Ali? / Defne: Only five.", 4,
     "Dört satır + iki doğru veri: 4 puan.", "Satır ya da veri eksik: 1-3 puan.", "İlgisiz: 0 puan."),
   p("b", "Write one line with 'more than'.", "I sent more messages to Elif than to Can.", 1, "Doğru yapı: 1 puan.", "—", "Yok: 0 puan.")],
  "Grafikten konuşma.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [30, 15, 5, 20], ["elif_on_duz", "can_on_duz", "ali_on_duz", "zeynep_on_duz"], 35, 7, adlar=["Elif", "Can", "Ali", "Zeynep"]),
  cizim="Defne'nin mesaj sayıları.", beceri="veriyle konuşma")

O("zor", "resim", "Look at the picture. Emre is calling Zeynep, but she is on the beach and it is very windy.",
  [p("a", "Write the conversation in at least FOUR lines. Include a problem and a solution.",
     "Emre: Hi Zeynep! Are you coming to the library? / Zeynep: Sorry? I can't hear you! It's very windy. / Emre: OK, I'll send you a message. / Zeynep: Great, thanks! Bye!", 4,
     "Sorun + çözüm + dört satır: 4 puan.", "Sorun ya da çözüm eksik: 2 puan.", "İlgisiz: 0 puan."),
   p("b", "Write one decision with 'will' from your conversation.", "I'll send you a message.", 1, "Doğru: 1 puan.", "—", "Yok: 0 puan.")],
  "Sorun-çözüm konuşması.",
  g=lambda n: arama(n, "emre", "zeynep", "ap_salon", "ap_sahil", None, None),
  cizim="Emre salonda, Zeynep sahilde.", beceri="konuşma yazma")
