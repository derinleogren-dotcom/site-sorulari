KURULUM = '''<svg viewBox="0 0 560 150" width="138mm"><rect x="60" y="70" width="440" height="62" fill="#f6efe0" stroke="#8a7a55" stroke-width="2.5"/><path d="M130 70h70v22h-70z" fill="#fff"/><path d="M130 70v20h70v-20" fill="none" stroke="#8a7a55" stroke-width="1.5"/>
<rect x="131" y="84" width="68" height="6" fill="#b98a4a" stroke="#6e4f24"/><path d="M150 84V40q0-8 8-12V16h14v12q8 4 8 12v44z" fill="#cfe8f7" stroke="#3b7ea6" stroke-width="2"/><rect x="156" y="9" width="18" height="8" fill="#2f6fb0"/>
<path d="M212 70v20m-4-14l4-6 4 6m-8 8l4 6 4-6" fill="none" stroke="#c01f1f" stroke-width="2"/><g font-size="13"><text x="222" y="86" fill="#c01f1f">Çukurun derinliği (mm)</text><text x="196" y="40">Su şişesi</text><text x="85" y="62">Karton</text><path d="M108 65l22 20" stroke="#555"/><text x="400" y="110">Düzlenmiş un</text></g></svg>'''
def eksen(): 
    s='<svg viewBox="0 0 400 190" preserveAspectRatio="xMidYMid meet"><g stroke="#dcdcdc">'
    for i in range(0,8): s+=f'<path d="M50 {155-i*19}H380"/>'
    for i in range(0,17): s+=f'<path d="M{50+i*20.6:.0f} 22V155"/>'
    return s+'</g><path d="M50 18V155H384" fill="none" stroke="#333" stroke-width="2"/><g font-size="11"><text x="8" y="14">Derinlik (mm)</text><text x="110" y="170" text-anchor="middle">16</text><text x="215" y="170" text-anchor="middle">36</text><text x="320" y="170" text-anchor="middle">64</text><text x="215" y="184" text-anchor="middle">Taban alanı (cm²)</text></g></svg>'
