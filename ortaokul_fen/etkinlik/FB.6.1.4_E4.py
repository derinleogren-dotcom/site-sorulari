SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
UST = '''<svg viewBox="0 0 700 262" width="170mm"><path d="M70 131L560 45V217z" fill="#fff6cf"/><rect x="18" y="116" width="42" height="30" rx="4" fill="#666"/><path d="M60 112h12v38H60z" fill="#ffd24a" stroke="#8a6d00"/><text x="44" y="170" font-size="13" text-anchor="middle">Fener</text>
<circle cx="560" cy="131" r="92" fill="none" stroke="#666" stroke-width="1.6" stroke-dasharray="6 5"/><circle cx="560" cy="131" r="32" fill="#8cc3e6" stroke="#2f6f9c" stroke-width="2"/><text x="560" y="136" font-size="13" text-anchor="middle">Dünya</text>
<g fill="#fff" stroke="#333" stroke-width="2"><circle cx="468" cy="131" r="11"/><circle cx="560" cy="39" r="11"/><circle cx="652" cy="131" r="11"/><circle cx="560" cy="223" r="11"/></g><g font-size="13" font-weight="700" text-anchor="middle"><text x="468" y="136">1</text><text x="560" y="44">2</text><text x="652" y="136">3</text><text x="560" y="228">4</text></g>
<path d="M76 200H556m-474-5l-7 5 7 5m468-10l7 5-7 5" fill="none" stroke="#c01f1f" stroke-width="1.6"/><path d="M560 163v32" stroke="#c01f1f" stroke-dasharray="3 3"/><text x="300" y="219" font-size="13" fill="#c01f1f" text-anchor="middle">1,5 metre</text>
<path d="M568 105L620 66" stroke="#c01f1f" stroke-width="1.6"/><text x="636" y="58" font-size="13" fill="#c01f1f">20 cm</text><text x="200" y="40" font-size="13">Yukarıdan görünüş (küçültülmüş çizim)</text></svg>'''
YAN = '''<svg viewBox="0 0 700 170" width="166mm"><defs><marker id="k" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0L8 4L0 8z" fill="#e39a1b"/></marker></defs>
<circle cx="50" cy="85" r="34" fill="#ffd24a" stroke="#e39a1b" stroke-width="2"/><text x="50" y="138" font-size="13" text-anchor="middle">Güneş</text><path d="M92 85H680" stroke="#e39a1b" stroke-width="1.6" stroke-dasharray="7 5"/><path d="M100 72h60" stroke="#e39a1b" stroke-width="2.4" marker-end="url(#k)"/>
<path d="M325 122L555 48" stroke="#666" stroke-width="1.8"/><circle cx="440" cy="85" r="24" fill="#8cc3e6" stroke="#2f6f9c" stroke-width="2"/><text x="440" y="90" font-size="12" text-anchor="middle">Dünya</text><circle cx="325" cy="122" r="8" fill="#ddd" stroke="#333" stroke-width="1.6"/><circle cx="555" cy="48" r="8" fill="#ddd" stroke="#333" stroke-width="1.6"/><text x="325" y="148" font-size="13" text-anchor="middle">Ay</text><text x="555" y="32" font-size="13" text-anchor="middle">Ay, iki hafta sonra</text><text x="600" y="104" font-size="13">Işığın doğrultusu</text><text x="350" y="166" font-size="12">Yandan görünüş. Eğim, kolay görünsün diye büyütülmüştür.</text></svg>'''
E = dict(
 kod="FB.6.1.4", sinif=6, tur="Model yapımı", baslik="Karagöz’ün Günü Neden Karardı?", bicim="Model yapımı · Grup (4 kişi)", sure="40 dakika",
 kazanim="Güneş ve Ay tutulması ile ilgili bilimsel model oluşturabilme",
 amac="Güneş ve Ay tutulmasını gösteren bir model yapmak, sonra modeli yeni bir bilgiyle yenilemek.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.1.4_E4_G1", en=80, metin="<p>Gölge oyunu ustası Cemal Bey yeni bir oyun yazıyor. Oyunda Karagöz’ün kentinde öğle vakti gün kararıyor. Hacivat ise aynı anda başka bir kentte Güneş’i görüyor.</p><p>Cemal Bey sahneyi doğru kurmak için sizden çalışan bir model istiyor.</p>"),
  dict(t="iki", b=[
   dict(t="guv", m=["Feneri kimsenin gözüne tutmayınız.", "Işıklar kapanmadan önce çantaları yerden kaldırınız.", "Bu iş Güneş ışığıyla yapılmaz; Güneş’e bakılmaz."]),
   dict(t="mal", m=["1 el feneri, onu yükseltmek için kitaplar", "8 cm çapında top: buruşturulmuş eski gazete ve bant", "2 cm çapında top: oyun hamuru", "1 karton bardak, 1 pipet, cetvel, 2 küçük kâğıt figür"])]),
  dict(t="gorev", no=1, tur="Modelini öner", k="Güneş, Dünya ve Ay’ı hangi malzemeyle göstereceksiniz? Seçiminizin nedenini yazınız.",
       tablo=dict(yuk=11, gen=["30mm", "52mm", ""], bas=["Gök cismi", "Modeldeki malzeme", "Neden uygun?"], satir=[
        ["Güneş", ("?", "El feneri"), ("?", "Kendisi ışık yayar.")],
        ["Dünya", ("?", "8 cm’lik gazete topu"), ("?", "Ay’dan büyüktür, ışık yaymaz.")],
        ["Ay", ("?", "2 cm’lik hamur top"), ("?", "Dünya’dan küçüktür (çapı yaklaşık dörtte biri), ışık yaymaz.")]])),
  dict(t="gorev", no=2, tur="Hipotez kur", k="Güneş tutulması için Ay nerede olmalı? “Ay, … olursa …” diye başlayan bir cümle yazınız.", satir=2,
       cev="Ay, Güneş ile Dünya’nın arasında olursa gölgesi Dünya’ya düşer. (Yanlış tahmin de modelle sınanacağı için kabul edilir.)"),
  dict(t="bas", m=["Gazete topunu bardağın üstüne oturtunuz. Topun ortası masadan yaklaşık 12 cm yüksekte olsun.", "Feneri 1,5 metre uzağa koyunuz. Kitaplarla topun ortasıyla aynı yüksekliğe getiriniz.", "Hamur topu pipete geçiriniz. Pipeti elinizle dik tutunuz; hamur topun yüksekliği de 12 cm olsun.", "Işıkları kapatınız, feneri yakınız.", "Hamur topu sırayla 1, 2, 3 ve 4 numaralı yerlere getiriniz. Elinizi ışığın önüne sokmayınız."]),
 ],[
  dict(t="uyaran", metin=f'<div class="cz">{UST}</div>'),
  dict(t="gorev", no=3, tur="Gözle ve kaydet", k="Her yerde gölgeyi arayınız. Gördüğünüzü tabloya yazınız.",
       tablo=dict(yuk=12, gen=["22mm", "50mm", "56mm", ""], bas=["Ay’ın yeri", "Dünya topunda gölge var mı?", "Ay topu aydınlık mı?", "Bu durumun adı"], satir=[
        ["1", ("?", "Var; küçük, koyu bir benek"), ("?", "Dünya’ya bakan yüzü karanlık"), ("?", "Güneş tutulması")],
        ["2", ("?", "Yok"), ("?", "Fenere bakan yarısı aydınlık"), ("?", "Tutulma yok")],
        ["3", ("?", "Yok"), ("?", "Hayır, Dünya’nın gölgesinde kaldı"), ("?", "Ay tutulması")],
        ["4", ("?", "Yok"), ("?", "Fenere bakan yarısı aydınlık"), ("?", "Tutulma yok")]])),
  dict(t="gorev", no=4, tur="Sahneyi kur", k="Karagöz ile Hacivat’ı Dünya topunun fenere bakan yüzüne 4 cm arayla yapıştırınız. Ay’ı, gölgesi Karagöz’ün üstüne düşünceye kadar oynatıp gördüğünüzü daireye çiziniz.", kutu=48,
       zemin='<svg viewBox="0 0 400 130" preserveAspectRatio="xMidYMid meet"><circle cx="200" cy="65" r="58" fill="#eef7fc" stroke="#2f6f9c" stroke-width="2"/><g fill="#444"><circle cx="177" cy="56" r="4"/><path d="M173 61h8l3 14h-14z"/><circle cx="225" cy="56" r="4"/><path d="M221 61h8l3 14h-14z"/></g><g font-size="11"><text x="60" y="68">Karagöz</text><text x="290" y="68">Hacivat</text></g><path d="M108 65H164M284 65H238" stroke="#888"/></svg>',
       cev="Gölge küçük bir benektir; Karagöz’ün üstünü örter, Hacivat aydınlıkta kalır."),
  dict(t="gorev", no=5, tur="Sonuca ulaş", k="Karagöz karanlıktayken Hacivat Güneş’i nasıl görebiliyor? Modelinizdeki gölgenin büyüklüğüyle açıklayınız.", satir=3,
       cev="Ay küçük olduğu için gölgesi Dünya’nın yalnız küçük bir bölümüne düşer. Hacivat bu gölgenin dışındadır, Güneş’in ışığı ona ulaşır."),
 ],[
  dict(t="uyaran", metin=f"<p><b>Yeni bilgi:</b> Ay, Dünya’nın çevresinde yaklaşık bir ayda dolanır. Yolu, ışığın doğrultusuna göre biraz eğiktir. Bu yüzden çoğu ay ışığın doğrultusunun üstünden ya da altından geçer.</p><div class='cz'>{YAN}</div>"),
  dict(t="gorev", no=6, tur="Modelini yenile", k="Hamur topu pipette 6 cm yukarı kaydırınız. 1 ve 3 numaralı yerlerde yeniden deneyip sonuçları karşılaştırınız.",
       tablo=dict(yuk=11, gen=["22mm", "", ""], bas=["Ay’ın yeri", "İlk model (aynı yükseklikte)", "Yenilenen model (6 cm yukarıda)"], satir=[
        ["1", ("?", "Gölge Dünya’ya düştü."), ("?", "Gölge Dünya’nın üstünden geçti, düşmedi.")],
        ["3", ("?", "Ay gölgeye girdi."), ("?", "Ay gölgenin üstünde, aydınlık kaldı.")]])),
  dict(t="gorev", no=7, tur="Oyun için replik yaz", k="Karagöz, “Ay her ay dönüyor, neden her ay gün kararmıyor?” diye soruyor. Hacivat’ın yanıtını yazınız.", satir=3,
       cev="Örnek: “Karagöz’üm, Ay’ın yolu biraz eğiktir. Çoğu ay Güneş ile Dünya’nın arasına tam girmez, gölgesi Dünya’ya değmeden geçer.”"),
  dict(t="gorev", no=8, tur="Hata kaynağını bul", k="Bir grup 1 numaralı yerde gölgeyi göremedi. Bu grubun yapmış olabileceği iki hatayı yazınız.", satir=2,
       cev="Hamur topu, fener ile Dünya topundan farklı yükseklikte tutmuş olabilir. Oda yeterince karanlık olmayabilir; el ışığı kesmiş olabilir."),
  dict(t="gorev", no=9, tur="Modelin sınırı", k="Modelinizin gerçeğe uymayan bir yönünü bulup yazınız.", satir=2,
       cev="Örnek: Fener Dünya topundan küçüktür, gerçekte Güneş Dünya’dan çok büyüktür. Uzaklıklar gerçeğe göre çok kısadır."),
  dict(t="rubrik", m=[["Model önerisi", "Cisimler karışık", "Cisimler doğru, neden eksik", "Cisimler ve nedenler doğru"], ["Gözlem ve kayıt", "1–2 satır doğru", "3 satır doğru", "Dört satır doğru"], ["Modeli yenileme", "Model değişmemiş", "Değişmiş, sonuç yazılmamış", "Değişmiş, iki sonuç karşılaştırılmış"], ["Açıklama", "Gölgeden söz edilmemiş", "Gölge var, neden eksik", "Diziliş ve gölge birlikte açıklanmış"]]),
 ]],
 istem={"FB.6.1.4_E4_G1": "Traditional Turkish shadow puppet theatre seen from the front in a dim room. A wide glowing white cloth screen fills the middle of the picture. On the screen are exactly two colourful flat leather shadow puppets in profile, facing each other: on the left Karagöz with a round black beard, a big round hat and one long arm raised toward the sky; on the right Hacivat with a pointed beard and a tall pointed hat, standing calmly. The left half of the screen sky above Karagöz is dark blue with one black disk that has a thin bright ring around it. The right half of the screen sky above Hacivat is light yellow with one bright full sun. In front of the screen, at the bottom, the backs of the heads of five spectators are visible as dark shapes." + SON},
 ogretmen=[
  ("Süreç bileşenleri", "a) Model önerme (1–5. görev). b) Modeli yeni kanıtla yenileme (6–9. görev)."),
  ("Uygulama", ["10 dk: metin, 1 ve 2. görev, kurulum.", "15 dk: karanlıkta 3, 4 ve 6. görevin gözlemleri birlikte yapılır.", "15 dk: ışıkta 5, 7, 8 ve 9. görev yazılır."]),
  ("Hazırlık", ["Gazete topları ve hamur topları önceden yapılırsa süre rahatlar.", "Camları iyice karartınız. En iyi sonuç küçük, tek lambalı fenerle alınır; ışığı ayarlanan fener en dar demete getirilir.", "Pipet kaygan gelirse hamur topun altına küçük bir bant sarınız."]),
  ("Beklenen sonuç", "Bu ölçülerde Ay topunun koyu gölgesi yaklaşık 2 cm’dir. 6 cm yükseltme, gölgeyi Dünya topunun dışına çıkarmaya yeter."),
  ("Malzeme yoksa", "Öğretmen sürümündeki kırmızı kayıtları tahtaya yazınız; öğrenciler 4. görevi çizerek, ötekileri bu kayıtlarla tamamlar."),
  ("Kabul edilen farklı yanıtlar", ["3. görev, 1. yer: “Ay’ın bize bakan yüzü görünmüyor” da doğrudur.", "9. görev: Atmosferin olmaması, cisimlerin dönmemesi, Ay’ın elle tutulması."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Ay tutulmasında Ay ortadadır.” Sorunuz: Ay hangi numarada karardı, ortada ne vardı?", "“Güneş tutulunca bütün Dünya kararır.” Sorunuz: Hacivat’ın yüzü neden aydınlık?", "“Her ay iki tutulma olur.” Sorunuz: Topu yükseltince gölge nereye gitti?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Atık ve temizlik", "Gazete topları ve bardaklar yeniden kullanılmak üzere saklanır. Hamur kapalı kaba konur."),
  ("Destek", "Üç üyeye Güneş, Dünya ve Ay rolü verip dizilişi önce ayakta canlandırınız."),
  ("Zenginleştirme", "Ay topunu Dünya topuna yaklaştırıp uzaklaştırarak gölgenin büyüklüğünü izlesinler."),
  ("Dayanak", "Program FB.6.1.4. Cemal Bey ve oyunu kurgudur. Ay’ın yolunun eğikliği gerçekte yaklaşık 5 derecedir."),
 ])
