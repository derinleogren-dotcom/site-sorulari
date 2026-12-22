import math
SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def aci():
    X, Y, R = 360, 322, 292; p = lambda a, r: (X + r * math.sin(math.radians(a)), Y - r * math.cos(math.radians(a)))
    s = f'<svg viewBox="0 0 720 362" width="180mm"><path d="M{X-R} {Y}A{R} {R} 0 0 1 {X+R} {Y}" fill="#fbfdfc" stroke="#7aa" stroke-width="1.5"/>'
    for a in range(-85, 86, 5):
        a10 = a % 10 == 0; (x0, y0), (x1, y1) = p(a, R), p(a, R - (12 if a10 else 6)); s += f'<path d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}" stroke="#555" stroke-width="1.2"/>'
        if a10 and a:
            (gx, gy), (hx, hy), (tx, ty) = p(a, 40), p(a, R - 34), p(a, R - 22); s += f'<path d="M{gx:.1f} {gy:.1f}L{hx:.1f} {hy:.1f}" stroke="#d3dedb" stroke-width="1"/><text x="{tx:.1f}" y="{ty+5:.1f}" font-size="13.5" text-anchor="middle">{abs(a)}°</text>'
    s += f'<path d="M{X} {Y}V{Y-R+30}" stroke="#0b5e44" stroke-width="2" stroke-dasharray="8 5"/><text x="{X}" y="{Y-R+25}" font-size="13.5" text-anchor="middle" font-weight="700">0°</text><text x="{X+8}" y="{Y-206}" font-size="14" fill="#0b5e44" font-weight="700">Normal</text>'
    s += f'<rect x="{X-130}" y="{Y}" width="260" height="13" fill="#cfe3ee" stroke="#3b7ea6" stroke-width="1.4"/><circle cx="{X}" cy="{Y}" r="4.5" fill="#c01f1f"/><text x="{X}" y="{Y+31}" font-size="14" text-anchor="middle">Aynanın yeri</text><text x="110" y="{Y+22}" font-size="14" text-anchor="middle" fill="#c01f1f">Işık bu yandan gelir</text><text x="610" y="{Y+22}" font-size="14" text-anchor="middle" fill="#1f6fb0">Işık bu yana yansır</text></svg>'
    return s
def kasaba():
    M = (560, 100); q = lambda a, r: (M[0] - r * math.cos(math.radians(a)), M[1] - r * math.sin(math.radians(a)))  # a: yatayın üstü +
    g, n, t = q(15, 285), q(-10, 150), q(100-10, 24); t2 = q(-100, 24)
    s = '<svg viewBox="0 0 680 292" width="165mm"><rect width="680" height="260" fill="#eef6fb"/><path d="M0 60L40 90L95 260H0Z" fill="#9db4a6"/><path d="M680 30L620 60L566 104L474 260H680Z" fill="#9db4a6"/><path d="M0 260H680" stroke="#6b5a3c" stroke-width="4"/>'
    ev = lambda x, r: f'<path d="M{x-22} 258v-20l22-14 22 14v20z" fill="{r}" stroke="#444" stroke-width="1.4"/>'
    s += ev(120, "#f0d9a8") + f'<path d="M298 256h68" stroke="#e8a21c" stroke-width="7"/>' + ev(426, "#e3b7a8")
    s += '<g font-size="13.5" font-weight="700" text-anchor="middle"><text x="120" y="282">Tren garı</text><text x="332" y="282">Meydan</text><text x="426" y="282">Fırın</text></g>'
    s += f'<path d="M{g[0]:.1f} {g[1]:.1f}L{M[0]} {M[1]}" stroke="#c01f1f" stroke-width="2.6"/>'
    k = q(15, 140); d = (math.cos(math.radians(15)), math.sin(math.radians(15))); s += f'<path d="M{k[0]-d[0]*11-d[1]*5:.1f} {k[1]-d[1]*11+d[0]*5:.1f}L{k[0]:.1f} {k[1]:.1f}L{k[0]-d[0]*11+d[1]*5:.1f} {k[1]-d[1]*11-d[0]*5:.1f}" fill="none" stroke="#c01f1f" stroke-width="2.6"/>'
    s += f'<text x="{g[0]+4:.0f}" y="{g[1]-6:.0f}" font-size="13.5" fill="#c01f1f">Güneş’ten gelen ışın</text>'
    s += f'<path d="M{M[0]} {M[1]}L{n[0]:.1f} {n[1]:.1f}" stroke="#0b5e44" stroke-width="2" stroke-dasharray="8 5"/><text x="{n[0]-6:.0f}" y="{n[1]+4:.0f}" font-size="13.5" fill="#0b5e44" font-weight="700" text-anchor="end">Normal</text>'
    a = (math.sin(math.radians(10)) * 34, math.cos(math.radians(10)) * 34)
    return s + f'<path d="M{M[0]+a[0]:.1f} {M[1]-a[1]:.1f}L{M[0]-a[0]:.1f} {M[1]+a[1]:.1f}" stroke="#3b7ea6" stroke-width="7"/><text x="{M[0]+14}" y="{M[1]+26}" font-size="13.5" font-weight="700">Ayna</text></svg>'
