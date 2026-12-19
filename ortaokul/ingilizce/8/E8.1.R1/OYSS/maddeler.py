# E8.1.R1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
O("kolay", "resim", "Read the text and look at the picture.\n\"Can hurt his arm in a basketball game last Friday. Now he can't carry heavy things. Every morning, his friend Emre waits for him at the bus stop and carries Can's school bag to school. Can says, 'Emre is a true friend.'\"",
  [p("a", "What happened to Can?", "He hurt his arm (in a basketball game).", 2,
     "Doğru bilgi tam cümleyle: 2 puan.", "Doğru bilgi, eksik ifade (arm): 1 puan.", "Yanlış: 0 puan."),
   p("b", "How does Emre help Can? Write one sentence.", "He carries Can's school bag to school.", 2,
     "Doğru yardım cümlesi: 2 puan.", "Anlaşılır ama eksik/hatalı: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Why does Can think Emre is a true friend? Write your answer with 'because'.", "Because Emre helps him every day when he needs help.", 2,
     "'because' + metne dayalı gerekçe: 2 puan.", "Gerekçe var, 'because' yok: 1 puan.", "Gerekçe yok: 0 puan.")],
  "Metinden ayrıntı + gerekçe çıkarma.",
  g=lambda n: U.gorsel(n, "ING8_E81R_G11"), cizim="Okul bahçesinde iki çantayla yürüyen Emre ve Can.", beceri="metinden bilgi")

O("orta", "resim", "Read the messages between Elif and Defne.",
  [p("a", "Why can't Defne come to the cinema?", "Because she has to look after her little brother.", 2,
     "Doğru gerekçe: 2 puan.", "Kısmen doğru (brother): 1 puan.", "Yanlış: 0 puan."),
   p("b", "What does Elif decide to do? Write one sentence.", "She decides to go to Defne's house with a film.", 2,
     "Doğru karar cümlesi: 2 puan.", "Kısmen doğru: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Write ONE word to describe Elif as a friend and explain it.", "Kind / helpful, because she goes to Defne's house so they can be together.", 3,
     "Uygun sıfat + metne dayalı açıklama: 3 puan.", "Yalnız sıfat: 1 puan; açıklama zayıf: 2 puan.", "İlgisiz: 0 puan.")],
  "Mesajlardan gerekçe ve karar bulma; karakter yorumu.",
  g=lambda n: U.sohbet_genis(n, "elif", "defne", [("sol", "Let's go to the cinema tonight!"), ("sag", "Sorry, I can't. I have to look after my little brother."),
                                                 ("sol", "No problem! I'll bring a film to your house. We can watch it together."), ("sag", "Really? You're the best!")]),
  cizim="Elif–Defne mesajlaşması.", beceri="mesajdan çıkarım")

O("orta", "resim", "A class answered the question \"How many close friends do you have?\" Look at the graph.",
  [p("a", "How many students have three close friends?", "7 students.", 2, "Doğru sayı: 2 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Write a sentence comparing the students with one close friend and with two close friends.", "More students have two close friends than one close friend.", 3,
     "Grafiğe uygun karşılaştırma cümlesi: 3 puan.", "Doğru bilgi, yapı hatalı: 2 puan; yalnız sayılar: 1 puan.", "Grafikle çelişen: 0 puan.")],
  "Grafik okuma + karşılaştırma cümlesi.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [4, 9, 7, 3], ["can_on_duz", "elif_on_duz", "emre_on_duz", "defne_on_duz"], 10, 10, adlar=["one", "two", "three", "four+"]),
  cizim="Yakın arkadaş sayısı sütun grafiği.", beceri="grafikten yazma")

O("zor", "metin", "Read Kerem's blog post.\n\"I moved to a new school this year. At first, I didn't know anyone. I was quiet and I ate my lunch alone. One day, Ali saw me drawing in my notebook. He said, 'Wow, you are a great artist! Can you help me with my poster for the science fair?' We worked on the poster together for a week. Now we are best friends, and we are planning to start an art club.\"",
  [p("a", "How did Kerem feel at first? Find TWO pieces of evidence in the text.", "Lonely / shy. He didn't know anyone. He ate his lunch alone.", 3,
     "Duygu + iki kanıt: 3 puan.", "Duygu + bir kanıt: 2 puan; yalnız duygu: 1 puan.", "İlgisiz: 0 puan."),
   p("b", "How did Kerem and Ali become friends? Write 1–2 sentences.", "Ali asked Kerem to help him with his poster, and they worked on it together.", 3,
     "Olayı doğru ve sıralı anlatma: 3 puan.", "Eksik ama doğru: 2 puan; tek sözcük: 1 puan.", "Yanlış: 0 puan."),
   p("c", "What are they planning to do?", "They are planning to start an art club.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan.")],
  "Metinden kanıtla duygu çıkarma; olay sırası.", beceri="kanıta dayalı okuma")

O("zor", "metin", "Read the two texts.\nText A: \"A good friend always agrees with you and never says no.\"\nText B: \"A good friend tells you the truth, even when it is difficult.\"",
  [p("a", "Which text do you agree with? Give ONE reason.", "Text B, because an honest friend helps me become better.", 3,
     "Seçim + metinle ilişkili gerekçe: 3 puan.", "Seçim + zayıf gerekçe: 2 puan; yalnız seçim: 1 puan.", "Gerekçe ve seçim yok: 0 puan."),
   p("b", "Write ONE example from your own life that supports your idea.", "My friend told me my story had mistakes. I corrected them and got a good mark.", 3,
     "Fikri destekleyen anlaşılır örnek: 3 puan.", "Örnek var, bağlantı zayıf: 2 puan; tek sözcük: 1 puan.", "Örnek yok: 0 puan.")],
  "İki görüşü karşılaştırıp gerekçeli seçim; kişisel örnek.", beceri="görüş değerlendirme")
