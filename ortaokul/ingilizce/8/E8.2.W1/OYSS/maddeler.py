# E8.2.R1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))
from PIL import Image as _I2, ImageDraw as _D2


def ilan(n, sp, kx, metin, renk="#FFF7D6"):
    yol = os.path.join(U.GD, f"{n:02d}"); U.K.ciz(sp, yol, 1600, 1000)
    if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
    im = _I2.open(yol + ".png").convert("RGB"); W, H = im.size; d = _D2.Draw(im)
    x, y, w, h = kx; d.rounded_rectangle([x * W, y * H, (x + w) * W, (y + h) * H], radius=18, fill=renk, outline="#333333", width=5)
    im.save(yol + ".png"); U.etiketle(yol + ".png", yol + ".png", [U.kutu(x, y, w, h, metin, maks=42)])
    return f"{n:02d}.png"


def serit(n, saatler, ikonlar, W=1800, H=650):
    yol = os.path.join(U.GD, f"{n:02d}"); s = U.K.Sahne(W, H); s.ekle(U.K.rutin_seridi(W, H, saatler, ikonlar, None)); s.kaydet(yol)
    if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
    return f"{n:02d}.png"

O("kolay", "resim", "Look at Cem's Sunday.",
  [p("a", "Write a short paragraph (4 sentences) about Cem's Sunday. Use the times in the pictures.",
     "Cem gets up at nine. He has breakfast with his family at ten. At twelve, he plays football. At six, he watches a film.", 4,
     "Dört doğru cümle (saat + etkinlik, 3. tekil -s): 4 puan.", "Her doğru cümle 1 puan; -s eksikse yarım puan düşülür.", "Görselle ilgisiz: 0 puan."),
   p("b", "Add ONE sentence about how Cem feels on Sundays.", "He feels happy and relaxed on Sundays.", 1, "Uygun cümle: 1 puan.", "—", "Yok: 0 puan.")],
  "Şeritten paragraf yazma.",
  g=lambda n: serit(n, [(9, 0), (10, 0), (12, 0), (6, 0)], ["yatak_yan", "cay_takimi", "futbol_topu", "televizyon"]),
  cizim="Cem'in pazar şeridi.", beceri="paragraf yazma")

O("orta", "resim", "Read the notice. Write a short e-mail to the club leader.",
  [p("a", "Say who you are and why you want to join (2 sentences).", "My name is Ada and I'm in 8-B. I want to join because I love taking photos.", 2, "Tanıtım + neden: 2 puan.", "Yalnız biri: 1 puan.", "Yok: 0 puan."),
   p("b", "Say when you are free. Use the information in the notice.", "I'm free on Thursdays after school, so I can come at 3:30.", 2, "Duyuruyla tutarlı: 2 puan.", "Tutarsız gün/saat: 1 puan.", "Yok: 0 puan."),
   p("c", "Ask ONE question about the club.", "Do I need my own camera?", 1, "Doğru soru: 1 puan.", "—", "Yok: 0 puan.")],
  "Duyuruya e-posta yazma.",
  g=lambda n: ilan(n, dict(bg="ap_sinif", nesneler=[("kamera", 0.82, 0.88, 0.15)]), (0.28, 0.1, 0.46, 0.4),
                   "PHOTOGRAPHY CLUB. We meet every Thursday at 3:30 in the art room. Come and learn to take great photos!"),
  cizim="Sınıfta fotoğraf kulübü duyurusu.", beceri="e-posta yazma")

O("orta", "metin", "Read the notes about Nisa.\n• 14 years old, Bursa\n• gets up 6:45\n• school by bus\n• after school: volleyball (Mon, Wed)\n• evenings: homework, reading",
  [p("a", "Write a paragraph about Nisa (at least 5 sentences) using the notes.", "Nisa is fourteen and lives in Bursa. She gets up at quarter to seven. She goes to school by bus. She plays volleyball twice a week. In the evenings, she does her homework and reads.", 5,
     "Beş doğru cümle, notlarla tutarlı: 5 puan.", "Her doğru cümle 1 puan.", "Notlarla ilgisiz: 0 puan."),
   p("b", "Underline TWO linking words you used.", "and, then", 1, "İki bağlaç: 1 puan.", "—", "Yok: 0 puan.")],
  "Notlardan paragraf.", beceri="notlardan yazma")

O("zor", "resim", "The graph shows how often Ata does four things in a week.",
  [p("a", "Write FOUR sentences using frequency words (always, usually, sometimes, never).", "Ata always brushes his teeth. He usually reads. He sometimes cooks. He never plays computer games.", 4,
     "Dört doğru, grafiğe uygun cümle: 4 puan.", "Her doğru cümle 1 puan.", "Grafikle çelişen: 0 puan."),
   p("b", "Write ONE sentence comparing Ata with yourself.", "I play computer games, but Ata never plays them.", 1, "Uygun karşılaştırma: 1 puan.", "—", "Yok: 0 puan.")],
  "Grafikten sıklık zarflı paragraf.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [7, 5, 2, 0], ["dis_fircasi", "kitap_acik", "corba_kase", "bilgisayar"], 8, 8, adlar=["7 days", "5 days", "2 days", "0 days"]),
  cizim="Haftalık gün sayısı grafiği.", beceri="sıklık zarflı yazma")

O("zor", "metin", "A website asks teenagers: \"What does a typical Saturday look like for you?\"",
  [p("a", "Write your answer: a paragraph of 5–6 sentences. Include a topic sentence, at least THREE activities with times, and a concluding sentence.",
     "Saturdays are my favourite days. I get up at nine and have a big breakfast. At eleven, I go to my English course. In the afternoon, I play basketball with my friends. In the evening, I watch a film with my family. I love Saturdays!", 6,
     "Konu cümlesi + 3 etkinlik/saat + kapanış, geniş zaman doğru: 6 puan.", "Eksik bölüm başına 1-2 puan düşülür.", "İlgisiz ya da tek cümle: 0 puan.")],
  "Yapılandırılmış paragraf yazma.", beceri="özgün paragraf")
