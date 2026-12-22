SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def duzenek():
    s = '<svg viewBox="0 0 640 158" width="178mm"><rect x="20" y="126" width="600" height="10" fill="#c9a77a" stroke="#8a6230"/><g font-size="13.5" text-anchor="middle">'
    for i, (r, ad) in enumerate((("#2b2b2b", "Siyah zarf"), ("#d43a2f", "Kırmızı zarf"), ("#ffffff", "Beyaz zarf"))):
        x = 110 + i * 165; s += f'<rect x="{x}" y="74" width="92" height="52" rx="3" fill="{r}" stroke="#444" stroke-width="1.6"/><path d="M{x+46} 24V92" stroke="#7a8b95" stroke-width="7" stroke-linecap="round"/><rect x="{x+33}" y="14" width="26" height="18" rx="3" fill="#dfe9ee" stroke="#555"/><text x="{x+46}" y="153">{ad}</text>'
    return s + '<text x="66" y="34">Termometre</text><path d="M104 30H140" stroke="#555"/></g><g stroke="#e8a21c" stroke-width="3" fill="none"><path d="M618 14L580 48m2-12l-2 12 12-2M622 44L584 78m2-12l-2 12 12-2"/></g><text x="548" y="26" font-size="13.5" fill="#9a5d00" text-anchor="middle">Işık</text></svg>'
def eksen():
    s = '<svg viewBox="0 0 560 240" preserveAspectRatio="xMidYMid meet"><g stroke="#dcdcdc">' + "".join(f'<path d="M60 {200-i*18}H520"/>' for i in range(10)) + "".join(f'<path d="M{60+i*150} 26V200"/>' for i in range(4))
    return s + '</g><path d="M60 22V200H526" fill="none" stroke="#333" stroke-width="2"/><g font-size="13"><text x="12" y="15">Sıcaklık (°C)</text>' + "".join(f'<text x="{60+i*150}" y="217" text-anchor="middle">{i*3}</text>' for i in range(4)) + '<text x="290" y="235" text-anchor="middle">Süre (dakika)</text></g></svg>'
