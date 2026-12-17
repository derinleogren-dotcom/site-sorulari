# E8.1.SP1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
O("kolay", "resim", "Elif is late for the English club. The teacher sends her a message. Look at the chat.",
  [p("a", "Write message (1). Apologize and explain why you are late.", "I'm sorry, I'm late because I missed the bus.", 3,
     "Özür + 'because' ile anlamlı gerekçe: 3 puan.", "Özür ya da gerekçeden biri: 1 puan; ikisi var, yapı hatalı: 2 puan.", "Özür ve gerekçe yok: 0 puan."),
   p("b", "Write message (2). Tell the teacher when you will arrive.", "I'll be there in ten minutes.", 2,
     "Zaman bildiren doğru cümle: 2 puan.", "Zaman var, cümle eksik (ten minutes): 1 puan.", "Zaman bilgisi yok: 0 puan.")],
  "Özür + gerekçe + bilgi verme.",
  g=lambda n: U.sohbet_genis(n, "elif", "ogrt_k", [("sag", "Elif, the club started at 3 p.m. Where are you?"), ("sol", "(1) ......"),
                                                                          ("sag", "OK. When will you arrive?"), ("sol", "(2) ......")]),
  cizim="Elif ile öğretmenin mesaj ekranı; Elif'in iki mesajı boş.", beceri="özür ve gerekçe yazma")

O("orta", "resim", "Elif's class answered a survey: \"Why do you sometimes say no to invitations?\" Look at the graph.",
  [p("a", "What is the most common reason? How many students gave it?", "Homework. 9 students.", 2,
     "Doğru neden + doğru sayı: 2 puan.", "Yalnız biri doğru: 1 puan.", "İkisi de yanlış: 0 puan."),
   p("b", "Write a sentence with 'because' about the reason that 3 students gave.", "Three students say no because they visit their families.", 3,
     "Grafiğe uygun, 'because' ile doğru cümle: 3 puan.", "Doğru bilgi, 'because' yok ya da yapı hatalı: 2 puan; yalnız neden adı: 1 puan.", "Grafikle çelişen: 0 puan.")],
  "Grafikteki çubuk = neden; 'because' ile açıklama.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [9, 3, 5, 2], ["kitap_acik", "nine_on_duz", "top_oyuncak", "doktor_on_duz"], 10, 10, adlar=["homework", "family", "sports", "illness"]),
  cizim="Davetlere 'hayır' deme nedenleri sütun grafiği.", beceri="grafikten gerekçe yazma")

O("orta", "metin", "Your friend asks you: \"Why weren't you at the school trip yesterday?\"",
  [p("a", "Answer the question. Give TWO reasons. Use 'because' and 'also'.", "Because I had a bad cold. Also, my parents were away, so I looked after my little brother.", 4,
     "İki gerekçe + because + also, anlaşılır: 4 puan.", "İki gerekçe, bağlaç eksik: 3 puan; tek gerekçe: 2 puan; tek sözcük: 1 puan.", "Gerekçe yok: 0 puan."),
   p("b", "Write a question to learn what you missed on the trip.", "What did you do on the trip? / Where did you go?", 2,
     "Geçmiş zamanda doğru bilgi sorusu: 2 puan.", "Anlaşılır, yapı hatalı: 1 puan.", "Soru yok: 0 puan.")],
  "Gerekçeleri sıralama + bilgi sorusu kurma.", beceri="gerekçeli konuşma kurma")

O("zor", "resim", "Can wants to join the school chess club. He is messaging the club leader, Defne. Look at the chat.",
  [p("a", "Write question (1). Ask about the day of the club.", "Which day is the chess club? / When does the club meet?", 2,
     "Gün/zaman soran doğru soru: 2 puan.", "Anlaşılır, yapı hatalı: 1 puan.", "İlgisiz: 0 puan."),
   p("b", "Write question (2). Ask about something you need to bring.", "Do I need to bring a chess board?", 2,
     "Getirilecek eşyayı soran doğru soru: 2 puan.", "Anlaşılır, yapı hatalı: 1 puan.", "İlgisiz: 0 puan."),
   p("c", "Defne asks: \"Why do you want to join?\" Write Can's answer with a reason.", "Because I love chess and I want to get better at it.", 3,
     "'Because' + anlamlı iki parçalı gerekçe: 3 puan.", "Tek gerekçe: 2 puan; tek sözcük: 1 puan.", "Gerekçe yok: 0 puan.")],
  "Basit bilgi soruları + gerekçe.",
  g=lambda n: U.sohbet_genis(n, "can", "defne", [("sol", "Hi Defne! I want to join the chess club. (1) ......"), ("sag", "On Wednesdays, after school."),
                                                 ("sol", "Great! (2) ......"), ("sag", "No, we have boards in the club room. Why do you want to join?"), ("sol", "(3) ......")]),
  cizim="Can–Defne sohbeti; Can'ın üç boşluğu.", beceri="bilgi sorma + gerekçe")

O("zor", "metin", "Read Emre's note to his teacher.\n\"Dear Mr. Demir, I couldn't come to the football training on Tuesday. ______ I will be there next week. Emre\"",
  [p("a", "Complete the note with ONE or TWO sentences. Apologize and give a reason.", "I'm sorry. I had to go to the hospital with my dad.", 3,
     "Özür + anlamlı gerekçe: 3 puan.", "Yalnız özür ya da yalnız gerekçe: 1-2 puan.", "İkisi de yok: 0 puan."),
   p("b", "Mr. Demir wants to learn more. Write ONE question he can ask Emre.", "Is your dad OK now? / What happened?", 2,
     "Duruma uygun doğru soru: 2 puan.", "Anlaşılır, yapı hatalı: 1 puan.", "İlgisiz: 0 puan.")],
  "Yazılı açıklama: özür + gerekçe; karşı tarafın bilgi sorusu.", beceri="kısa not yazma")
