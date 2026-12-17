# E8.5.L2 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Listen to (read) Emre in the picture.",
  [p("a", "Find FOUR Internet words in Emre's words and write them.", "log in / password / download / website", 2, "Dört sözcük: 2 puan.", "İki-üç sözcük: 1 puan.", "Bir ya da hiç: 0 puan."),
   p("b", "Explain the meaning of 'download' in your own words.", "To copy something from the Internet to your computer.", 2, "Doğru açıklama: 2 puan.", "Kısmen: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Write the opposite of 'log in'.", "log out", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan.")],
  "İnternet sözcükleri.",
  g=lambda n: bilgisayarda(n, "emre", "ap_yatak_oda", "First I log in with my password. Then I download my homework from the school website."),
  cizim="Emre bilgisayar başında.", beceri="sözcük")

O("orta", "metin", "Match the words with the definitions.\nWords: upload, attachment, offline, search engine\n1. not connected to the Internet\n2. a file you send with an e-mail\n3. to send a file from your computer to the Internet\n4. a website that helps you find information",
  [p("a", "Write the correct word for each definition (1–4).", "1. offline / 2. attachment / 3. upload / 4. search engine", 4, "Dört doğru: 4 puan.", "Her doğru 1 puan.", "Hiç: 0 puan."),
   p("b", "Write ONE sentence with 'search engine'.", "I use a search engine to find information for my homework.", 1, "Doğru cümle: 1 puan.", "—", "Yok: 0 puan.")],
  "Tanım-sözcük eşleme.", beceri="sözcük")

O("orta", "grafik", "Listen to (read) the IT teacher and look at the graph.\n\"I asked you which Internet problem happens most often at home. A slow connection is the biggest problem. Forgetting passwords comes second.\"",
  [p("a", "Write the labels for bars I and II.", "I: slow connection / II: forgetting passwords", 2, "İki etiket: 2 puan.", "Bir etiket: 1 puan.", "Yok: 0 puan."),
   p("b", "Write what you can do when your connection is slow (ONE sentence).", "I can turn the modem off and on again.", 2, "Uygun öneri: 2 puan.", "Kısmen: 1 puan.", "Yok: 0 puan."),
   p("c", "Write the meaning of 'password'.", "a secret word you use to open your account", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan.")],
  "Grafik + sözcük.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [14, 9, 5, 2], ["bilgisayar"] * 4, 16, 8, adlar=["I ?", "II ?", "virus", "broken screen"]),
  cizim="İnternet sorunları; iki etiket boş.", beceri="sözcük + grafik")

O("zor", "resim", "Read the messages between Can and Defne.",
  [p("a", "Find THREE Internet phrases in the messages and explain them.", "offline: not connected / post: something you share online / comment: a short message under a post", 3,
     "Üç ifade + anlam: 3 puan.", "Her doğru 1 puan.", "Yok: 0 puan."),
   p("b", "Write Defne's answer to Can's last message.", "Sure! I'll look at it and write a comment now.", 2, "Uygun yanıt: 2 puan.", "Anlaşılır ama hatalı: 1 puan.", "Yok: 0 puan.")],
  "Mesajlarda sözcük.",
  g=lambda n: U.sohbet_genis(n, "can", "defne", [("sol", "Defne, were you offline yesterday?"), ("sag", "Yes, I was at my grandma's. Why?"), ("sol", "I shared a new post about our project. Can you leave a comment?"), ("sag", "......")]),
  cizim="Can–Defne mesajı; son satır boş.", beceri="sözcük")

O("orta", "resim", "Look at the pictures I–III. Each one is about an Internet word: video call, online shopping, e-book.",
  [p("a", "Match each word with a picture (I, II or III).", "I: e-book / II: video call / III: online shopping", 3, "Üç doğru: 3 puan.", "Her doğru 1 puan.", "Hiç: 0 puan."),
   p("b", "Write ONE sentence about how you use one of them.", "I make video calls to my cousin every weekend.", 2, "Uygun cümle: 2 puan.", "Hatalı ama anlaşılır: 1 puan.", "Yok: 0 puan.")],
  "Görsel-sözcük eşleme.",
  g=lambda n: adimlar(n, ["e_kitap", "kamera", "sepet"], adlar=("I", "II", "III")),
  cizim="I e-kitap, II kamera, III sepet.", beceri="eşleme")
