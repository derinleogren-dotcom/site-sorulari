SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def duzenek():
    s = '<svg viewBox="0 0 640 214" width="168mm"><rect x="20" y="16" width="215" height="186" rx="4" fill="#f0e2c8" stroke="#8a7a55" stroke-width="2"/>'
    s += '<path d="M80 34V160q0 26 26 26h18q26 0 26-26V20q0-10 10-10H400q12 0 12 12V112" fill="none" stroke="#7f98a8" stroke-width="12"/><path d="M80 34V160q0 26 26 26h18q26 0 26-26V20q0-10 10-10H400q12 0 12 12V112" fill="none" stroke="#fff" stroke-width="8"/>'
    s += '<path d="M80 82V160q0 26 26 26h18q26 0 26-26V122" fill="none" stroke="#d2452f" stroke-width="8"/>'
    s += '<rect x="176" y="24" width="24" height="166" fill="#fff" stroke="#555"/>' + "".join(f'<path d="M176 {30+i*10}h{10 if i%5 else 16}" stroke="#555"/>' for i in range(16))
    s += '<path d="M66 82H160M136 122H170" stroke="#2f6fb0" stroke-dasharray="4 3"/><path d="M116 84v36m-4-7l4 7 4-7m-8-22l4-7 4 7" fill="none" stroke="#2f6fb0" stroke-width="2"/>'
    s += '<path d="M352 40V200H472V40" fill="none" stroke="#3b7ea6" stroke-width="3"/><path d="M354 62H470V198H354z" fill="#cfe8f7" opacity=".75"/><path d="M412 40V112" stroke="#7f98a8" stroke-width="12"/><path d="M412 40V114" stroke="#fff" stroke-width="8"/><path d="M407 112h10l17 28h-44z" fill="#fff" stroke="#7f98a8" stroke-width="2"/><path d="M388 140q24-9 48 0" fill="none" stroke="#c01f1f" stroke-width="4"/>'
    s += '<path d="M448 62V138m-4-7l4 7 4-7m-8-62l4-7 4 7" fill="none" stroke="#333" stroke-width="1.8"/>'
    s += '<g font-size="13"><path d="M455 100L492 92M438 141L492 144M466 180L492 184M160 104L252 84M202 150L252 142M82 170L58 176" stroke="#777"/><text x="495" y="96">Derinlik</text><text x="495" y="148">Balon zar</text><text x="495" y="188">Su dolu kap</text><text x="255" y="88">Seviye</text><text x="255" y="104">farkı</text><text x="255" y="147">Cetvel</text><text x="246" y="30">Şeffaf hortum</text><text x="25" y="198">Renkli su</text></g></svg>'
    return s
def eksen():
    s = '<svg viewBox="0 0 420 200" preserveAspectRatio="xMidYMid meet"><g stroke="#dcdcdc">'
    for i in range(9): s += f'<path d="M50 {165-i*17.5}H390"/>'
    for i in range(17): s += f'<path d="M{50+i*20} 25V165"/>'
    s += '</g><path d="M50 18V165H396" fill="none" stroke="#333" stroke-width="2"/><g font-size="11"><text x="8" y="13">Seviye farkı (cm)</text><text x="392" y="196" text-anchor="end">Derinlik (cm)</text>'
    for d in (0, 5, 10, 15): s += f'<text x="{50+d*20}" y="180" text-anchor="middle">{d}</text>'
    for d in range(0, 17, 4): s += f'<text x="44" y="{169-d*8.75:.0f}" text-anchor="end">{d}</text>'
    return s + '</g></svg>'
