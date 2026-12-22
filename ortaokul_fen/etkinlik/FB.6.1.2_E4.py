SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def ip(m, h=74):
    s = f'<svg viewBox="0 0 700 {h}" width="180mm"><path d="M30 34H680" stroke="#8a6230" stroke-width="4"/><circle cx="30" cy="34" r="13" fill="#f6b93b" stroke="#c77d0a" stroke-width="2"/><g font-size="12" text-anchor="middle">'
    for i in range(0, 301, 50): s += f'<path d="M{30+i*2.1:.0f} 28v12" stroke="#444" stroke-width="1.6"/><text x="{30+i*2.1:.0f}" y="62">{i}</text>'
    return s + f'<text x="30" y="14">Güneş</text><text x="655" y="14">Neptün</text><text x="370" y="14">{m}</text></g></svg>'
KUR = '''<svg viewBox="0 0 640 112" width="172mm"><g font-size="13"><rect x="16" y="20" width="16" height="84" fill="#b98a4a" stroke="#6e4f24"/><rect x="608" y="20" width="16" height="84" fill="#b98a4a" stroke="#6e4f24"/><path d="M32 38H608" stroke="#7a5a30" stroke-width="3"/><circle cx="50" cy="38" r="12" fill="#f6b93b" stroke="#c77d0a" stroke-width="2"/>
<g fill="#dff0e8" stroke="#15936b" stroke-width="1.6"><path d="M120 38h16v26h-16zM210 38h16v26h-16zM400 38h16v26h-16zM576 38h16v26h-16z"/></g><text x="72" y="28">Güneş (0 cm)</text><text x="270" y="98" text-anchor="middle">Bant bayraklar: gezegenler</text><path d="M210 78L140 66M260 76L222 66M330 76L398 66" stroke="#555"/><text x="320" y="28" text-anchor="middle">İp, 320 cm</text><text x="560" y="28" text-anchor="middle">Neptün</text><text x="44" y="102">Sandalye</text></g></svg>'''
def f(a, t, u, c, r): return [f"<b>{a}</b>", ("?", t), u, ("?", c), ("?", r)]
E = dict(
 kod="FB.6.1.2", sinif=6, tur="Ölçekli model yapımı", baslik="İsveç’e Sığan Güneş Sistemi", bicim="Model yapımı · Grup (4 kişi)", sure="40 dakika",
 kazanim="Güneş sistemi ile ilgili bilimsel model oluşturabilme",
 amac="İpten bir Güneş sistemi modeli önermek, modeli yeni ölçümlerle yenilemek ve nelerin eksik kaldığını bulmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.1.2_E4_G1", en=86, metin="<p>İsveç’te bütün ülkeye yayılan bir Güneş sistemi modeli var. Güneş, Stockholm’deki dev bir kubbe. Dünya, ondan 7,5 km ötede duran 65 cm’lik bir top. Dış gezegenler ise başka şehirlerde!</p><p>Bu modeli kuranlar gezegenleri neden bu kadar uzağa koydu? Siz de bir model kurunuz, ama sizinki 3 metrelik bir ipe sığsın.</p>"),
  dict(t="gorev", no=1, tur="İlk modelini öner", k="İpin başı Güneş, 300. santimetresi Neptün. Öteki yedi gezegeni sizce olması gereken yerlere işaretleyip adlarını yazınız.", ciz=ip("Uzaklık (cm)", 150),
       cev="Her tahmin kabul edilir. Çoğu grup gezegenleri eşit aralıkla dizer: 38, 75, 113, 150 … Sıra Merkür, Venüs, Dünya, Mars, Jüpiter, Satürn, Uranüs, Neptün olmalıdır."),
  dict(t="iki", b=[
   dict(t="guv", m=["İpi bel hizasında geriniz, boyun hizasına çıkarmayınız; altından geçilmez.", "Küt uçlu makas kullanınız. Pergelin ucunu masaya batırınız, elde taşımayınız."]),
   dict(t="mal", m=["320 cm ip, 2 sandalye", "Kâğıt bant (bayrak yapmak için), kalem", "Metre ya da mezura, 30 cm’lik cetvel", "Sarı kâğıt daire (Güneş), pergel, makas"])]),
  dict(t="uyaran", metin=f'<div class="cz">{KUR}</div>'),
  dict(t="bas", m=["İpi iki sandalye arasına geriniz. Bir ucuna Güneş’i yapıştırınız.", "Bantları ipin üstünden ikiye katlayıp <b>2 cm eninde bayraklar</b> yapınız, gezegen adlarını yazınız.", "Bayrakları 1. görevdeki yerlere takınız. Güneş’e uzaklıklarını ölçüp 2. görevdeki tabloya yazınız.", "<b>Yeni kanıt</b> sütununu okuyunuz. Modeldeki yeri bulmak için uzaklığı 10 cm ile çarpınız.", "Bayrakları yeni yerlerine taşıyınız. Asteroit kuşağı için 28 cm’ye noktalı bir bayrak ekleyiniz."]),
 ],[
  dict(t="gorev", no=2, tur="Yeni kanıtla yenile", k="Dünya’nın Güneş’e uzaklığı 1 sayılırsa ötekilerin uzaklığı üçüncü sütundadır. Tabloyu doldurunuz.",
       tablo=dict(yuk=7.8, gen=["26mm", "30mm", "56mm", "36mm", ""], bas=["Gezegen", "İlk modelimiz (cm)", "Yeni kanıt: gerçek uzaklık<br>(Dünya = 1)", "Yenilenen model (cm)", "Hangi yöne taşıdık?"], satir=[
        f("Merkür", "38", "0,4", "4", "Güneş’e doğru"), f("Venüs", "75", "0,7", "7", "Güneş’e doğru"), ["<b>Dünya</b>", ("?", "113"), "1", ("o", "10"), ("?", "Güneş’e doğru")], f("Mars", "150", "1,5", "15", "Güneş’e doğru"), f("Jüpiter", "188", "5,2", "52", "Güneş’e doğru"), f("Satürn", "225", "9,5", "95", "Güneş’e doğru"), f("Uranüs", "263", "19", "190", "Güneş’e doğru"), f("Neptün", "300", "30", "300", "Taşımadık")])),
  dict(t="gorev", no=3, tur="Yeni modeli çiz", k="Yenilenen modeldeki yerleri ipin üstünde işaretleyiniz. Kalabalık olan bölgeyi daire içine alınız.", ciz=ip("Uzaklık (cm)", 118),
       cev="İlk dört gezegen 0–15 cm arasında sıkışır, daire orayı gösterir. Sonra Jüpiter 52, Satürn 95, Uranüs 190, Neptün 300 cm."),
  dict(t="gorev", no=4, tur="Sonuca ulaş", k="İki modeli karşılaştırınız. Gezegenlerin aralıkları hakkında ne öğrendiğinizi iki sayı kullanarak yazınız.", satir=3,
       cev="Örnek: Gezegenler eşit aralıklı değildir. Merkür ile Venüs arası 3 cm, Uranüs ile Neptün arası 110 cm çıktı. Güneş’e yakın dört gezegen birbirine yakın, dıştakiler çok uzaktır."),
  dict(t="gorev", no=5, tur="Büyüklükleri ekle", k="Dünya’nın çapını 0,5 cm sayınız. Mars, Dünya, Neptün ve Jüpiter’i verilen çaplarda kutuya çiziniz.",
       ciz='<svg viewBox="0 0 700 34" width="172mm"><g font-size="13.5" text-anchor="middle"><text x="350" y="14" font-weight="700">Çap (cm): Merkür 0,2 · Venüs 0,5 · Dünya 0,5 · Mars 0,3 · Jüpiter 5,6 · Satürn 4,7 · Uranüs 2 · Neptün 2</text><text x="350" y="31">Aynı ölçekte Güneş’in çapı yaklaşık 55 cm olurdu.</text></g></svg>', kutu=60, kutu_gizle=1,
       cev="Jüpiter 5,6 cm, Neptün 2 cm, Dünya 5 mm, Mars 3 mm çapında dört daire. Pergelin açıklığı çapın yarısı kadardır (Jüpiter için 2,8 cm)."),
 ],[
  dict(t="gorev", no=6, tur="Hata kaynağını bul", k="Bir grup yeni kanıta baktığı hâlde Mars’ı 150 cm’ye takmış. Grup nerede hata yapmış olabilir? Doğrusunu da yazınız.", satir=3,
       cev="1,5’i 10 yerine 100 ile çarpmış ya da virgülü atlamıştır. Doğrusu 1,5 × 10 = 15 cm’dir. Mars, Jüpiter’den (52 cm) uzakta kalamaz; sıra bozulduğu için hata fark edilebilirdi. “Bayrağı ilk modeldeki yerinde unutmuş.” yanıtı da kabul edilir."),
  dict(t="gorev", no=7, tur="İki ölçeği tartış", k="İpteki ölçekle Güneş 1 mm’den küçük, Dünya ise gözle görülmeyecek kadar küçük olurdu. Modelimizde uzaklık ve büyüklük için neden ayrı ölçekler kullandık?", satir=4,
       cev="Uzaklıklar gezegenlerin büyüklüğünden çok fazladır. Tek ölçek kullansak ya gezegenler görünmez ya da ip kilometrelerce uzar. İsveç’teki model tek ölçekli olduğu için bütün ülkeye yayılmıştır."),
  dict(t="gorev", no=8, tur="Modelin sınırını göster", k="Modeliniz neyi doğru gösteriyor, neyi göstermiyor? İkişer madde yazınız.",
       tablo=dict(yuk=34, gen=["50%", "50%"], bas=["Doğru gösterdiği", "Göstermediği"], satir=[[("?", "Örnek: Gezegenlerin Güneş’e yakınlık sırası. Uzaklıkların birbirine oranı. Asteroit kuşağının Mars ile Jüpiter arasında olması."), ("?", "Örnek: Gezegenlerin Güneş’in çevresinde dolanması. Uydular ve halkalar. Gerçekte gezegenlerin tek sıra hâlinde durmadığı.")]])),
  dict(t="gorev", no=9, tur="Bir sonraki sürüm", k="Modelinize ekleyeceğiniz bir yeniliği çiziniz. Hangi eksiği gidereceğini yanına yazınız.", kutu=46, kutu_gizle=1,
       cev="Örnek: İpin Güneş ucunu yere sabitleyip gezegenleri ayrı iplerle döndürmek; dolanma hareketini gösterir. Satürn’e ve öteki gazsal gezegenlere kâğıt halka eklemek de kabul edilir."),
  dict(t="rubrik", m=[["İlk model", "Sıra yanlış, gezegen eksik", "Sıra doğru, ölçüm eksik", "Sıra doğru, ölçümler yazılı"], ["Yenileme", "Bayraklar taşınmamış", "En çok 2 yer hatalı", "Bütün yerler ± 1 cm doğru"], ["Sonuç", "Sayı kullanılmamış", "Bir sayı kullanılmış", "Aralıklar iki sayıyla açıklanmış"], ["Sınır", "Tek yön yazılmış", "İki yönde birer madde", "İki yönde ikişer madde"]]),
 ]],
 istem={"FB.6.1.2_E4_G1": "A wide simplified Swedish landscape seen from a low aerial angle, coast and sea on the right, forests and small red wooden houses. LEFT foreground: a huge white spherical dome arena building glowing slightly warm yellow, standing for the Sun, with tiny people beside it for scale. A road leads from the dome into the distance toward the upper right. Close to the dome along the road a visitor touches a small blue-green globe about as wide as his arm, on a stone stand. Much farther along the road stands one big striped orange-brown ball taller than a person. Far away near the horizon, one tiny single blue ball on a hill. The gaps between the balls grow larger with distance." + SON},
 ogretmen=[
  ("Hazırlık (10 dk)", ["5 grup için 16 m ip, 5 rulo kâğıt bant, 5 mezura, 5 pergel. İpleri önceden 320 cm kesiniz.", "Her grubun ipi için 3,5 m boş yer gerekir; koridor ya da bahçe kullanılabilir.", "2. görevin üçüncü sütununu ilk model bitmeden göstermeyiniz: 2. sayfayı bayraklar ipe takılınca dağıtınız."]),
  ("Süre", "5 dk metin ve öneri, 10 dk ilk model, 10 dk yenileme ve çizim, 5 dk büyüklükler, 10 dk 6–8. görevler. 9. görev evde yapılabilir."),
  ("Beklenen sonuç", "Kırmızı “ilk model” sayıları eşit aralıklı dizilişe örnektir. Yenilenen sayılar kesindir. Merkür, Venüs, Dünya ve Mars bayrakları sıkışır; bu, bulgunun kendisidir."),
  ("Malzeme yoksa", "Tahtaya 300 cm’lik bir çizgi çizip bayrakları yapışkan kâğıtla takınız; gruplar kırmızı sayılarla 2–9. görevleri yapar."),
  ("Kabul edilen farklı yanıtlar", ["Yön sütununda gezegen ilk modelde zaten yakınsa “Neptün’e doğru” da çıkabilir.", "Satürn için 95 ya da 96 cm, Uranüs için 190 ya da 192 cm kabul edilir."]),
  ("Hata kaynakları", ["İpin gevşemesi ya da esnemesi", "Uzaklığı Güneş yerine önceki bayraktan ölçmek", "Virgülü atlamak"]),
  ("Olası yanılgılar ve sorulacak soru", ["“Gezegenler eşit aralıklıdır.” Sorunuz: Kitaptaki çizim sayfaya sığsın diye ne değiştirilmiş?", "“Gezegenler hep tek sıra durur.” Sorunuz: Hepsi aynı hızla mı dolanıyor?", "“Modeli yenilemek ilk modelin boşa gittiğini gösterir.” Sorunuz: İlk modelden hangi bilgiyi koruduk?"]),
  ("Atık ve temizlik", "İpler sarılıp saklanır. Kâğıt artıkları geri dönüşüme atılır."),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Dört iç gezegenin yerini hazır veriniz; grup yalnız dış gezegenleri hesaplasın."),
  ("Zenginleştirme", "Dünya 5 mm’lik bir boncuk olsaydı Güneş’ten yaklaşık 59 m uzakta dururdu. Bu uzaklığı bahçede adımlasınlar."),
  ("Dayanak", "Program FB.6.1.2. İsveç Güneş Sistemi modeli 1’e 20 milyon ölçeklidir. Dünya’nın 7,5 km ve 65 cm değeri bu ölçekle hesaplanmıştır. Uzaklık ve çaplar yuvarlanmıştır."),
 ])
