SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def pip(x1, y1, x2, y2): return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#2f7fb8" stroke-width="11"/><path d="M{x1} {y1}L{x2} {y2}" stroke="#bfe0f3" stroke-width="7"/>'
om = "".join(f'<rect x="191" y="{74+i*17}" width="18" height="9" fill="#bfe0f3" stroke="#2f7fb8" stroke-width="1.6"/>' + (f'<rect x="190" y="{84+i*17}" width="20" height="6" rx="2" fill="#f3d34a" stroke="#a88a12"/>' if i < 5 else "") for i in range(6))
MOD = f'''<svg viewBox="0 0 640 262" width="180mm"><g font-size="13"><path d="M200 60V176M200 84L112 118M200 84L288 118M200 172L176 246M200 172L224 246" stroke="#b03a78" stroke-width="4" fill="none"/>
{pip(186,90,156,101)}{pip(142,107,114,117)}{pip(214,90,244,101)}{pip(258,107,286,117)}{pip(196,184,188,208)}{pip(184,220,178,240)}{pip(204,184,212,208)}{pip(216,220,222,240)}{om}
<circle cx="200" cy="40" r="27" fill="#f6e3c5" stroke="#8a6230" stroke-width="2"/><path d="M200 13C194 24 206 32 200 40C194 48 206 58 200 67" fill="none" stroke="#8a6230" stroke-width="2"/><path d="M160 246q16-14 32 0zM208 246q16-14 32 0z" fill="#d97b4a" stroke="#8a4320" stroke-width="1.6"/>
<g stroke="#555" stroke-width="1.2" fill="none"><path d="M228 34H330M212 86L330 72M210 122L330 112M251 104L330 150M212 196L330 190M242 240H330"/></g><text x="336" y="38">Bantla birleştirilmiş iki karton yarım daire</text><text x="336" y="76">Pipet halkaları (1 cm)</text><text x="336" y="116">Sünger parçaları</text><text x="336" y="154">Telin açık kalan yeri</text><text x="336" y="194">Uzun pipetler</text><text x="336" y="244">Oyun hamurundan ayak</text></g></svg>'''
E = dict(
 kod="FB.5.3.3", sinif=5, tur="Model yapımı", baslik="Hamur Kahramanın İskeleti", bicim="Model yapımı · Grup (4 kişi)", sure="40 dakika",
 kazanim="Destek ve hareket sistemine ait yapıları sınıflandırabilme",
 amac="Ayakta duran ve bükülen bir iskelet modeli yapmak, destek ve hareket sistemindeki yapıları sınıflandırmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.5.3.3_E4_G1", en=86, metin="<p>Bazı çizgi filmlerin kahramanları gerçek hamurdandır. Sanatçı kahramanı azıcık kıpırdatır, fotoğrafını çeker, yeniden kıpırdatır. Bir saniyelik film için 12 ya da 24 fotoğraf gerekir.</p><p>Yalnız hamurdan yapılan kahraman ise çok geçmeden çöker. Bu yüzden sanatçılar hamurun içine bir iskelet koyar. O iskeleti bugün siz yapacaksınız.</p>"),
  dict(t="gorev", no=1, tur="Kendi vücudunda ara", k="Söylenen yeri elinizle tutup hareket ettirmeyi deneyiniz. “Çok”, “az” ya da “hiç” yazınız.",
       tablo=dict(yuk=9, gen=["40mm", "24mm", "24mm", "", ""], bas=["", "Diziniz", "Dirseğiniz", "Beliniz (tek bir omur arası)", "Alnınızla başınızın tepesi arası"], satir=[["<b>Ne kadar oynuyor?</b>", ("?", "Çok"), ("?", "Çok"), ("?", "Az"), ("?", "Hiç")], ["<b>Eklemin çeşidi</b>", ("?", "Oynar"), ("?", "Oynar"), ("?", "Yarı oynar"), ("?", "Oynamaz")]])),
  dict(t="iki", b=[
   dict(t="guv", m=["Telin ucunu yüzünüzden uzak tutunuz; sivri uçları içe kıvırınız.", "Küt uçlu makası oturarak kullanınız.", "Sünger ve hamur ağza alınmaz."]),
   dict(t="mal", m=["3 şönil tel (30 cm), 4 kalın pipet", "1 küçük bulaşık süngeri, 1 avuç oyun hamuru", "10 cm × 10 cm karton, bant", "Küt uçlu makas, cetvel"])]),
  dict(t="kart", k=3, m=[("1. ölçüt · Destek", [("Model", "Tek başına 10 saniye ayakta durur.")]), ("2. ölçüt · Hareket", [("Model", "Dirseği ve dizi rahatça bükülür.")]), ("3. ölçüt · Fark", [("Model", "Beli azıcık eğilir, kafası hiç oynamaz.")])]),
  dict(t="uyaran", metin=f'<div class="cz">{MOD}</div>'),
 ],[
  dict(t="bas", m=["Pipetten 6 tane 1 cm’lik halka kesiniz. Süngerden 5 küçük parça kesiniz.", "Bir teli ikiye katlayınız. Tele bir halka, bir sünger sırasıyla dizip <b>omurgayı</b> yapınız.", "İkinci teli omurganın üstüne kollar için, üçüncü teli altına bacaklar için dolayınız.", "Kollara ve bacaklara ikişer pipet (kol 3 cm, bacak 4 cm) geçiriniz. Aralarında 1 cm tel açık kalsın.", "Kartondan iki yarım daire kesip bantlayınız; <b>kafatasını</b> omurgaya bantlayınız.", "Ayakları hamura oturtunuz."]),
  dict(t="gorev", no=2, tur="Modeli çöz", k="Modeldeki her parça vücuttaki hangi yapının yerini tutuyor? Tabloyu doldurunuz.",
       tablo=dict(yuk=10.5, gen=["62mm", "", ""], bas=["Modeldeki parça", "Vücuttaki yapı", "Çeşidi"], satir=[
        [("o", "Bacaktaki uzun pipet"), ("o", "Uyluk kemiği"), ("o", "Uzun kemik")],
        ["Karton yarım daire", ("?", "Kafatası kemiği"), ("?", "Yassı kemik")], ["Omurgadaki pipet halkası", ("?", "Omur"), ("?", "Kısa kemik")], ["Dizde açık kalan tel", ("?", "Diz eklemi"), ("?", "Oynar eklem")], ["Halkaların arasındaki sünger", ("?", "Omurlar arasındaki kıkırdak"), ("?", "Yarı oynar eklem yeri")], ["İki kartonun bantlandığı yer", ("?", "Kafatası eklemi"), ("?", "Oynamaz eklem")]])),
  dict(t="gorev", no=3, tur="Sına ve düzelt", k="Modelinizi üç ölçüte göre deneyiniz. Tutmayan ölçüt için yaptığınız değişikliği yazınız.",
       tablo=dict(yuk=16, gen=["46mm", "30mm", ""], bas=["Ölçüt", "İlk denemede tuttu mu?", "Değişikliğimiz"], satir=[
        ["10 saniye ayakta durma", ("?", "Hayır"), ("?", "Örnek: Hamur ayakları genişlettik.")], ["Dirsek ve diz bükülmesi", ("?", "Evet"), ("?", "Örnek: Değişiklik gerekmedi.")], ["Bel az, kafa hiç oynamıyor", ("?", "Hayır"), ("?", "Örnek: Halkaları sıkıştırdık, kafaya bir kat daha bant sardık.")]])),
  dict(t="gorev", no=4, tur="Hata kaynağını bul", k="Bir grubun modeli belinden diz gibi katlanıyor. Grup hangi basamakta hata yapmış olabilir? Açıklayınız.", satir=3,
       cev="Omurga basamağında halkalarla süngerler seyrek dizilmiş, tel açık kalmıştır. Açık tel oynar eklem gibi bükülür. Boşluk kalmayınca omurga yalnız az eğilir."),
 ],[
  dict(t="gorev", no=5, tur="Sınıflandır", k="On iki yapıyı tabloda uygun satıra yerleştiriniz.<br><span style='font-weight:400'>Uyluk kemiği · Kaburga · El bilek kemikleri · Kürek kemiği · Diz · Omurlar arası · Kafatası kemikleri arası · Omuz · Kol kası · Mide kası · Kalp kası · Kulak kepçesi</span>",
       tablo=dict(yuk=9, gen=["32mm", "44mm", ""], bas=["Ana grup", "Çeşidi", "Örnekler"], satir=[
        ["<b>İskelet:</b> kemik", "Uzun kemik", ("?", "Uyluk kemiği")], ["", "Kısa kemik", ("?", "El bilek kemikleri")], ["", "Yassı kemik", ("?", "Kaburga, kürek kemiği")],
        ["<b>İskelet:</b> eklem", "Oynar", ("?", "Diz, omuz")], ["", "Yarı oynar", ("?", "Omurlar arası")], ["", "Oynamaz", ("?", "Kafatası kemikleri arası")], ["<b>İskelet:</b> kıkırdak", "Esnek yapı", ("?", "Kulak kepçesi")],
        ["<b>Kas</b>", "Çizgili kas", ("?", "Kol kası")], ["", "Düz kas", ("?", "Mide kası")], ["", "Kalp kası", ("?", "Kalp kası")]])),
  dict(t="gorev", no=6, tur="Modelin eksiğini bul", k="5. görevdeki ana gruplardan biri modelinizde hiç yok. Hangisi? Modeli onun yerine ne hareket ettiriyor?", satir=3,
       cev="Kas yok. Modeli bizim elimiz hareket ettiriyor. Vücudumuzda kemikleri, onlara bağlı çizgili kaslar hareket ettirir."),
  dict(t="gorev", no=7, tur="Kahramanı giydir", k="İskeletinize uygun bir kahraman tasarlayınız. Film sahnesindeki duruşunu çizip bükülen iki eklemi okla gösteriniz.", kutu=44, kutu_gizle=1,
       cev="Örnek: Topa vuran bir kaleci. Oklar diz ve omuzu gösterir; ikisi de oynar eklemdir."),
  dict(t="rubrik", m=[["Model", "Ayakta durmuyor", "Bir ya da iki ölçütü tutuyor", "Üç ölçütü de tutuyor"], ["Parça ve yapı", "En çok 1 satır doğru", "2–3 satır doğru", "4–5 satır doğru"], ["Sınıflandırma", "En çok 5 yapı doğru yerde", "6–9 yapı doğru yerde", "10–12 yapı doğru yerde"], ["Modelin sınırı", "Eksik grup yazılmamış", "Kas yazılmış, görevi yok", "Kas ve görevi yazılmış"]]),
 ]],
 istem={"FB.5.3.3_E4_G1": "A stop-motion animator's wooden work table, seen from the front. LEFT: a small orange clay character has collapsed, its legs folded and its body slumped sideways like soft dough, no skeleton inside. CENTER: an identical orange clay character stands upright on one leg in a lively pose, one knee and one elbow bent; the clay on its left side is cut open so that a thin metal wire skeleton with round joints at the knee, elbow and shoulder is clearly visible inside. RIGHT: a camera on a small tripod points at the standing character, a warm desk lamp behind it. The animator's hand gently touches the arm of the standing character." + SON},
 ogretmen=[
  ("Hazırlık (10 dk)", ["5 grup için 15 şönil tel, 20 kalın pipet, 5 sünger, 5 kutu oyun hamuru, 5 karton.", "Pipet kalın olmalı, katlanmış tel içinden geçmelidir; önceden deneyiniz.", "Yapımı hızlandırmak için sünger parçalarını önceden kesebilirsiniz."]),
  ("Süre", "5 dk metin ve 1. görev, 15 dk yapım, 5 dk 2. görev, 5 dk sınama, 10 dk sınıflandırma ve 6. görev. 7. görev evde bitirilebilir."),
  ("Beklenen sonuç", "Model en çok ayakta durma ölçütünde zorlanır; geniş hamur ayak ve kısa bacak sorunu çözer. Açık tel çok, sıkı dizilmiş halkalar az bükülür. Kırmızı “evet, hayır” yanıtları örnektir."),
  ("Malzeme yoksa", "Düzenek çizimini tahtaya yansıtınız ve şu gözlemi veriniz: Model ayakta durdu, dizi büküldü, beli az eğildi, kafası oynamadı; ayakları genişletilince düşmedi. Öğrenciler 2. görevi, 4–7. görevleri yapar."),
  ("Kabul edilen farklı yanıtlar", ["2. görev: Sünger için “kıkırdak” yeterlidir.", "2. görev: Ders kitabında omurlar düzensiz kemik diye ayrı verilmişse onu da kabul ediniz.", "5. görev: Kaburga ince uzun görünse de yassı kemiktir; biçimine bakarak “uzun” diyene ipucu veriniz."]),
  ("Hata kaynakları", ["Halkaların arasında boşluk bırakmak", "Telin sıkı dolanmaması", "Kafanın gövdeye göre büyük kesilmesi"]),
  ("Olası yanılgılar ve sorulacak soru", ["“Bütün eklemler hareket eder.” Sorunuz: Alnını tutup başının tepesini oynatabildin mi?", "“Kıkırdak yumuşak bir kemiktir.” Sorunuz: Kulağını büktün, parmak kemiğini bükebilir misin?", "“Kemikler kendi kendine hareket eder.” Sorunuz: Modelin kolunu kim kaldırdı?"]),
  ("Atık ve temizlik", "Hamur kutusuna döner, teller yeniden kullanılır. Pipetler plastik atığa ayrılır."),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Omurgayı hazır veriniz; grup kolları, bacakları ve kafayı eklesin."),
  ("Zenginleştirme", "Kahramanı altı duruşta fotoğraflayıp telefonda arka arkaya göstersinler."),
  ("Dayanak", "Program FB.5.3.3. Hamur filmlerinde tel ya da eklemli iskelet kullanılması gerçek bir uygulamadır. Kemik ve kıkırdağın iç yapısına, kasın çalışma biçimine girilmez."),
 ])
