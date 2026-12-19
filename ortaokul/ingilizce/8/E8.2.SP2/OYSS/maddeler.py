# E8.2.SP2 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))


def serit(n, saatler, ikonlar, bos=None, W=1800, H=650):
    yol = os.path.join(U.GD, f"{n:02d}"); s = U.K.Sahne(W, H); s.ekle(U.K.rutin_seridi(W, H, saatler, ikonlar, bos)); s.kaydet(yol)
    if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
    return f"{n:02d}.png"

O("kolay", "resim", "The pictures show Ayşe's Saturday morning.",
  [p("a", "Write FOUR sentences about Ayşe's Saturday morning. Use the times.", "She gets up at nine. She has breakfast at half past nine. She rides her bike at ten. She goes to a birthday party at eleven.", 4,
     "Dört doğru cümle (saat + etkinlik, -s eki): 4 puan.", "Her doğru cümle 1 puan; -s eki eksikse yarım puan düşülür.", "Görselle ilgisiz: 0 puan."),
   p("b", "Use TWO sequence words (first, then, after that, finally) in your sentences.", "First…, then…", 1, "İki sıralama sözcüğü doğru yerde: 1 puan.", "—", "Yok: 0 puan.")],
  "Rutin şeridini betimleme.",
  g=lambda n: serit(n, [(9, 0), (9, 30), (10, 0), (11, 0)], ["yatak_yan", "yumurta", "bisiklet", "balonlar"]),
  cizim="Ayşe'nin cumartesi sabahı şeridi.", beceri="rutin betimleme")

O("orta", "resim", "Look at the two pictures. They show Can at 7 p.m. on a weekday and on a Sunday.",
  [p("a", "What does Can do at 7 p.m. on weekdays?", "He does his homework.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "What does he do at 7 p.m. on Sundays?", "He has dinner with his grandpa.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("c", "Write ONE sentence that compares the two days. Use 'but'.", "On weekdays he does his homework at seven, but on Sundays he has dinner with his grandpa.", 2,
     "Doğru karşılaştırma, 'but' ile: 2 puan.", "Bilgi doğru, bağlaç/yapı hatası: 1 puan.", "Çelişen: 0 puan.")],
  "İki günü karşılaştırarak betimleme.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=2, satir=1, bant=0.12, paneller=[
      dict(bg="ap_yatak_oda", kisiler=[("can", "yan_oturan", 0.4, 0.9)], nesneler=[("kitap_acik", 0.72, 0.7, 0.15, "merkez"), ("saat_7", 0.85, 0.25, 0.18, "merkez")]),
      dict(bg="ap_salon", kisiler=[("can", "yan_oturan", 0.3, 0.9), ("dede", "yan_oturan", 0.75, 0.9, True)], nesneler=[("yemek_masasi_yan", 0.52, 0.92, 0.3), ("saat_7", 0.85, 0.25, 0.18, "merkez")])]), 1600, 800,
      ogeler=[bant(2, 1, 0.12, ["weekday", "Sunday"])]),
  cizim="Hafta içi ödev, pazar dedeyle yemek.", beceri="karşılaştırmalı betimleme")

O("orta", "metin", "Read Melis's description of her day.\n\"I'm a vet's daughter, so my day starts early. I get up at six and feed our animals. Then I go to school. After school, I help my mum at the clinic. In the evening, I do my homework and call my best friend.\"",
  [p("a", "What does Melis do before school?", "She feeds the animals.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Where does she go after school? What does she do there?", "She goes to the clinic and helps her mum.", 2, "Yer + etkinlik: 2 puan.", "Yalnız biri: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Rewrite TWO sentences about Melis with 'she' (third person).", "She gets up at six. She does her homework in the evening.", 2, "İki doğru dönüşüm (-s/-es): 2 puan.", "Bir doğru: 1 puan.", "Yok: 0 puan.")],
  "Metinden rutin bilgisi ve 3. tekil dönüşüm.", beceri="rutin metni")

O("zor", "resim", "Kerem's afternoon routine has one missing picture.",
  [p("a", "Guess what Kerem does at four. Write a sentence.", "He has a snack. / He plays basketball.", 1, "Şeritle çelişmeyen makul tahmin: 1 puan.", "—", "Yok: 0 puan."),
   p("b", "Describe Kerem's whole afternoon in a short paragraph (4 sentences). Use 'first', 'then', 'after that', 'finally'.",
     "First, he comes home at three. Then, he has a snack at four. After that, he plays the guitar at five. Finally, he does his homework at six.", 4,
     "Dört cümle, doğru saat-etkinlik, sıralama sözcükleri: 4 puan.", "Her doğru cümle 1 puan.", "İlgisiz: 0 puan.")],
  "Eksik şeridi tamamlayarak paragraf.",
  g=lambda n: serit(n, [(3, 0), (4, 0), (5, 0), (6, 0)], ["okul_cantasi", None, "gitar", "kalem"], bos=[1]),
  cizim="Kerem'in öğleden sonra şeridi; 4'te boş.", beceri="paragraf betimleme")

O("zor", "metin", "A Turkish teenager and a British teenager describe a school day.\nOğuz (Türkiye): \"School starts at 8:30. We have lunch at school. I get home at 3:30.\"\nTom (UK): \"School starts at 9:00. I take a packed lunch. I get home at 4:00.\"",
  [p("a", "Write TWO differences between their school days.", "Oğuz's school starts earlier than Tom's. Tom gets home later than Oğuz.", 2, "İki doğru fark: 2 puan.", "Bir fark: 1 puan.", "Yok: 0 puan."),
   p("b", "Describe YOUR school day in THREE sentences.", "My school starts at 8:00. I have lunch in the canteen. I get home at 3:00.", 3,
     "Üç doğru, geniş zamanlı cümle: 3 puan.", "Her doğru cümle 1 puan.", "İlgisiz: 0 puan.")],
  "Karşılaştırma ve kişisel betimleme.", beceri="okul gününü betimleme")