E = dict(
 kod="FB.6.4.4", sinif=6, tur="Deney", baslik="Siyah Uğur Böceğinin Sırrı", bicim="Deney · Grup (4 kişi)", sure="40 dakika",
 kazanim="Işığın madde ile etkileşimi sonucunda soğurulabileceğini bilimsel olarak gözlemleyebilme",
 amac="Işık farklı renkteki yüzeylere çarpınca neler olduğunu gözlemek ve sıcaklık ölçerek kanıtlamak.",
 istem={"FB.6.4.4_E4_G1": "Close-up of a garden on a cool sunny early morning. Two ladybirds of the same size sit side by side on one large green leaf with dew drops, both lit by the same low sunlight. LEFT ladybird: glossy black wing cases with exactly two large red spots; its wing cases are open and its thin wings are spread, just taking off. RIGHT ladybird: bright red wing cases with exactly two small black spots; it still sits still on the leaf with closed wing cases and its legs tucked in. Soft blurred garden background." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.4.4_E4_G1", en=84, metin="<p>İki noktalı uğur böceğinin bazıları kırmızı, bazıları siyahtır. Böcekler serin havada zor hareket eder; önce ısınmaları gerekir. Araştırmacılar iki böceği aynı ışığın altına koyup vücut sıcaklıklarını ölçtü. Siyah böcek daha çabuk ısındı.</p><p>Siz de renkli kâğıt zarflarla bu araştırmayı yapacaksınız.</p>"),
  dict(t="iki", b=[
   dict(t="guv", m=["Güneş’e doğrudan bakmayınız.", "Lamba kullanılırsa lambayı öğretmen yakar, söndürür. Lambaya dokunmayınız.", "Cam termometre kullanmayınız; dijital olanı seçiniz."]),
   dict(t="mal", m=["Mat fon kartonundan 3 eş zarf: siyah, kırmızı, beyaz (10 × 10 cm)", "3 dijital termometre, süreölçer", "1 el feneri, 1 beyaz kâğıt", "Siyah, kırmızı ve mavi kalem"])]),
  dict(t="gorev", no=1, tur="Hipotez kur", k="Üç zarf aynı ışıkta beklerse hangisi en çok, hangisi en az ısınır? Tahmininizi nedeniyle yazınız.", satir=2,
       cev="Örnek: En çok siyah, en az beyaz zarf ısınır. Çünkü siyah, ışığın çoğunu tutar; beyaz, çoğunu geri yansıtır. (Başka tahminler de deneyle sınanır.)"),
  dict(t="bas", m=["Loş bir yerde feneri 10 cm’den siyah zarfa tutunuz. Zarfın yanına dik tuttuğunuz beyaz kâğıdın ne kadar aydınlandığına bakınız.", "Aynı işi kırmızı ve beyaz zarfla yapıp 3. görevi doldurunuz.", "Termometreleri zarflara yerleştiriniz. Hepsi aynı sıcaklığı gösterene kadar gölgede bekleyiniz.", "Zarfları güneş alan bir yere, yan yana ve aynı yöne bakacak biçimde koyunuz.", "0, 3, 6 ve 9. dakikada üç sıcaklığı da okuyunuz."]),
  dict(t="uyaran", metin=f'<div class="cz">{duzenek()}</div>'),
 ],[
  dict(t="gorev", no=2, tur="Değişkenleri belirle", k="İşlem basamaklarına bakarak tabloyu doldurunuz.",
       tablo=dict(yuk=11, bas=["Neyi değiştirdik? (bağımsız)", "Neyi ölçtük? (bağımlı)", "Neyi aynı tuttuk? (kontrol edilen)"], satir=[[("?", "Zarfın rengi"), ("?", "Sıcaklık"), ("?", "Zarfın büyüklüğü, kâğıt türü, ışık, süre")]])),
  dict(t="gorev", no=3, tur="Işığı izle", k="Fenerin ışığı zarftan yansıyıp beyaz kâğıdı ne kadar aydınlattı? Çok, orta ya da az yazınız.",
       tablo=dict(yuk=9, bas=["", "Siyah zarf", "Kırmızı zarf", "Beyaz zarf"], satir=[["<b>Yansıyan ışık</b>", ("?", "Az"), ("?", "Orta"), ("?", "Çok")]])),
  dict(t="gorev", no=4, tur="Ölç ve kaydet", k="Sıcaklıkları yazınız. Son sütunda 9. dakikadan 0. dakikayı çıkarınız.",
       tablo=dict(yuk=9, bas=["Sıcaklık (°C)", "0. dakika", "3. dakika", "6. dakika", "9. dakika", "Artış"], satir=[
        ["<b>Siyah</b>", ("?", "24"), ("?", "31"), ("?", "36"), ("?", "39"), ("?", "15")], ["<b>Kırmızı</b>", ("?", "24"), ("?", "28"), ("?", "31"), ("?", "33"), ("?", "9")], ["<b>Beyaz</b>", ("?", "24"), ("?", "26"), ("?", "28"), ("?", "29"), ("?", "5")]])),
  dict(t="gorev", no=5, tur="Grafiğe dök", k="Üç zarf için üç çizgi çiziniz: siyah zarf siyah, kırmızı zarf kırmızı, beyaz zarf mavi. Sıcaklık eksenine sayıları yerleştiriniz.", kutu=76, zemin=eksen(), kutu_gizle=1,
       cev="Üç çizgi aynı noktadan (24 °C) başlar ve yükselir. En üstte siyah, ortada kırmızı, en altta beyaz zarfın çizgisi vardır. Eksende her aralık 2 °C alınabilir."),
  dict(t="gorev", no=6, tur="Sonuca ulaş", k="3 ve 4. görevi birlikte düşününüz. Siyah zarfa gelen ışığın çoğuna ne oldu? İki kanıt yazınız.", satir=4,
       cev="Siyah zarf ışığın çoğunu soğurdu. 1. kanıt: Fener tutunca siyah zarftan az ışık yansıdı. 2. kanıt: Siyah zarf 15 °C, beyaz zarf 5 °C ısındı. Soğurulan ışık maddeyi ısıtır."),
 ],[
  dict(t="gorev", no=7, tur="Hata kaynağını bul", k="Bir grupta siyah zarf, beyaz zarftan daha az ısındı. Deneyde yapılmış olabilecek iki hatayı yazınız.", satir=4,
       cev="Örnek: Siyah zarfa gölge düşmüştür. Siyah zarf ışığa başka yönde konmuştur. Zarflar başta aynı sıcaklıkta değildir. Termometre zarftan dışarı çıkmıştır."),
  dict(t="gorev", no=8, tur="Uğur böceğine dön", k="Siyah ve kırmızı uğur böceği yan yana duruyor. Her durumda hangisinin işi daha kolay? Nedenini de yazınız.",
       tablo=dict(yuk=20, gen=["56mm", "36mm", ""], bas=["Durum", "Hangisi?", "Neden?"], satir=[
        ["Serin ama güneşli bir sabah", ("?", "Siyah"), ("?", "Işığın daha çoğunu soğurur, çabuk ısınır ve erken harekete geçer.")],
        ["Çok sıcak, güneşli bir öğle", ("?", "Kırmızı"), ("?", "Daha az ışık soğurur; aşırı ısınma tehlikesi daha azdır.")],
        ["Karanlık bir gece", ("?", "Fark olmaz"), ("?", "Işık yoktur, soğurulacak ışık da yoktur.")]])),
  dict(t="gorev", no=9, tur="Sen tasarla", k="Bahçedeki böcekler için serin kalan bir “böcek oteli” çiziniz. Dış yüzünün rengini ve o rengi seçme nedeninizi yanına yazınız.", kutu=62, kutu_gizle=1,
       cev="Dış yüzü beyaz ya da açık renkli bir kutu. Gerekçe: Açık renkli yüzey ışığın çoğunu yansıtır, azını soğurur; otelin içi daha az ısınır. Gölgelik eklemek de doğru bir çözümdür."),
  dict(t="rubrik", m=[["Plan (1, 2)", "Tahmin ya da değişken yok", "Biri eksik", "Gerekçeli tahmin ve değişkenler tam"], ["Ölçüm (3–5)", "Ölçümler eksik", "Ölçümler var, grafik eksik", "Tablolar ve grafik tam"], ["Sonuç (6, 7)", "Kanıt yok", "Bir kanıt ya da bir hata var", "Soğurma iki kanıtla açıklanmış, iki hata yazılmış"], ["Uygulama (8, 9)", "Nedeni yazılmamış", "Nedenlerin bir kısmı doğru", "Seçimler soğurma ve yansımayla gerekçeli"]]),
 ]],
 ogretmen=[
  ("Hazırlık (10 dk)", ["Zarfları aynı gramajda mat fon kartonundan önceden hazırlayınız.", "En iyi yer, güneş alan pencere önü ya da bahçedir. Rüzgâr sonucu bozar.", "Hava kapalıysa akkor ya da halojen lambayı üç zarfa eşit uzaklıkta (30 cm) siz kurunuz; sıcak lambaya kimse dokunmaz. Soğuk yanan LED lamba zarfları yeterince ısıtmaz.", "Lamba kullanacaksanız kartonları önceden deneyiniz; bazı siyah boyalar lambanın ısıtan ışınlarını iyi soğurmaz."]),
  ("Uygulama", ["8 dk: Metin, 1 ve 2. görev.", "15 dk: Fener gözlemi ve ölçüm. Bekleme sırasında grafiğin eksenleri hazırlanır.", "17 dk: 5–9. görev. Süre yetmezse 9. görev eve verilir."]),
  ("Beklenen sonuç", "Kırmızı sayılar örnek ölçümdür. Güneşin gücüne göre sayılar değişir; en çok siyah, en az beyaz zarf ısınır."),
  ("Malzeme yoksa", "3 ve 4. görevdeki kırmızı verileri tahtaya yazınız; 5–9. görevler bu verilerle yapılır."),
  ("Hata kaynakları", ["Zarflardan birine gölge düşmesi", "Zarfların Güneş’e farklı eğimle durması", "Başlangıç sıcaklıklarının farklı olması", "Termometre ucunun kâğıda değmesi ya da dışarı çıkması"]),
  ("Olası yanılgılar ve sorulacak soru", ["“Siyah kendiliğinden sıcaktır.” Sorunuz: Zarflar gölgedeyken sıcaklıkları kaçtı?", "“Beyaz hiç ışık soğurmaz.” Sorunuz: Beyaz zarfın sıcaklığı neden biraz arttı?", "“Soğurulan ışık yok olur.” Sorunuz: Siyah zarfı ne ısıttı?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Yalnız siyah ve beyaz zarfla çalıştırınız. 6. görevde “Az yansıttı, demek ki çok …” cümlesini tamamlatınız."),
  ("Zenginleştirme", "Dördüncü zarfı yarısı siyah, yarısı beyaz yapıp sonucu önce tahmin etsinler, sonra ölçsünler."),
  ("Dayanak", "Program FB.6.4.4. Siyah biçimin kırmızıdan daha hızlı ısındığını Brakefield ve Willmer (1985) iki noktalı uğur böceğinde ölçmüştür. Zarf ölçümleri kurgudur."),
 ])
