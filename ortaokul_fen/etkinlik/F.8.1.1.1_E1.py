import math
KARE = '<svg viewBox="0 0 172 36" width="172mm"><g stroke="#9fb9c9" stroke-width=".25">' + "".join(f'<path d="M{1+i*5} 3V33"/>' for i in range(35)) + "".join(f'<path d="M1 {3+i*5}H171"/>' for i in range(7)) + '</g><g font-size="3.4" font-weight="700" fill="#0b5e44"><rect x="6.4" y="3.6" width="26" height="4.2" fill="#fff"/><text x="7" y="7">1 · Demet dik</text><rect x="86.4" y="3.6" width="27" height="4.2" fill="#fff"/><text x="87" y="7">2 · Demet eğik</text></g><path d="M81 3V33" stroke="#15936b" stroke-width=".6"/></svg>'
def pano(x0, ad, aci):
    a = math.radians(aci); gx, gy, w = x0 + 165, 118, 26
    ux, uy = -math.cos(a), -math.sin(a); nx, ny = -uy, ux
    L = 150 if aci < 45 else 84; s0 = 80 if aci < 45 else 44
    o = f'<rect x="{x0}" y="4" width="325" height="134" rx="6" fill="#eef7fc"/><path d="M{x0} 118h325v14q0 6-6 6h-313q-6 0-6-6z" fill="#cdb68a"/><path d="M{x0} 118h325" stroke="#7a5a30" stroke-width="2.5"/>'
    for s in (-1, 1):
        bx, by = gx + nx*w/2*s, gy + ny*w/2*s
        o += f'<path d="M{bx+ux*L:.1f} {by+uy*L:.1f}L{bx+ux*s0:.1f} {by+uy*s0:.1f}" stroke="#e8761c" stroke-width="2.4"/>'
    cx, cy = gx + ux*(L+14), gy + uy*(L+14)
    o += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="15" fill="#ffd23f" stroke="#e39a1b" stroke-width="2"/>'
    return o + f'<text x="{x0+315}" y="24" font-size="13" font-weight="700" text-anchor="end">{ad}</text>'
