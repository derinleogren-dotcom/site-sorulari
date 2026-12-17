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

O("kolay", "resim", "Read the notice on the school board.",
  [p("a", "When and where does the club meet?", "Every Friday at 4 p.m. in the school garden.", 2, "Gün/saat + yer: 2 puan.", "Yalnız biri: 1 puan.", "Yanlış: 0 puan."),
   p("b", "What do the members do in the club? Write TWO things.", "They plant trees and grow vegetables.", 2, "İki doğru etkinlik: 2 puan.", "Bir etkinlik: 1 puan.", "Yok: 0 puan."),
   p("c", "Would you like to join this club? Why / Why not?", "Yes, because I love nature.", 1, "Tercih + gerekçe: 1 puan.", "—", "Yok: 0 puan.")],
  "Duyurudan bilgi bulma ve kişisel tepki.",
  g=lambda n: ilan(n, dict(bg="ap_okul_bahce", nesneler=[("fidan", 0.85, 0.92, 0.3), ("sulama_kabi", 0.12, 0.92, 0.12)]), (0.25, 0.08, 0.5, 0.42),
                   "GARDEN CLUB. We meet every Friday at 4 p.m. in the school garden. We plant trees and grow vegetables. Everyone is welcome!"),
  cizim="Okul bahçesinde Bahçe Kulübü duyurusu.", beceri="duyuru okuma")

O("orta", "resim", "Read Baran's message to his new friend.",
  [p("a", "What does Baran do every morning before school?", "He walks his dog.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "How often does he go to the cinema?", "Once a month.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("c", "Write TWO questions you would like to ask Baran about his routine.", "What time do you get up? / Who do you go to the cinema with?", 2, "İki doğru soru: 2 puan.", "Bir doğru soru: 1 puan.", "Yok: 0 puan.")],
  "Mesajdan rutin bilgisi.",
  g=lambda n: U.sohbet_genis(n, "kerem", "ali", [("sol", "Hi! I'm Baran. Every morning before school, I walk my dog Karabaş."), ("sol", "After school I usually play volleyball. I go to the cinema once a month with my cousins."),
                                                ("sag", "Nice to meet you, Baran!")]),
  cizim="Baran'ın mesajı.", beceri="mesaj okuma")

O("orta", "metin", "Read the text.\n\"Most teenagers in my class have similar weekdays. They get up early, go to school and do homework in the evening. But their weekends are very different. Some do sports, some visit relatives and some work in their families' shops. My weekends are quiet: I read and draw comics.\"",
  [p("a", "What do the teenagers in the writer's class have in common?", "Their weekdays are similar: they get up early, go to school and do homework.", 2, "Ortak nokta + örnek: 2 puan.", "Yalnız ortak nokta: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write THREE different weekend activities from the text.", "doing sports, visiting relatives, working in shops", 3, "Üç doğru etkinlik: 3 puan.", "Her doğru 1 puan.", "Yok: 0 puan."),
   p("c", "How does the writer spend weekends?", "He/She reads and draws comics.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan.")],
  "Metinde benzerlik-farklılık.", beceri="metin anlama")

O("zor", "resim", "Read the text and look at the graph.\n\"Our class kept a diary for one week. We wrote how many hours we spent on screens each day. On Saturday and Sunday the numbers were very high, but on Wednesday we had a 'screen-free day'.\"",
  [p("a", "Which day has the lowest number? Why?", "Wednesday, because it was a screen-free day.", 2, "Gün + neden: 2 puan.", "Yalnız gün: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Does the graph match the text about the weekend? Explain.", "Yes. Saturday and Sunday have the highest numbers.", 2, "Evet + kanıt: 2 puan.", "Yalnız 'evet': 1 puan.", "Yanlış: 0 puan."),
   p("c", "Suggest ONE screen-free activity for the class.", "They can play board games. / They can go cycling.", 1, "Uygun öneri: 1 puan.", "—", "Yok: 0 puan.")],
  "Metin-grafik ilişkisi.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [3, 3, 0, 2, 4, 7, 6], ["akilli_telefon"] * 7, 8, 8, adlar=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]),
  cizim="Günlük ekran süresi grafiği.", beceri="grafik + metin")

O("zor", "resim", "Read the profiles of two teenagers.\nGizem: \"I live on a farm. I wake up at six and help with the animals. I love horses.\"\nSarp: \"I live in a big city. I take the metro to school. I go to a coding course on Saturdays.\"",
  [p("a", "Which picture shows Gizem's morning? Explain.", "Picture I, because she is on a farm with animals.", 2, "Doğru seçim + gerekçe: 2 puan.", "Yalnız seçim: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write TWO differences between Gizem's and Sarp's lives.", "Gizem lives on a farm, but Sarp lives in a city. Gizem helps with animals; Sarp goes to a coding course.", 2, "İki fark: 2 puan.", "Bir fark: 1 puan.", "Yok: 0 puan."),
   p("c", "Whose life is more similar to yours? Write ONE sentence.", "Sarp's, because I also live in a city.", 1, "Seçim + gerekçe: 1 puan.", "—", "Yok: 0 puan.")],
  "İki profili karşılaştırma.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=2, satir=1, bant=0.12, paneller=[
      dict(bg="ap_ciftlik", kisiler=[("elif", "yan_duz", 0.35, 0.9)], nesneler=[("at_yan", 0.72, 0.9, 0.4), ("saat_6", 0.85, 0.2, 0.15, "merkez")]),
      dict(bg="ap_sehir", kisiler=[("emre", "yan_yuruyen", 0.4, 0.9)])]), 1600, 800,
      ogeler=[bant(2, 1, 0.12, ["I", "II"])]),
  cizim="I çiftlikte at, II şehirde genç.", beceri="profil karşılaştırma")
