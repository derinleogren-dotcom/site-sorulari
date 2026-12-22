SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def bek(x, ad, h, renk):
    y = 118
    return (f'<rect x="{x-30}" y="{y-h}" width="60" height="{h}" fill="{renk}"/><path d="M{x-34} {y-66}l4 4V{y}h60V{y-62}l4-4" fill="none" stroke="#4a6b80" stroke-width="2"/>'
     f'<path d="M{x} {y-94}V{y-14}" stroke="#777" stroke-width="5"/><path d="M{x} {y-88}V{y-14}" stroke="#fff" stroke-width="2.4"/><circle cx="{x}" cy="{y-13}" r="4.5" fill="#c01f1f"/>'
     f'<path d="M{x-46} {y+2}h92M{x-40} {y+2}l-8 48M{x+40} {y+2}l8 48" stroke="#555" stroke-width="2.4" fill="none"/>'
     f'<path d="M{x} {y+7}q10 10 0 19q-10-9 0-19z" fill="#f29a2e"/><path d="M{x-15} {y+50}q0-17 11-19h8q11 2 11 19z" fill="#cdd9e2" stroke="#4a6b80"/><text x="{x}" y="{y+68}" font-size="13" font-weight="700" text-anchor="middle">{ad}</text>')
DUZENEK = ('<svg viewBox="0 0 620 192" width="150mm"><path d="M20 169H470" stroke="#8a7a55" stroke-width="3"/>' + bek(95, "100 g su", 26, "#bfe0f5") + bek(240, "200 g su", 50, "#bfe0f5") + bek(385, "100 g ayçiçek yağı", 28, "#f6dc7a")
 + '<g font-size="12.5"><text x="482" y="44">Termometre</text><path d="M478 40L392 48" stroke="#555"/><text x="482" y="82">Haznesi dibe</text><text x="482" y="97">değmiyor</text><path d="M478 84L392 104" stroke="#555"/><text x="482" y="138">Aynı büyüklükte</text><text x="482" y="153">üç alev</text><path d="M478 138L394 134" stroke="#555"/></g></svg>')
def grafik(dolu):
    X = lambda t: 60 + t * 120; Y = lambda s: 270 - (s - 10) * 4.5
    s = '<svg viewBox="0 0 600 306" preserveAspectRatio="xMidYMid meet"%s><g stroke="#dcdcdc">' % (' width="112mm"' if dolu else '')
    for v in range(10, 66, 5): s += f'<path d="M60 {Y(v):.0f}H540"/>'
    for t in range(0, 9): s += f'<path d="M{X(t/2):.0f} {Y(65):.0f}V270"/>'
    s += '</g><path d="M60 14V270H548" fill="none" stroke="#333" stroke-width="2"/><g font-size="12.5"><g text-anchor="end">' + "".join(f'<text x="54" y="{Y(v)+4:.0f}">{v}</text>' for v in range(10, 61, 10)) + '</g><g text-anchor="middle">' + "".join(f'<text x="{X(t)}" y="286">{t}</text>' for t in range(5)) + '<text x="300" y="303">Zaman (dakika)</text><text transform="translate(20,142) rotate(-90)">Sıcaklık (°C)</text></g>'
    if dolu:
        for ad, d in (("100 g yağ", (20,30,40,50,60)), ("100 g su", (20,26,32,38,44)), ("200 g su", (20,23,27,30,34))):
            s += '<path d="M' + "L".join(f"{X(i)} {Y(v):.0f}" for i, v in enumerate(d)) + f'" fill="none" stroke="#c01f1f" stroke-width="2.4"/><text x="546" y="{Y(d[-1])+4:.0f}" fill="#c01f1f">{ad}</text>'
    return s + '</g></svg>'