E = dict(
 kod="FB.6.4.2", sinif=6, tur="Deney", baslik="Güneşi Aynayla İndiren Kasaba", bicim="Deney · Grup (4 kişi)", sure="40 dakika",
 kazanim="Işığın yansımasında gelen ışın, yansıyan ışın ve yüzeyin normali arasındaki ilişki ile ilgili kanıt kullanabilme",
 amac="Aynaya gelen ve aynadan yansıyan ışının açılarını ölçmek, aralarındaki ilişkiyi ölçümlerle kanıtlamak.",
 istem={"FB.6.4.2_E4_G1": "Wide view of a small Norwegian town in a deep narrow valley on a winter day. Steep dark mountains on both sides; the whole valley floor and all the houses lie in cool blue shadow. High on the right mountain slope stand exactly three large flat rectangular mirrors side by side on metal poles, catching bright sunlight. From the mirrors one soft pale-yellow beam goes diagonally down to the left into the town square, where it makes one bright warm oval patch on the snowy ground; about ten people stand and sit inside the bright patch, smiling, while people and houses outside the patch stay in shadow. The sun itself is not visible." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.4.2_E4_G1", en=88, metin="<p>Norveç’teki Rjukan kasabası derin bir vadidedir. Yüksek dağlar yüzünden kasabaya yılın yaklaşık altı ayı Güneş ışığı doğrudan ulaşmaz. 2013’te dağın yamacına üç büyük ayna kuruldu. Aynalar ışığı kasabanın meydanına yansıtıyor.</p><p>Mühendisler aynayı hangi yöne çevireceklerini nasıl biliyor? Bunu bulacaksınız.</p>"),
  dict(t="iki", b=[
   dict(t="guv", m=["Feneri kimsenin gözüne tutmayınız.", "Lazer kullanmayınız.", "Aynanın kenarı keskin olabilir; aynayı ortasından tutunuz.", "Kırılan aynaya dokunmayınız, haber veriniz."]),
   dict(t="mal", m=["1 küçük düz ayna (kenarı bantlı)", "1 el feneri ya da telefon feneri", "Ortasında 2 mm yarık olan 1 siyah karton", "1 kıskaçlı mandal, cetvel, açıölçer, kırmızı ve mavi kalem"])]),
  dict(t="uyaran", metin="<div class='ku'><div><b>Bilmeniz gerekenler:</b> <b>Normal</b>, aynaya dik çizilen çizgidir. <b>Gelme açısı</b> gelen ışın ile normal arasındaki, <b>yansıma açısı</b> yansıyan ışın ile normal arasındaki açıdır.</div></div>"),
  dict(t="gorev", no=1, tur="Hipotez kur", k="Işık aynaya daha eğik gelirse yansıyan ışın nasıl değişir? “Gelme açısı büyürse …” diye başlayan bir cümle yazınız.", satir=2,
       cev="Gelme açısı büyürse yansıma açısı da büyür. (Başka tahminler de deneyle sınanacağı için kabul edilir.)"),
  dict(t="gorev", no=2, tur="Değişkenleri belirle", k="Aşağıdaki işlem basamaklarını okuyup tabloyu doldurunuz.",
       tablo=dict(yuk=13, bas=["Neyi değiştireceğiz? (bağımsız)", "Neyi ölçeceğiz? (bağımlı)", "Neyi aynı tutacağız? (kontrol edilen)"], satir=[[("?", "Gelme açısı"), ("?", "Yansıma açısı"), ("?", "Ayna, aynanın yeri, fener")]])),
  dict(t="bas", m=["Odayı loş yapınız. Aynayı mandala takıp arka sayfadaki <b>aynanın yerine</b> dik oturtunuz.", "Yarıklı kartonu kâğıda dik tutunuz. Feneri arkasından yakınız. Kâğıtta ince bir ışık çizgisi görünür.", "Işık çizgisini soldaki <b>20°</b> çizgisinin üstüne getiriniz. Çizgi kırmızı noktaya çarpmalıdır.", "Yansıyan ışığın sağda hangi dereceden geçtiğini okuyunuz.", "Aynı ölçümü baştan yapınız.", "Aynı işi <b>40°</b>, <b>60°</b> ve kendi seçtiğiniz bir açıyla yineleyiniz."]),
 ],[
  dict(t="gorev", no=3, tur="Işığın yolunu çiz", k="Deneyi bu çizimin üstünde yapınız. 40° için gelen ışını kırmızı, yansıyan ışını mavi okla çiziniz.", ciz=aci(),
       cev="Kırmızı ok soldaki 40° çizgisinden kırmızı noktaya gelir. Mavi ok kırmızı noktadan sağdaki 40° çizgisine gider (38°–42° arası kabul edilir)."),
  dict(t="gorev", no=4, tur="Ölç ve kaydet", k="Ölçümlerinizi yazınız. Son satırın gelme açısını kendiniz seçiniz.",
       tablo=dict(yuk=13, bas=["Gelme açısı", "Yansıma açısı: 1. ölçüm", "Yansıma açısı: 2. ölçüm", "Gelme açısından farkı"], satir=[
        ["20°", ("?", "20°"), ("?", "21°"), ("?", "En çok 1°")], ["40°", ("?", "41°"), ("?", "40°"), ("?", "En çok 1°")], ["60°", ("?", "59°"), ("?", "61°"), ("?", "En çok 1°")], [("?", "Örnek: 30°"), ("?", "30°"), ("?", "31°"), ("?", "En çok 1°")]])),
  dict(t="gorev", no=5, tur="Kanıtla", k="Gelme açısı ile yansıma açısı arasındaki ilişkiyi yazınız. Tablodan iki ölçümü kanıt gösteriniz.", satir=3,
       cev="Yansıma açısı gelme açısına eşittir. Kanıt: 20° ile gelen ışın 20° ile, 60° ile gelen ışın 59° ile yansıdı. 1°–2°’lik farklar ölçüm hatasıdır. Işınlar normalin iki ayrı yanındadır."),
 ],[
  dict(t="gorev", no=6, tur="Hata kaynağını bul", k="Bir grup 20° için 31°, 40° için 51°, 60° için 71° ölçtü. Farklara bakıp hangi basamakta hata yapıldığını açıklayınız.", satir=3,
       cev="Fark her ölçümde aynı: 11°. Gelen ışın doğru çizgide olduğuna göre ayna, yerine tam oturmamış, hafif dönük kalmış. Hata 1. basamaktadır. Ayna çizgiye yeniden oturtulup ölçümler yinelenir."),
  dict(t="gorev", no=7, tur="Kasabaya dön", k="Dağdaki aynanın çizimi verilmiştir. Gelme açısını açıölçerle ölçüp yansıyan ışını yere kadar çiziniz.", ciz=kasaba(),
       cev="Yansıyan ışın normalin alt yanında, normalle 25°’lik açı yapar ve meydana iner."),
  dict(t="gorev", no=8, tur="Ne buldum?", k="Ölçtüğünüz açıları ve ışığın ulaştığı yeri yazınız.",
       tablo=dict(yuk=11, bas=["Gelme açısı", "Yansıma açısı", "Işığın ulaştığı yer"], satir=[[("?", "25°"), ("?", "25°"), ("?", "Meydan")]])),
  dict(t="gorev", no=9, tur="Düşün ve öner", k="Güneş gün boyunca gökyüzünde yer değiştirir. Işık hep meydana düşsün diye mühendisler aynaya ne yapmalıdır? Nedenini yazınız.", satir=3,
       cev="Ayna gün boyunca yavaş yavaş döndürülmelidir. Güneş yer değiştirince gelme açısı değişir, yansıma açısı da ona eşit olarak değişir. Ayna sabit kalırsa ışık meydandan kayar. (Rjukan’daki aynaları bilgisayar döndürür.)"),
  dict(t="rubrik", m=[["Plan (1, 2)", "Hipotez ya da değişken yok", "Biri eksik", "Hipotez ve üç değişken doğru"], ["Ölçüm (3, 4)", "İki satırdan az ölçüm", "Ölçümler var, tekrar ya da çizim eksik", "Dört satır, iki tekrar ve çizim tam"], ["Kanıt (5, 6)", "Ölçüme dayanmıyor", "İlişki doğru, kanıt ya da hata açıklaması eksik", "İlişki iki ölçümle kanıtlı, hata bulunmuş"], ["Uygulama (7–9)", "Işın çizilmemiş", "Işın var, açılar eşit değil ya da gerekçe eksik", "Açılar eşit, ışın meydanda, öneri gerekçeli"]]),
 ]],
 ogretmen=[
  ("Hazırlık (10 dk)", ["Siyah kartonlara 2 mm eninde, tabana kadar inen yarığı önceden siz kesiniz.", "Aynanın keskin kenarını bantlayınız. Aynanın arka yüzü sırlıysa arka kenarı çizgiye gelecek biçimde oturtulur.", "2. sayfa %100 ölçekte basılmalıdır.", "Tek küçük ışıklı (LED) fener en ince çizgiyi verir. Fener yarıktan 10–15 cm geride durur."]),
  ("Uygulama", ["10 dk: Metin, 1 ve 2. görev.", "15 dk: Deney, 3 ve 4. görev. Görevler: fener, karton, okuma, kayıt.", "15 dk: 5–9. görev."]),
  ("Beklenen sonuç", "Kırmızı sayılar örnek ölçümdür. Işık çizgisi kalın olduğu için 1°–3° fark olağandır; çizginin ortası okunur."),
  ("Malzeme yoksa", "4. görevdeki kırmızı ölçümleri tahtaya yazınız. Öğrenciler 3. görevde ışınları cetvelle çizer, 5–9. görevleri bu verilerle yapar."),
  ("Hata kaynakları", ["Aynanın çizgiye tam oturmaması ya da öne eğilmesi", "Işığın kırmızı noktaya çarpmaması", "Kalın ışık çizgisinin ortası yerine kenarının okunması"]),
  ("6. görevin açıklaması", "Ayna 5,5° dönerse yansıyan ışın 11° kayar. Bu sayı öğrenciden beklenmez; “fark hep aynı, ayna kaymış” demesi yeterlidir."),
  ("Olası yanılgılar ve sorulacak soru", ["“Açı ayna ile ışın arasında ölçülür.” Sorunuz: Çizimde 0° hangi çizginin üstünde?", "“Işık hep aynı yöne yansır.” Sorunuz: 20° ve 60° için mavi çizgi aynı yerde mi?", "“Ayna büyürse açı değişir.” Sorunuz: Aynanın yalnız kırmızı noktasını kullandık, geri kalanı ne işe yaradı?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Gelen ışığın geçeceği 20°, 40° ve 60° çizgilerini önceden kırmızıyla boyatınız. 7. görevde açıölçeri birlikte yerleştiriniz."),
  ("Zenginleştirme", "Işık fırına düşsün diye aynanın normali hangi yöne dönmelidir? Çizimde denesinler. (Normal aşağıya doğru döner.)"),
  ("Dayanak", "Program FB.6.4.2; bağıntı ve görüntü çizimi yoktur. Rjukan’daki aynalar 2013’te açılmıştır, bilgisayarla Güneş’i izler. 7. görevdeki çizim ve ölçümler kurgudur, ölçekli değildir."),
 ])