CIZ = '<svg viewBox="0 0 700 141" width="150mm">' + pano(5, "Ocak, öğle vakti", 27) + pano(370, "Temmuz, öğle vakti", 73) + '</svg>'
E = dict(
 kod="F.8.1.1.1", sinif=8, tur="Keşif (konudan önce)", baslik="Güneş Yakın, Peki Neden Kış?", bicim="İkili çalışma", sure="10 dakika",
 kazanim="Mevsimlerin oluşumuna yönelik tahminlerde bulunur.",
 amac="Kışın havanın neden soğuk olduğuna ilişkin bir tahmin ortaya koymak ve onu makarna demetiyle yoklamak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.1.1.1_E1_G1", en=74, metin="<p>Erzurum’da kayak eğitmeni Selim, 3 Ocak 2026 sabahı radyoda şunu duyar: “Dünya bugün Güneş’e bu yılın en yakın noktasında.” Dışarıda hava −15 °C’dir. Dünya’nın Güneş’e en uzak olduğu 6 Temmuz’da ise aynı yamaçta kısa kolluyla yürünür.</p>"),
  dict(t="gorev", no=1, tur="Gözlem", k="İki resimde de öğle vaktidir. Güneş’in yerini ve gölgeleri karşılaştırınız.", satir=1,
       cev="Kışın Güneş alçakta, gölgeler uzun. Yazın Güneş yüksekte, gölgeler kısa."),
  dict(t="gorev", no=2, tur="Tahmin et, sonra dene", k="Lastikle gevşekçe bağlanmış makarna demeti, Güneş’ten gelen ışınların yerine geçsin. Önce ilk iki satırı tahmin ediniz, sonra demeti aşağıdaki karelere tutup çevresini kalemle çiziniz.", ciz=KARE,
       tablo=dict(yuk=7, gen=["45mm", "24mm", "36mm", "32mm", ""], bas=["Durum", "Tahminim", "Gerekçem", "Denedim, saydım", "Konu sonunda: Düzeltmem"], satir=[
        ["Demet dik: kaç kare?", ("?", "Serbest"), ("?", "Serbest"), ("?", "Yaklaşık 12"), ("?", "Konu bitince")],
        ["Demet iyice eğik: kaç kare?", ("?", ""), ("?", ""), ("?", "Yaklaşık 24"), ("?", "")],
        ["Ocakta Avustralya’da hava?", ("?", ""), ("?", ""), ("o", "Denenmez"), ("?", "Sıcak; orada yaz.")]])),
  dict(t="gorev", no=3, tur="Çizerek yokla", k="Eşit genişlikteki iki ışık demetinin kenarlarını yere kadar uzatınız, ışığın düştüğü yeri boyayınız.", ciz=CIZ,
       cev="Ocaktaki demet yerde daha geniş, temmuzdaki demet daha dar bir yere düşer."),
  dict(t="gorev", no=4, tur="Düşünceni yaz", k="Selim’e, Güneş daha yakınken havanın neden soğuk olduğunu açıklayan bir tahmin yazınız.", satir=2,
       cev="Bu aşamada her gerekçeli tahmin kabul edilir. Örnek: Güneş alçaktayken ışık daha geniş yere dağılıyor, her yere az düşüyor."),
 ]],
 istem={"F.8.1.1.1_E1_G1": "Wide 16:9 picture split into two equal halves side by side by a thin vertical line, showing the SAME mountain slope from the same viewpoint at noon in two seasons. LEFT half, winter: snow-covered slope, one ski instructor in a red jacket standing with skis, one lone pine tree and one small wooden hut; the sun is LOW in the sky, just above the mountain ridge at the left; the tree and the person cast very LONG shadows to the right. RIGHT half, summer: the same slope green with flowers, the same man in a short-sleeved shirt with a walking stick, the same pine tree and the same hut; the sun is HIGH near the top of the sky at the left; the tree and the person cast very SHORT shadows to the right. The sun is drawn the same size in both halves. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
 ogretmen=[
  ("Dersteki yeri", "Mevsimler konusuna girmeden hemen önce yapılır, puanlanmaz. Öğrencinin kâğıdında “eksen eğikliği” ve “birim yüzeye düşen enerji” sözleri bilerek geçmez; tahminler görülmeden siz de kullanmayınız."),
  ("Hazırlık", ["Her ikiliye bir demet çubuk makarna (kalınlığı yaklaşık 2 cm, 60–80 çubuk), bir paket lastiği ve bir cetvel.", "Lastik gevşek olmalı; demet eğilince çubuklar kayıp hepsi kâğıda değmelidir. Eğik denemede demetin yerle açısı yaklaşık 30° olsun.", "Çubuklar yüze yaklaştırılmaz, deneme oturarak yapılır. Makarnalar sonraki sınıfta yeniden kullanılır."]),
  ("Beklenen açıklama", "Dünya ocak başında Güneş’e yaklaşık 147, temmuz başında 152 milyon km uzaktadır; bu fark mevsimleri belirlemez. Kışın bulunduğumuz yarım küreye ışık daha eğik gelir, aynı enerji daha geniş alana yayılır ve gündüzler kısalır. Bunun nedeni eksen eğikliği ve Dünya’nın Güneş çevresinde dolanmasıdır. Aynı anda Güney Yarım Küre’de yaz yaşanır."),
  ("Kabul edilen farklı yanıtlar", "Sayılan kareler demetin kalınlığına göre değişir; eğik demetin yaklaşık iki katı kareye değmesi beklenir. Çizimde ocak izi temmuz izinin yaklaşık iki katıdır."),
  ("Olası yanılgılar ve sorulacak soru", ["“Dünya Güneş’e yaklaşınca yaz olur.” Sorunuz: Radyo haberi hangi ayda verildi?", "“Kışın Güneş daha az ışık verir.” Sorunuz: Demeti eğince makarna sayısı değişti mi?", "“Bütün Dünya’da aynı anda kış yaşanır.” Sorunuz: Avustralya için tahminin neye dayanıyor?"]),
  ("Geri dönüş", "Işığın birim yüzeye düşen enerjisi işlendikten sonra 2. görevin son sütunu doldurulur, 4. görevdeki tahmin farklı renk kalemle düzeltilir."),
  ("Destek", "Tahmin yazmakta zorlanan öğrenciye “aynı, daha çok, daha az” sözlerinden birini seçtirip gerekçesini sözlü alınız."),
  ("Zenginleştirme", "Demeti üç farklı eğiklikte tutup değdiği kare sayısını sıralasınlar; Güneş’in gün içindeki yüksekliğiyle bağ kursunlar."),
  ("Dayanak", "Program F.8.1.1.1. Yakınlık ve uzaklık tarihleri gerçektir (3 Ocak ve 6 Temmuz 2026). Selim ve o sabahın sıcaklığı kurgudur."),
 ])
