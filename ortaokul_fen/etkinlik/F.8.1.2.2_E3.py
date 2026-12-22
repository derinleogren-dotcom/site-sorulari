B = '<b style="display:inline-block;width:33mm;border-bottom:.3mm solid #555">&nbsp;</b>'
METIN = f'''<div style="font-size:9.6pt;background:#e6f5ef;border-radius:1.5mm;padding:.8mm 3mm;margin-bottom:1mm;text-align:center"><b>klimatolog · uzun yıllara · meteorolog · kanıtlarla · klimatoloji · astronom · ortalamasını · tek bir güne</b></div>
<div style="font-size:10.4pt;line-height:1.62">İklimi inceleyen bilim dalına (1) {B} ya da iklim bilimi denir. Bu alanda çalışan uzmanın iki adı vardır: (2) {B} ve iklim bilimci. Bu uzman (3) {B} ait kayıtları toplar, sıcaklık ve yağışın (4) {B} hesaplar. Bulduğu sonucu ağaç halkası gibi başka (5) {B} karşılaştırır. Yarın denizde fırtına çıkıp çıkmayacağını ise (6) {B} tahmin eder.</div>'''
E = dict(
 kod="F.8.1.2.2", sinif=8, tur="Pekiştirme (konu bitince)", baslik="Kaptanın Defteri Kime Lazım?", bicim="Bireysel çalışma", sure="15 dakika",
 kazanim="İklim biliminin (klimatoloji) bir bilim dalı olduğunu ve bu alanda çalışan uzmanlara iklim bilimci (klimatolog) adı verildiğini söyler.",
 amac="Eski bir gemi defterini veriye dönüştürerek iklim bilimcinin işini yakından tanımak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.1.2.2_E3_G1", en=74, metin="<p>Eski gemilerde kaptanlar gün boyunca havayı ölçüp deftere yazardı. Bugün gönüllüler bu el yazılarını bilgisayara aktarıyor, iklim bilimciler de verileri kullanıyor.</p><p>Şimdi siz de bir gönüllüsünüz. Önünüzde “Umut” gemisinin defterinden dört not var.</p>"),
  dict(t="kart", k=2, m=[
   ("Defterden · 1", [("9 Ocak 1893, öğle", "Sinop açıklarındayız. Hava 4 derece. Poyraz sert esiyor, kar başladı.")]),
   ("Defterden · 2", [("10 Ocak 1893, öğle", "Hava 2 derece. Rüzgâr dindi, sis çöktü. Hiçbir kıyı görünmüyor.")]),
   ("Defterden · 3", [("12 Ocak 1893, öğle", "Trabzon Limanı’na girdik. Hava 7 derece. Karayel hafif, gök açık.")]),
   ("Defterden · 4", [("Öğle", "Samsun önlerinde demirledik. Hava 6 derece. Lodos hafif, yağmur çiseliyor.")])]),
  dict(t="gorev", no=1, tur="Deftere bak, veriye dönüştür", k="Notları tabloya aktarınız, defterde bulunmayan bilginin yerine “yok” yazınız.",
       tablo=dict(yuk=6.2, gen=["14mm", "34mm", "", "24mm", "", ""], bas=["Not", "Tarih", "Yer", "Sıcaklık (°C)", "Rüzgâr", "Hava olayı"], satir=[
        [("o", "1"), ("o", "9 Ocak 1893"), ("o", "Sinop açıkları"), ("o", "4"), ("o", "Poyraz, sert"), ("o", "Kar")],
        ["2", ("?", "10 Ocak 1893"), ("?", "yok"), ("?", "2"), ("?", "Dinmiş"), ("?", "Sis")],
        ["3", ("?", "12 Ocak 1893"), ("?", "Trabzon Limanı"), ("?", "7"), ("?", "Karayel, hafif"), ("?", "Açık")],
        ["4", ("?", "yok"), ("?", "Samsun önleri"), ("?", "6"), ("?", "Lodos, hafif"), ("?", "Yağmur")]])),
  dict(t="gorev", no=2, tur="Boşlukları doldur", k="Boşlukları kutudaki sözlerle tamamlayınız. İki söz açıkta kalacak.", ciz=METIN,
       cev="1 klimatoloji · 2 klimatolog · 3 uzun yıllara · 4 ortalamasını · 5 kanıtlarla · 6 meteorolog."),
  dict(t="gorev", no=3, tur="Haberi düzelt", k="Bir gazetenin haberindeki üç cümle de yanlıştır. Cümleleri düzeltiniz.",
       tablo=dict(yuk=9, gen=["90mm", ""], bas=["Haberdeki cümle", "Doğrusu"], satir=[
        ["Klimatoloji, eski defter toplama merakıdır.", ("?", "Klimatoloji, iklimi inceleyen bir bilim dalıdır.")],
        ["Klimatolog, hafta sonu fırtına çıkacağını bildirdi.", ("?", "Tahmini meteorolog yapar, klimatolog uzun yılları inceler.")],
        ["9 Ocak 1893’te kar yağmış; demek ki iklim soğuktu.", ("?", "Bir gün iklimi göstermez; uzun yıllar gerekir.")]])),
 ]],
 istem={"F.8.1.2.2_E3_G1": "Wide 16:9 scene inside the wooden cabin of a nineteenth-century sailing ship. One bearded captain in a dark blue coat sits at a wooden desk on the right, writing with a pen in one large open logbook whose pages show only plain wavy scribble lines. On the cabin wall to the left hang one mercury thermometer (glass tube with red column, no markings) and one round brass barometer with a plain dial without markings. Through one large window in the centre we see a grey rough sea with high waves, falling snow, and one small red flag on a mast blown strongly to the right. One oil lamp on the desk. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
 ogretmen=[
  ("Uygulama", ["Konu bitince bireysel yapılır: 5 dk, 4 dk, 6 dk.", "1. görevden sonra sorunuz: Klimatolog hangi iki notu bu hâliyle kullanamaz? (2. notta yer, 4. notta tarih yok.) Eksik bilgi defterin öteki sayfalarından bulunabilir."]),
  ("Kabul edilen farklı yanıtlar", ["1. görev, 2. notun rüzgârı için “dinmiş”, “esmiyor” ya da “yok” yazılabilir. 4. notta “kıyı, Samsun önü” denebilir.", "2. görevde açıkta “astronom” ve “tek bir güne” kalır. 1 numaraya yalnız “klimatoloji” gelir; “klimatolog” kişiyi anlatır.", "3. görevde aynı anlamı veren her düzeltme kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Klimatolog hava durumunu sunan kişidir.” Sorunuz: Yarınki fırtınayı kim tahmin ediyor?", "“İklim bilimi yalnız geçmişle ilgilenir.” Sorunuz: Eski veriler bugünkü değişimi anlamada neye yarar?", "“Tek bir ölçüm yeter.” Sorunuz: Kaptan o gün başka bir limanda olsaydı ne yazardı?"]),
  ("Puanlama", "1. görev 15 (hücre başına 1), 2. görev 6, 3. görev 6 puan (cümle başına 2); toplam 27 puan."),
  ("Destek", "2. görevde önce kişi adlarını (klimatolog, meteorolog, astronom) daire içine aldırınız; boşluğun kişi mi, iş mi istediğini sorunuz."),
  ("Zenginleştirme", "Üç gün boyunca öğle vakti kendi “hava defterlerini” tutsunlar: tarih, yer, sıcaklık, rüzgâr, hava olayı. Yüz yıl sonra bir klimatoloğun işine yaraması için hangi bilginin mutlaka yazılması gerektiğini tartışsınlar."),
  ("Dayanak", "Program F.8.1.2.2. Gönüllülerin eski gemi defterlerini iklim araştırmaları için bilgisayara aktardığı “Old Weather” çalışması gerçektir. “Umut” gemisi, notları ve gazete haberi kurgudur."),
 ])