HAVUZ = '''<svg viewBox="0 0 640 170" width="168mm"><path d="M20 30H140V88H300V148H360V58" fill="none"/><path d="M20 34H300V34H430V150H370V92H20z" fill="#cfe8f7"/><path d="M20 24V92H370V150H430V24" fill="none" stroke="#3b6d86" stroke-width="4"/><path d="M490 34H620V150H490z" fill="#a9d3e6"/><path d="M490 24V150H620V24" fill="none" stroke="#7a5a30" stroke-width="4"/>
<path d="M20 34H430M490 34H620" stroke="#2f6fb0" stroke-width="1.5"/><g fill="#c01f1f"><circle cx="90" cy="82" r="5"/><circle cx="400" cy="82" r="5"/><circle cx="400" cy="138" r="5"/><circle cx="555" cy="138" r="5"/></g><g font-size="15" font-weight="700"><text x="100" y="78">K</text><text x="410" y="78">L</text><text x="410" y="134">M</text><text x="565" y="134">N</text></g>
<g font-size="12.5"><text x="150" y="60">Havuz (tatlı su)</text><text x="508" y="60">Deniz (tuzlu su)</text></g><path d="M368 82H100M452 138H468" stroke="#888" stroke-dasharray="4 4"/><path d="M412 138H548" stroke="#888" stroke-dasharray="4 4"/></svg>'''
E = dict(
 kod="F.8.3.1.2", sinif=8, tur="Deney", baslik="Havuzun Dibinde Kulak Neden Ağrır?", bicim="Deney · Grup (4 kişi)", sure="40 dakika",
 kazanim="Sıvı basıncını etkileyen değişkenleri tahmin eder ve tahminlerini test eder.",
 amac="Sıvı basıncını etkileyen değişkenleri tahmin etmek, kulak zarı modeliyle deneyerek tahminleri sınamak.",
 istem={"F.8.3.1.2_E4_G1": "One wide underwater cut-away side view of a deep indoor diving pool with pale blue tiles, the water surface visible near the top. Exactly two teenage swimmers in swimsuits and goggles. The first swimmer, upper left, floats relaxed just below the surface, smiling. The second swimmer, lower right, is close to the pool floor, reaching one hand toward a yellow ring lying on the floor and pressing the other hand on his ear with a pained face. A few air bubbles rise from him." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.3.1.2_E4_G1", metin="<p>Yüzme kursundaki Kaan, havuzun dibindeki halkayı almak için dalıyor. Suyun hemen altında rahatken dibe yaklaştıkça kulakları ağrımaya başlıyor. Çünkü su, kulak zarını içe doğru itiyor.</p><p>Kaan merak ediyor: Daha büyük bir havuzda ya da denizde dalsam ağrım değişir mi?</p>"),
  dict(t="gorev", no=1, tur="Tahmin et", k="Kaan’ın sorularına deneyden önce yanıt veriniz. Son sütunu deney bitince doldurunuz.",
       tablo=dict(yuk=13, gen=["54mm", "34mm", "", "34mm"], bas=["Soru", "Tahminim (artar, azalır, değişmez)", "Gerekçem", "Deney ne gösterdi?"], satir=[
        ["Daha derine inersem suyun basıncı&nbsp;…", ("?", "Serbest"), ("?", "Serbest"), ("?", "Artar")],
        ["Aynı derinlikte, daha geniş bir havuzda suyun basıncı&nbsp;…", ("?", ""), ("?", ""), ("?", "Değişmez")],
        ["Aynı derinlikte, tuzlu suda basınç&nbsp;…", ("?", ""), ("?", ""), ("?", "Artar")]])),
  dict(t="iki", b=[
   dict(t="guv", m=["Lateks alerjisi olanlar balona dokunmaz, kayıt tutar.", "Hortumu ağzınıza almayınız, içindeki sıvıyı içmeyiniz.", "Dökülen suyu hemen siliniz. Şişeleri öğretmen önceden keser."]),
   dict(t="mal", m=["Şeffaf hortum (1,5 m), küçük plastik huni", "Bir balon, paket lastiği, bant, karton, cetvel", "Üstü kesik 2 adet 2,5 litrelik pet şişe, bir kova", "Su, gıda boyası, 500 g tuz"])]),
  dict(t="uyaran", metin=f'<div class="cz">{duzenek()}</div>'),
  dict(t="gorev", no=2, tur="Düzeneği çöz", k="Balon zar içe itilince renkli su hangi kolda yükselir? Seviye farkının neyi gösterdiğini de yazınız.", satir=2,
       cev="Zar içe itilince hortumdaki hava sıkışır, renkli suyu huniye bağlı koldan iter; su açık kolda yükselir. Seviye farkı, suyun zara yaptığı basıncı gösterir."),
  ],[
  dict(t="bas", m=["Hortumu kartona U biçiminde bantlayınız, U’nun yarısına kadar renkli su koyunuz. Yanına cetveli yapıştırınız.", "Balonun ağzını kesiniz, kalan parçayı huniye gevşekçe geçirip lastikle sıkınız. Huniyi hortumun bir ucuna takınız.", "Zara parmağınızla hafifçe dokununuz. Renkli su oynamıyorsa hava kaçıran yeri bantlayınız.", "<b>1. deney:</b> Su dolu şişede zarı su yüzeyinden 5, 10 ve 15 cm derine indiriniz.", "<b>2. deney:</b> Zarı su dolu kovada 10 cm derine indiriniz.", "<b>3. deney:</b> 500 g tuzu, ikinci şişede 1,5 litre suyla karıştırınız. Zarı bu suda 10 cm derine indiriniz."]),
  dict(t="gorev", no=3, tur="Ölç ve kaydet", k="Her durumda renkli suyun seviye farkını ölçünüz.",
       tablo=dict(yuk=9, gen=["34mm", "", "", "", "", ""], bas=["", "Şişe, su, 5 cm", "Şişe, su, 10 cm", "Şişe, su, 15 cm", "Kova, su, 10 cm", "Şişe, tuzlu su, 10 cm"], satir=[["Seviye farkı (cm)", ("?", "4"), ("?", "8,5"), ("?", "13"), ("?", "8,5"), ("?", "10")]])),
  dict(t="gorev", no=4, tur="Değişkenleri belirle", k="Üç deneyin değişkenlerini tabloya yazınız.",
       tablo=dict(yuk=9, gen=["24mm", "44mm", "44mm", ""], bas=["", "Bağımsız değişken", "Bağımlı değişken", "Kontrol edilen değişken"], satir=[
        ["<b>1. deney</b>", ("?", "Derinlik"), ("?", "Seviye farkı (basınç)"), ("?", "Sıvının cinsi, kap")],
        ["<b>2. deney</b>", ("?", "Kabın genişliği"), ("?", "Seviye farkı (basınç)"), ("?", "Derinlik, sıvının cinsi")],
        ["<b>3. deney</b>", ("?", "Sıvının cinsi (yoğunluk)"), ("?", "Seviye farkı (basınç)"), ("?", "Derinlik, kap")]])),
  dict(t="gorev", no=5, tur="Grafiğe dök", k="1. deneyin ölçümlerini noktalarla işaretleyip birleştiriniz. Grafikten 12 cm derinlikteki seviye farkını tahmin ediniz: ……… cm", kutu=62, zemin=eksen(),
       cev="Noktalar (5; 4), (10; 8,5), (15; 13) yaklaşık bir doğru üzerindedir. 12 cm için yaklaşık 10,3 cm okunur; grubun kendi ölçümüne uyan değer kabul edilir.", kutu_gizle=0),
 ],[
  dict(t="gorev", no=6, tur="Sonuca ulaş", k="Sıvı basıncını etkileyen ve etkilemeyen değişkenleri ölçümlerinizle yazınız. Yanlış çıkan bir tahmin varsa belirtiniz.", satir=4,
       cev="Derinlik arttıkça basınç artar (5 cm’de 4 cm, 15 cm’de 13 cm fark). Sıvının cinsi etkiler: yoğunluğu büyük olan tuzlu suda aynı derinlikte fark 8,5 cm’den 10 cm’ye çıktı. Kabın genişliği etkilemez: şişede de kovada da 8,5 cm."),
  dict(t="gorev", no=7, tur="Hata kaynağını bul", k="Bir grup zarı 15 cm derine indirdiği hâlde renkli su hiç oynamamış. Olası iki nedeni yazınız.", satir=2,
       cev="Huni ile hortumun birleştiği yerden ya da zarın kenarından hava kaçıyordur; zar delinmiş ya da çok gergin takılmış olabilir."),
  dict(t="gorev", no=8, tur="Yeni durumda kullan", k="K, L, M ve N noktalarındaki sıvı basınçlarını küçükten büyüğe sıralayınız. Kesik çizgiler aynı derinliği gösterir. K ile L’nin ve M ile N’nin ilişkisini gerekçelendiriniz.", ciz=HAVUZ, satir=4,
       cev="K = L &lt; M &lt; N. K ve L aynı suda aynı derinliktedir, üstlerindeki bölümün genişliği sonucu değiştirmez. M ve N aynı derinliktedir ama deniz suyunun yoğunluğu daha büyüktür. Kaan’ın kulağı en çok N’de zorlanır."),
  dict(t="rubrik", m=[["Tahmin ve plan", "Tahmin ya da değişken yok", "Tahmin var, gerekçe ya da değişken eksik", "Gerekçeli tahmin, bütün değişkenler doğru"], ["Ölçüm ve kayıt", "Ölçümler eksik", "Ölçümler var, grafik eksik", "Beş ölçüm ve grafik tam"], ["Sonuç", "Ölçüme dayanmıyor", "Bir değişkeni ölçümle açıklıyor", "Üç değişkeni ölçümle açıklıyor"], ["Aktarma", "Sıralama yanlış", "Sıralama doğru, gerekçe eksik", "Sıralama ve iki gerekçe doğru"]]),
 ]],
 ogretmen=[
  ("Hazırlık (15 dk)", ["Hortumun iç çapı 5–8 mm, huninin ağzı 5–6 cm olmalı. Şişe ağızlarını önceden kesip kenarını bantlayınız. Şişe, zar 15 cm’e inecek kadar (en az 20 cm) derin olmalı.", "Balonu gergin takmayınız; gergin zar az oynar, fark küçük çıkar.", "Süre 40 dakikadır; hortumu kartona siz bantlayınız ve tuzlu suyu önceden hazırlayınız. Tuzun tamamı çözünmeli.", "Bir düzeneği önceden deneyiniz.", "Beş grup için 7,5 m hortum, 5 huni, 5 balon, 10 şişe, 5 kova, 2,5 kg tuz gerekir."]),
  ("Beklenen sonuç", "Kırmızı sayılar örnek ölçümdür. Zar biraz direndiği için seviye farkı derinlikten küçük çıkar. Sıralama değişmez: derinlikle artar, kapla değişmez, tuzlu suda büyür. Tuzlu su farkı 1–2 cm’dir; milimetrik okutunuz."),
  ("Malzeme yoksa", "3. görevdeki örnek sayıları tahtaya yazınız; 4–8. görevler bu sayılarla tamamlanır. Tek düzenekle gösteri de yapılabilir."),
  ("Hata kaynakları", ["Hava kaçağı", "Derinliği zardan değil, huninin üstünden ölçmek", "Huni daldırılınca yükselen su yüzeyini dikkate almamak"]),
  ("Olası yanılgılar ve sorulacak soru", ["“Çok su varsa basınç da çoktur.” Sorunuz: Kovadaki su daha fazlaydı, seviye farkı neden aynı kaldı?", "“Su yalnız aşağı bastırır.” Sorunuz: Zarı yana çevirince renkli su yine yükselir mi? Deneyiniz.", "“Derinlik kabın dibinden ölçülür.” Sorunuz: Kaan’ın üstünde ne kadar su var?"]),
  ("Atık ve temizlik", "Tuzlu su bol suyla lavaboya dökülür, bitkilere verilmez. Hortum ve huni durulanıp kurutulur."),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Düzeneği hazır veriniz. 8. görevde her noktadan su yüzeyine dikey çizgi çizdiriniz."),
  ("Zenginleştirme", "Zarı aynı derinlikte aşağı, yana ve yukarı çevirip ölçsünler; sonucu yazsınlar."),
  ("Dayanak", "Program F.8.3.1.2; bağıntı kullanılmaz. Kaan’ın öyküsü ve örnek ölçümler kurgudur. Kulak ağrısında dalış sürdürülmez, bunu sınıfta belirtiniz."),
 ])