E = dict(
 kod="F.8.3.1.1", sinif=8, tur="Deney", baslik="Kovanın Ayakları Neden Battı?", bicim="Deney · Grup (4 kişi)", sure="40 dakika",
 kazanim="Katı basıncını etkileyen değişkenleri deneyerek keşfeder.",
 amac="Katı basıncını etkileyen değişkenleri deneyerek bulmak ve sonucu bir arıcının sorununu çözmekte kullanmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.3.1.1_E4_G1", metin="<p>Arıcı Nurten Hanım, bal dolu kovanlarını yağmurdan sonra çayıra taşıyor. Ertesi sabah kovanlardan birinin ince ayakları çamura gömülmüş, kovan yana yatmış. Kovanı hafifletmek için balı şimdi alması mümkün değil.</p><p>Kovanın batmasını etkileyen değişkenleri un ve su şişesiyle araştırıp Nurten Hanım’a bir çözüm önereceksiniz.</p>"),
  dict(t="iki", b=[
   dict(t="guv", m=["Una üflemeyiniz, unu havaya savurmayınız; alev yakınında çalışmayınız.", "Un ya da buğday alerjisi, astımı olanlar yalnız kayıt tutar.", "Dökülen suyu hemen siliniz. Makası oturarak kullanınız."]),
   dict(t="mal", m=["En az 5 cm derinliğinde kap, 4 cm yüksekliğinde un", "Yarım litrelik pet şişe, su, dereceli kap", "Kalın kartondan kareler: 4 cm, 6 cm, 8 cm kenarlı", "Milimetreli cetvel, kürdan, makas"])]),
  dict(t="gorev", no=1, tur="Hipotez kur", k="“Karton küçülürse …” ve “Şişedeki su artarsa …” diye başlayan iki hipotez yazınız.", satir=3,
       cev="Karton küçülürse şişe una daha çok batar. Şişedeki su artarsa şişe una daha çok batar. (Yanlış tahmin de deneyle sınanacağı için kabul edilir.)"),
  dict(t="bas", m=["Unu cetvelin kenarıyla düzleyiniz.", "Şişeyi 500 mL suyla doldurup kapağını kapatınız.", "Kartonu unun üstüne koyunuz, şişeyi kartonun ortasına yavaşça bırakınız. Şişeyi yalnız devrilmesin diye hafifçe tutunuz, bastırmayınız.", "10 saniye sonra şişeyi ve kartonu kaldırınız. Kürdanı çukura batırmadan tutup derinliği cetvelle ölçünüz.", "<b>1. deney:</b> Aynı işlemi üç kartonla yapınız. Her ölçümden önce unu yeniden düzleyiniz.", "<b>2. deney:</b> 6 cm kenarlı kartonu kullanınız; şişeye sırayla 150 mL, 300 mL ve 500 mL su koyunuz."]),
  dict(t="uyaran", metin=f'<div class="cz">{KURULUM}</div>'),
 ],[
  dict(t="gorev", no=2, tur="Değişkenleri belirle", k="İşlem basamaklarına bakarak iki deneyin değişkenlerini yazınız.",
       tablo=dict(yuk=11, gen=["34mm","","",""], bas=["", "Bağımsız değişken", "Bağımlı değişken", "Kontrol edilen değişken"], satir=[
        ["<b>1. deney</b>", ("?", "Taban alanı"), ("?", "Çukurun derinliği"), ("?", "Şişedeki su (ağırlık), un")],
        ["<b>2. deney</b>", ("?", "Ağırlık"), ("?", "Çukurun derinliği"), ("?", "Taban alanı, un")]])),
  dict(t="gorev", no=3, tur="Ölç ve kaydet", k="Ölçümlerinizi tabloya yazınız.", 
       tablo=dict(yuk=8.5, bas=["1. deney (500 mL su)", "16 cm²", "36 cm²", "64 cm²", "2. deney (36 cm²)", "150 mL", "300 mL", "500 mL"], satir=[["Derinlik (mm)", ("?", "22"), ("?", "10"), ("?", "6"), "Derinlik (mm)", ("?", "3"), ("?", "6"), ("?", "10")]])),
  dict(t="gorev", no=4, tur="Grafiğe dök", k="1. deneyin sonuçlarıyla sütun grafiği çiziniz. Dikey eksendeki sayıları kendiniz yerleştiriniz.", kutu=62, zemin=eksen(),
       cev="Sütunlar 16 cm²’den 64 cm²’ye doğru kısalır. Dikey eksen eşit aralıklı olmalıdır (ör. her aralık 5 mm)."),
  dict(t="gorev", no=5, tur="Sonuca ulaş", k="Çukurun derinliği, şişenin una yaptığı basıncı gösterir. Basıncı etkileyen iki değişkeni ve etkilerini ölçümlerinizle yazınız.", satir=4,
       cev="Taban alanı küçüldükçe çukur derinleşmiştir (64 cm²’de 6 mm, 16 cm²’de 22 mm): yüzey alanı azalırsa basınç artar. Ağırlık arttıkça çukur derinleşmiştir (150 mL’de 3 mm, 500 mL’de 10 mm): ağırlık artarsa basınç artar."),
 ],[
  dict(t="gorev", no=6, tur="Hata kaynağını bul", k="Bir grup 2. deneyde 150 mL için 9 mm, 300 mL için 6 mm ölçmüş. Bu gruba hangi basamakta hata yapmış olabileceğini açıklayınız.", satir=3,
       cev="Daha hafif şişe daha çok batmış görünüyor. Grup 150 mL’lik ölçümde şişeyi eliyle bastırmış ya da unu yeniden düzlemeden ölçmüş olabilir. Ölçüm, un düzlenip yalnız şişe bırakılarak yinelenmelidir."),
  dict(t="gorev", no=7, tur="Çözüm tasarla", k="Kovanın ağırlığını değiştirmeden batmasını azaltacak bir düzenek çiziniz. Çizimin yanına, basınçla ilgili gerekçenizi yazınız.", kutu=60,
       cev="Ayakların altına geniş tahta levha, kiremit ya da palet koymak. Ağırlık aynı kalır, toprağa değen yüzey alanı büyür; basınç azalır ve kovan daha az batar."),
  dict(t="rubrik", m=[["Plan", "Hipotez ya da değişken yok", "Değişkenlerin bir kısmı doğru", "Hipotez ve bütün değişkenler doğru"], ["Ölçüm ve kayıt", "Ölçümler eksik", "Ölçümler var, birim ya da grafik eksik", "Bütün ölçümler ve grafik tam"], ["Sonuç", "Ölçüme dayanmıyor", "Bir değişkeni açıklıyor", "İki değişkeni ölçümle açıklıyor"], ["Tasarım", "Gerekçe yok", "Çizim var, gerekçe eksik", "Çizim ve basınç gerekçesi tutarlı"]]),
 ]],
 ogretmen=[
  ("Hazırlık (10 dk)", ["Grup başına yaklaşık 1 kg un, bir kap ve bir pet şişe gerekir. Un, 5 grup için toplam 5 kg’dır; ince kuru kumla da yapılabilir.", "Kartonlar önceden kesilirse süre kısalır. Karton bükülüyorsa iki kat yapıştırınız."]),
  ("Beklenen sonuç", "Kırmızı sayılar örnek ölçümdür. Unun türüne ve sıkılığına göre sayılar değişir, sıralama değişmez: alan küçüldükçe ve ağırlık arttıkça derinlik artar."),
  ("Malzeme yoksa", "Öğretmen sürümündeki örnek ölçümleri tahtaya yazınız; öğrenciler 4–7. görevleri bu sayılarla tamamlar."),
  ("Hata kaynakları", ["Şişeye elle bastırmak", "Unu her ölçümde yeniden düzlememek", "Kartonun eğik oturması", "Cetveli çukurun dibine batırmak"]),
  ("Olası yanılgılar ve sorulacak soru", ["“Basıncı yalnız ağırlık belirler.” Sorunuz: 1. deneyde şişe hep aynıydı, derinlik neden değişti?", "“Geniş taban ağırlığı azaltır.” Sorunuz: Kartonu değiştirince şişeyi tartsak ne okurduk?", "“Basınç ve ağırlık aynı şeydir.” Sorunuz: Aynı kovan hangi ayaklarla daha az batar?"]),
  ("Atık ve temizlik", "Kullanılan un yenmez; elenip başka sınıfta kullanılır ya da organik atığa atılır. Un lavaboya dökülmez. Şişedeki su bitkilere verilir."),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Değişken tablosunda “Neyi biz değiştirdik? Neyi ölçtük? Neyi aynı tuttuk?” sorularını sorunuz."),
  ("Zenginleştirme", "4 cm’lik kartondan dört tane kullanıp şişeyi dört ayak üstüne oturtsunlar; sonucu 8 cm’lik kartonla karşılaştırsınlar (toplam alan ikisinde de 64 cm²)."),
  ("Dayanak", "Program F.8.3.1.1. Arıcı öyküsü ve örnek ölçümler kurgudur."),
 ])
