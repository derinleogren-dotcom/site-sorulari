# E8.2.SP1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Look at the pictures. They show how Yusuf feels about four activities (1 = love, 2 = like, 3 = don't mind, 4 = hate).",
  [p("a", "Write a sentence about activity 1. Use 'love'.", "Yusuf loves playing chess.", 1, "Doğru cümle: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Write a sentence about activity 4. Use 'hate' or 'can't stand'.", "He can't stand taking out the rubbish.", 2, "Doğru eylem + doğru yapı (-ing): 2 puan.", "Anlam doğru, yapı hatalı: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Which activity does Yusuf prefer, 2 or 3? Write a full sentence.", "He prefers taking photos to playing the piano.", 2, "Doğru tercih, 'prefer … to …': 2 puan.", "Doğru tercih, yapı eksik: 1 puan.", "Yanlış: 0 puan.")],
  "Beğeni ölçeğini cümleye dönüştürme.",
  g=lambda n: sahne(n, dict(takvim=(0.25, 0.3, 0.72, 0.4, 4, 1, {(0, 0): "satranc", (1, 0): "kamera", (2, 0): "piyano_dik", (3, 0): "cop_torbasi"}),
                            kisiler=[("yusuf", "on_gosteren", 0.12, 0.8)], bant=[(0.25, 0.3, 0.72, 0.08)]), ogeler=gunler(0.25, 0.3, 0.72, 0.08, adlar=("1", "2", "3", "4"))),
  cizim="Yusuf ve 1–4 numaralı etkinlikler.", beceri="beğeni derecesi")

O("orta", "resim", "The graph shows what 30 teenagers prefer drinking.",
  [p("a", "Which drink is the most popular? How many students prefer it?", "Fruit juice – 13 students.", 2, "İçecek + sayı: 2 puan.", "Yalnız biri: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Compare milk and fizzy drinks in one sentence.", "More students prefer fizzy drinks to milk.", 2, "Grafiğe uygun karşılaştırma: 2 puan.", "Doğru bilgi, yapı hatası: 1 puan.", "Çelişen: 0 puan."),
   p("c", "Which drink do YOU prefer? Give a reason.", "I prefer milk because it is healthy.", 2, "Tercih + 'because' gerekçesi: 2 puan.", "Yalnız tercih: 1 puan.", "Yok: 0 puan.")],
  "Grafikten tercih bilgisi ve kişisel tercih.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [13, 9, 5, 3], ["meyve_suyu", "gazoz_kutu", "sut_bardak", "cay_takimi"], 14, 14, adlar=["fruit juice", "fizzy drinks", "milk", "tea"]),
  cizim="İçecek tercih grafiği.", beceri="grafik + tercih")

O("orta", "resim", "Ece and Ali are planning their weekend. Complete the chat.",
  [p("a", "Write Ali's answer. He doesn't like museums. Be polite.", "Sorry, museums aren't my cup of tea. / I'm not keen on museums.", 2, "Kibar ret: 2 puan.", "Ret var, kaba ya da yapı hatalı: 1 puan.", "Yok: 0 puan."),
   p("b", "Write Ali's suggestion. Use 'I'd rather …'.", "I'd rather go to the cinema.", 2, "Doğru 'I'd rather + V1': 2 puan.", "Anlam doğru, yapı hatası: 1 puan.", "Yok: 0 puan."),
   p("c", "Write Ece's reply. She accepts.", "Great idea! I love films.", 1, "Uygun kabul: 1 puan.", "—", "Yok: 0 puan.")],
  "Öneriye kibar ret ve tercih bildirme.",
  g=lambda n: U.sohbet_genis(n, "ece", "ali", [("sol", "Let's visit the history museum on Sunday!"), ("sag", "(a) ......"), ("sag", "(b) ......"), ("sol", "(c) ......")]),
  cizim="Ece–Ali boş balonlu sohbet.", beceri="tercih bildirme")

O("zor", "metin", "Read the forum posts.\nDeniz: \"I'm really into extreme sports. Rafting is my favourite. I can't stand sitting at home all day.\"\nMelis: \"I'm a homebody. I'd rather read a novel or bake a cake than go out. I hate cold weather!\"",
  [p("a", "Who would enjoy a skiing holiday more? Explain why.", "Deniz, because he loves extreme sports. Melis hates cold weather.", 2, "Doğru ad + metne dayalı gerekçe: 2 puan.", "Yalnız ad: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Find TWO expressions that show dislike in the posts.", "can't stand, hate", 2, "İki doğru ifade: 2 puan.", "Bir ifade: 1 puan.", "Yok: 0 puan."),
   p("c", "Write a short post about yourself: ONE thing you love and ONE thing you prefer.", "I love playing basketball. I prefer summer to winter.", 2, "Beğeni + tercih, doğru yapı: 2 puan.", "Yalnız biri: 1 puan.", "İlgisiz: 0 puan.")],
  "Metinden beğeni/tercih çıkarımı ve kişisel yazma.", beceri="beğeni ifadeleri")

O("zor", "resim", "Picture I and picture II show two ways Kerem can spend his Saturday.",
  [p("a", "Describe both pictures in one sentence each.", "In picture I, he is camping in the forest. In picture II, he is playing computer games at home.", 2, "İki doğru betimleme: 2 puan.", "Bir doğru: 1 puan.", "Yok: 0 puan."),
   p("b", "Kerem is an outdoor person. Which one does he prefer? Write his sentence.", "I prefer camping to playing computer games.", 2, "Doğru seçim + 'prefer … to …': 2 puan.", "Seçim doğru, yapı hatası: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Which one would you choose? Give TWO reasons.", "I'd choose camping because I love nature and I can be with my friends.", 2, "Seçim + iki gerekçe: 2 puan.", "Bir gerekçe: 1 puan.", "Gerekçesiz: 0 puan.")],
  "İki seçenekten tercih ve gerekçe.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=2, satir=1, bant=0.12, paneller=[
      dict(bg="ap_orman", kisiler=[("kerem", "yan_duz", 0.35, 0.9)], nesneler=[("kamp_cadiri", 0.72, 0.9, 0.4)]),
      dict(bg="ap_salon", kisiler=[("kerem", "yan_oturan", 0.4, 0.9)], nesneler=[("bilgisayar", 0.75, 0.75, 0.3)])]), 1600, 800,
      ogeler=[bant(2, 1, 0.12, ["I", "II"])]),
  cizim="I ormanda kamp, II evde bilgisayar.", beceri="tercih + gerekçe")