q = lambda *a: [("?", x) for x in a]
E = dict(
 kod="F.8.4.5.1", sinif=8, tur="Deney", baslik="Yağlı Radyatörün Sırrı", bicim="Deney · Grup (4 kişi)", sure="40 dakika",
 kazanim="Isınmanın maddenin cinsine, kütlesine ve/veya sıcaklık değişimine bağlı olduğunu deney yaparak keşfeder.",
 amac="Bir maddeyi ısıtmak için gereken ısının nelere bağlı olduğunu deneyle bulmak ve bir ustanın sorusunu yanıtlamak.",
 istem={"F.8.4.5.1_E4_G1": "Wide 16:9 scene in a small appliance repair shop. In the center on a wooden workbench stands one white portable electric oil-filled radiator heater with seven vertical fins and small wheels, unplugged, its cord coiled. To its LEFT on the bench: one transparent jug filled with golden-yellow oil. To its RIGHT: one transparent jug of the same size filled with clear water. Behind the bench a middle-aged repairman in a blue apron looks from one jug to the other with his hand on his chin, thinking." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.5.1_E4_G1", en=72, metin="<p>Tamirci Şükran Usta iki yeni elektrikli radyatör tasarlıyor. Birincisi fişe takılınca çabuk ısınacak. İkincisi fişten çekildikten sonra odaya uzun süre ısı verecek.</p><p>Radyatörlerin içine yağ mı koymalı, su mu? Ne kadar koymalı? Deneyle karar vereceksiniz.</p>"),
  dict(t="iki", b=[
   dict(t="guv", m=["Ocakları yalnız öğretmen yakar, söndürür ve bardakları kaldırır.", "Isıtma masasına bir adımdan fazla yaklaşmayınız, saçınızı toplayınız.", "Yağın sıcaklığı 60 °C’ye ulaşınca ocağı hemen söndürülür. Yağa su damlatılmaz."]),
   dict(t="mal", ad="Malzemeler (öğretmen masasına bir takım)", m=["Özdeş 3 ispirto ocağı, 3 sacayağı, 3 tel, 3 beherglas (400 mL)", "300 g su, 100 g ayçiçek yağı (oda sıcaklığında)", "3 termometre, 3 karıştırma çubuğu, terazi, süreölçer"])]),
  dict(t="uyaran", metin=f'<div class="cz">{DUZENEK}</div>'),
  dict(t="bas", m=["Beherleri sırayla teraziye koyup sıfırlayınız; 100 g su, 200 g su ve 100 g yağ tartınız.", "Termometreleri dibe değmeyecek biçimde asınız, ilk sıcaklıkları okuyunuz.", "Üç ocak aynı anda yakılır, süreölçer başlatılır. Özdeş alevler eşit sürede eşit ısı verir.", "Öğretmen her sıvıyı kendi çubuğuyla yavaşça karıştırır. Her dakika üç sıcaklığı da okuyunuz.", "4. dakikanın ölçümünden sonra ocaklar söndürülür."]),
  dict(t="gorev", no=1, tur="Hipotez kur", k="4 dakika sonunda sıcaklığı en çok ve en az artacak sıvıyı tahmin edip gerekçenizi yazınız.", satir=3,
       cev="Örnek: En çok 100 g yağ, en az 200 g su ısınır; çünkü su daha zor ısınır ve kütlesi de büyüktür. (Gerekçeli her tahmin kabul edilir, deneyle sınanacaktır.)"),
 ],[
  dict(t="gorev", no=2, tur="Değişkenleri belirle", k="Düzeneğe bakarak iki karşılaştırmanın değişkenlerini yazınız.",
       tablo=dict(yuk=10, gen=["48mm", "", "", ""], bas=["Karşılaştırma", "Bağımsız değişken", "Bağımlı değişken", "Kontrol edilen değişken"], satir=[
        ["100 g su ile 200 g su"] + q("Kütle", "Sıcaklık artışı", "Maddenin cinsi, alev, süre"),
        ["100 g su ile 100 g yağ"] + q("Maddenin cinsi", "Sıcaklık artışı", "Kütle, alev, süre")])),
  dict(t="gorev", no=3, tur="Ölç ve kaydet", k="Sıcaklıkları (°C) tabloya yazınız.",
       tablo=dict(yuk=8.5, gen=["48mm"] + [""] * 5, bas=["Sıvı", "Başlangıç", "1. dakika", "2. dakika", "3. dakika", "4. dakika"], satir=[
        ["100 g su"] + q(20, 26, 32, 38, 44), ["200 g su"] + q(20, 23, 27, 30, 34), ["100 g ayçiçek yağı"] + q(20, 30, 40, 50, 60)])),
  dict(t="gorev", no=4, tur="Grafiğe dök", k="Üç sıvının ölçümlerini aynı grafikte üç renkle gösteriniz. Her çizginin yanına sıvının adını yazınız.", kutu=95, kutu_gizle=1, zemin=grafik(0), cev=grafik(1)),
  dict(t="gorev", no=5, tur="Grafikten süreyi oku", k="Çizgileri izleyerek sıvıların bu sıcaklıklara kaçıncı dakikada ulaştığını yazınız. Uzun süre, daha çok ısı demektir.",
       tablo=dict(yuk=9, bas=["", "100 g yağ, 30 °C", "100 g su, 30 °C", "200 g su, 30 °C", "100 g su, 40 °C"], satir=[["<b>Süre (dakika)</b>"] + q("1", "Yaklaşık 1,7", "3", "Yaklaşık 3,3")])),
 ],[
  dict(t="gorev", no=6, tur="Sonuca ulaş", k="Bir maddeyi ısıtmak için gereken ısı nelere bağlıdır? Her etkeni 5. görevdeki iki süreyi karşılaştırarak açıklayınız.", satir=6,
       cev="Maddenin cinsine: 30 °C’ye ulaşmak için 100 g su (1,7 dk), 100 g yağdan (1 dk) daha çok ısı alır. Kütlesine: 200 g su (3 dk), 100 g sudan (1,7 dk) daha çok ısı alır. Sıcaklık değişimine: 100 g suyu 40 °C’ye çıkarmak (3,3 dk), 30 °C’ye çıkarmaktan (1,7 dk) daha çok ısı ister."),
  dict(t="gorev", no=7, tur="Hata kaynağını bul", k="Başka bir ekip 3. dakikada 100 g yağı 78 °C, 100 g suyu 38 °C ölçmüş. Yağın 4. dakikadaki sıcaklığı ise 62 °C çıkmış. Ekibin yapmış olabileceği hatayı bulup düzeltme yolunu yazınız.", satir=4,
       cev="Isıtma sürerken sıcaklık 78 °C’den 62 °C’ye düşmez. 3. dakikada termometrenin haznesi alevin ısıttığı cam tabana değmiş ya da yağ karıştırılmamış olabilir. Hazne sıvının ortasında tutulmalı, sıvı karıştırılmalı ve ölçüm yinelenmelidir."),
  dict(t="gorev", no=8, tur="Ustaya öneri ver", k="Radyatörlerin ısıtıcıları özdeştir, ikisi de 20 °C’den 60 °C’ye ısınacaktır. Her radyatör için sıvıyı ve miktarı seçip nedenini deney sonucunuzla açıklayınız. Depoda <b>5 kg</b> ve <b>10 kg</b>’lık yağ ile su vardır.",
       tablo=dict(yuk=25, gen=["44mm", "36mm", ""], bas=["Radyatör", "Sıvı ve miktarı", "Neden?"], satir=[
        ["<b>Çabuk ısınan</b>"] + q("5 kg yağ", "Kütlesi küçüktür ve yağı ısıtmak için sudan daha az ısı gerekir; 60 °C’ye en kısa sürede ulaşır."),
        ["<b>Uzun süre ısı veren</b>"] + q("10 kg su", "Isınırken en çok ısıyı bu alır. Aynı sıcaklığa soğurken de odaya en çok ısıyı bu verir.")])),
  dict(t="rubrik", m=[["Plan", "Tahmin ya da değişken yok", "Değişkenlerin bir kısmı doğru", "Gerekçeli tahmin ve bütün değişkenler doğru"], ["Ölçüm ve grafik", "Ölçümler eksik", "Ölçümler tam, grafikte hata var", "Tablo ve üç çizgi doğru"], ["Sonuç", "Ölçüme dayanmıyor", "Bir ya da iki etkeni açıklıyor", "Cins, kütle ve sıcaklık değişimini süreyle açıklıyor"], ["Uygulama", "Seçim gerekçesiz", "Bir radyatör doğru açıklanmış", "İki radyatör de deney sonucuyla açıklanmış"]]),
 ]],
 ogretmen=[
  ("Hazırlık (10 dk)", ["Isıtmayı masanızda tek takımla siz yaparsınız. Gruplar tartma, asma, okuma ve süre tutma işlerini paylaşır.", "Alevlerin boyu eşit olmalı; fitilleri önceden aynı uzunlukta kesiniz.", "Yangın battaniyesi ya da nemli bez hazır bulunur. Yakarken ispirto şişesi masada durmaz."]),
  ("Beklenen sonuç", "Kırmızı sayılar örnek ölçümdür. Alevin gücüne ve beherin kalınlığına göre sayılar değişir, sıra değişmez: yağ en hızlı, 200 g su en yavaş ısınır. Beher de ısındığı için 200 g suyun süresi tam iki kat çıkmaz."),
  ("Malzeme yoksa", "3. görevin kırmızı sayılarını tahtaya yazınız; 4–8. görevler bu sayılarla tamamlanır."),
  ("Hata kaynakları", ["Haznenin cam tabana değmesi", "Sıvıların karıştırılmaması", "Alevlerin eşit olmaması", "Başlangıç sıcaklıklarının farklı olması"]),
  ("Olası yanılgılar ve sorulacak soru", ["“Yağ daha çok ısındı, demek ki daha çok ısı aldı.” Sorunuz: Üç alev aynı sürede ne kadar ısı verdi?", "“Isı ile sıcaklık aynı şeydir.” Sorunuz: 200 g su ile 100 g su eşit ısı aldı, sıcaklıkları neden farklı?", "“Çabuk ısınan madde uzun süre sıcak kalır.” Sorunuz: Soğurken geri vereceği ısı ne kadar?"]),
  ("Bilgi notu", "Gerçek radyatörlerde yağ kullanılmasının başlıca nedeni suyun kaynaması, donması ve metali paslandırmasıdır. Yağ yanmaz, içeride dolaşır. Radyatörün içi evde açılmaz."),
  ("Atık ve temizlik", "Yağ soğuyunca kendi şişesine süzülür, sonraki deneyde kullanılır; lavaboya dökülmez, atık yağ kutusuna verilir."),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "5. görevde 30 °C’den yatay bir çizgi çizdirip çizgilerle kesiştiği yerden aşağı indiriniz."),
  ("Zenginleştirme", "4 dakika sonunda ocaklar söndükten sonra da ölçüm alıp hangi sıvının daha yavaş soğuduğunu incelesinler."),
  ("Dayanak", "Program F.8.4.5.1. Usta ve ölçümler kurgudur; örnek sayılar suyun ve ayçiçek yağının öz ısılarına uygun hazırlanmıştır."),
 ])
