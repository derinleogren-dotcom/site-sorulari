K = "#15936b"
def kutu(x, y, w, h, t, f="#fff"): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{f}" stroke="{K}" stroke-width="2"/>' + t
def ok(d): return f'<path d="{d}" fill="none" stroke="#444" stroke-width="2.2" marker-end="url(#u)"/>'
def cizgi(x, y, w, n): return "".join(f'<path d="M{x} {y+i*24}h{w}" stroke="#aaa"/>' for i in range(n))
AGAC = '<svg viewBox="0 0 700 336" width="176mm"><defs><marker id="u" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#444"/></marker></defs>' \
 + kutu(215,2,270,28,'<text x="350" y="21" font-size="13.5" font-weight="700" text-anchor="middle">Canlıda farklı bir özellik görüldü</text>',"#e6f5ef") + ok("M350 30V48") \
 + kutu(165,50,370,84,'<text x="177" y="69" font-size="13" font-weight="700">1. soru</text>'+cizgi(177,97,346,2)) \
 + ok("M165 92H110V196") + '<text x="122" y="84" font-size="13" font-weight="700">Evet</text>' + ok("M430 134V160") + '<text x="440" y="152" font-size="13" font-weight="700">Hayır</text>' \
 + kutu(250,162,360,84,'<text x="262" y="181" font-size="13" font-weight="700">2. soru</text>'+cizgi(262,209,336,2)) \
 + ok("M340 246V270") + '<text x="350" y="262" font-size="13" font-weight="700">Evet</text>' + ok("M560 246V270") + '<text x="570" y="262" font-size="13" font-weight="700">Hayır</text>' \
 + kutu(10,198,205,130,'<text x="112" y="219" font-size="14" font-weight="700" text-anchor="middle">MUTASYON</text><text x="22" y="242" font-size="12">Haber numaraları:</text>',"#fff7e6") \
 + kutu(240,272,210,62,'<text x="345" y="291" font-size="14" font-weight="700" text-anchor="middle">MODİFİKASYON</text><text x="250" y="310" font-size="12">Haber numaraları:</text>',"#fff7e6") \
 + kutu(465,272,228,62,'<text x="579" y="298" font-size="12.5" text-anchor="middle">Başka bir neden araştırılır.</text><text x="579" y="316" font-size="12.5" text-anchor="middle">Uzmana danış.</text>',"#f2f2f2") + '</svg>'
E = dict(
 kod="F.8.2.3.3", sinif=8, tur="Pekiştirme (konu bitince)", baslik="Başlığı Yanlış Atılan Haberler", bicim="İkili çalışma", sure="15 dakika",
 kazanim="Mutasyonla modifikasyon arasındaki farklar ile ilgili çıkarımda bulunur.",
 amac="Mutasyon ile modifikasyonu ayırt eden soruları kurmak ve haberlerdeki bilim yanlışlarını düzeltmek.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.2.3.3_E3_G1", en=70, metin="<p>Bir gazetenin bilim sayfasında altı kısa haber yayımlanacak. Editör Pınar, haberleri “Mutasyon” ve “Modifikasyon” başlıkları altında ayırmak istiyor. Muhabirlerin notları elinde ama ikisini karıştırmaktan çekiniyor.</p><p>Bu sabahın bilim danışmanı sizsiniz.</p>"),
  dict(t="kart", k=2, m=[
   ("1 · Şeftali dalında tüysüz meyve", [("Haber", "Bir şeftali ağacının tek dalında, kabuğu tüysüz nektarinler yetişti."), ("Muhabirin notu", "O dalın hücrelerinde, tüylenmeyle ilgili gen farklı bulundu. Daldan aşılanan ağaçlar da tüysüz meyve verdi.")]),
   ("2 · Kilosu iki katına çıktı", [("Haber", "Sumo güreşçisi 75 kilogramla başladığı sporda 150 kilograma ulaştı."), ("Muhabirin notu", "Bol yemek yiyip her gün antrenman yaptı. Sporu bırakan arkadaşları kilo verdi.")]),
   ("3 · Beyaz kaplan yavrusu", [("Haber", "Turuncu tüylü iki kaplanın beyaz tüylü bir yavrusu oldu."), ("Muhabirin notu", "Tüy rengiyle ilgili bir genin yapısı farklı. Ortam sıcaklığı da yiyecek de rengi değiştirmedi.")]),
   ("4 · Kakım kışlığını giydi", [("Haber", "Yazın kahverengi olan kakımın tüyleri kışın bembeyaz oldu."), ("Muhabirin notu", "Günler kısalınca beyaz tüyler çıktı. İlkbaharda aynı hayvan yeniden kahverengi oldu.")]),
   ("5 · Yatmayan çeltik", [("Haber", "Işın uygulanan tohumlardan biri, kısa boylu ve rüzgârda yatmayan bir çeltik verdi."), ("Muhabirin notu", "Tohumları her yıl farklı tarlalara ekildi, hepsi yine kısa boylu oldu.")]),
   ("6 · Yaprakları deliksiz kaldı", [("Haber", "Loş bir koridora konan devetabanı, deliksiz ve küçük yapraklar açtı."), ("Muhabirin notu", "Aynı bitkiden alınan dal, aydınlık pencere önünde delikli yapraklar açtı.")])]),
  dict(t="gorev", no=1, tur="Kanıtı ayıkla", k="Muhabirin notlarında türü ele veren sözlerin altını çiziniz. Her haber için en güçlü kanıtı tabloya yazınız.",
       tablo=dict(yuk=16, gen=["12mm","","12mm",""], bas=["No", "En güçlü kanıt", "No", "En güçlü kanıt"], satir=[
        ["<b>1</b>", ("?","Gen farklı; aşılanan ağaçlarda da sürüyor"), "<b>4</b>", ("?","İlkbaharda aynı hayvan eski rengine dönüyor")],
        ["<b>2</b>", ("?","Beslenme ve antrenmanla oluştu; bırakanlar zayıflıyor"), "<b>5</b>", ("?","Farklı tarlalarda da yavru bitkiler kısa boylu")],
        ["<b>3</b>", ("?","Genin yapısı farklı; ortam rengi değiştirmiyor"), "<b>6</b>", ("?","Aynı bitkinin dalı ışıkta delikli yaprak açıyor")]])),
  ],[
  dict(t="gorev", no=2, tur="Karar şemasını kur", k="Haberleri doğru kutuya götürecek iki “evet, hayır” sorusu yazınız. Altı haberi sorularınızla sınayıp numaralarını kutulara yerleştiriniz.", ciz=AGAC,
       cev="1. soru: Genlerin (DNA’nın) yapısı değişmiş mi? 2. soru: Değişikliğe bir çevre koşulu mu yol açmış? (ya da: Koşul değişince özellik de değişiyor mu?) Mutasyon: 1, 3, 5. Modifikasyon: 2, 4, 6."),
  dict(t="gorev", no=3, tur="Başlığı düzelt", k="Stajyerin attığı üç başlık da yanlış. Yanlışı bulup doğru başlığı yazınız.",
       tablo=dict(yuk=35, gen=["50mm","",""], bas=["Stajyerin başlığı", "Neden yanlış?", "Doğru başlık"], satir=[
        ["“Sumo güreşçisinin çocuğu 150 kiloluk olacak!” (2. haber)", ("?","Kilo, beslenme ve antrenmanla oluşmuş bir modifikasyondur; genlerin yapısı değişmediği için çocuğa geçmez."), ("?","Örnek: “Güreşçinin kilosu çocuğuna miras kalmaz”")],
        ["“Kakımın genleri her kış yeniden değişiyor!” (4. haber)", ("?","Genlerin yapısı değişmez, gün uzunluğuna bağlı olarak işleyişi değişir. Bu yüzden ilkbaharda eski rengine döner."), ("?","Örnek: “Günler kısaldı, kakım aynı genlerle beyaza büründü”")],
        ["“Işın verilen her bitki zarar görür, yararlı mutasyon olmaz!” (5. haber)", ("?","Mutasyonlar zararlı, yararlı ya da etkisiz olabilir. Kısa boy bu çeltiğin rüzgârda yatmasını önlemiştir."), ("?","Örnek: “Bir mutasyon çeltiği rüzgâra dayanıklı yaptı”")]])),
 ]],
 ogretmen=[
  ("Uygulama", ["5 dk: Haberler okunur, 1. görev yapılır. İkilide herkes üç haberi üstlenir.", "5 dk: Karar şeması. Önce sorular kurulur, sonra haberler denenir.", "5 dk: Başlıklar. İki ikili doğru başlıklarını birbirine okur."]),
  ("Kabul edilen farklı yanıtlar", ["1. soru “Bu özellik yavrulara geçiyor mu?” biçiminde de kurulabilir. Yalnız bu soru vücut hücresindeki mutasyonu kaçırabilir; bunu konuşunuz.", "1. haberde nektarin dalından alınan aşı, aynı genleri taşıyan bir çoğaltmadır; “yeni ağaçlarda da sürdü” kanıtı yeterlidir.", "Doğru başlık için bilimce doğru her cümle kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Modifikasyonda genler hiç işe karışmaz.” Sorunuz: Kakımın beyaz tüy yapabilmesi neye bağlı?", "“Çevrenin etkisiyle oluşan her değişiklik modifikasyondur.” Sorunuz: 5. haberde ışın da çevreden geldi, neden mutasyon dedik?", "“Mutasyon her zaman zararlıdır.” Sorunuz: Kısa boylu çeltik rüzgârda ne kazandı?"]),
  ("Puanlama", "Kanıt 6, soru 2, yerleştirme 6, düzeltilen başlık 3 puan; toplam 17 puan."),
  ("Destek", "Önce yalnız 1 ve 2. haber karşılaştırılır: “Birinde olup ötekinde olmayan nedir?” sorusundan 1. soruya ulaşılır."),
  ("Zenginleştirme", "Şemanın üçüncü kutusuna gidecek bir haber yazsınlar. (Örnek: Kahverengi gözlü melez anne babanın mavi gözlü çocuğu; çekinik genler bir araya gelmiştir, ne mutasyon ne modifikasyon gerekir.)"),
  ("Dayanak", "Program F.8.2.3.3. Nektarindeki tüysüzlük, beyaz kaplandaki tüy rengi ve ışınla elde edilen kısa boylu çeltik çeşitleri bilinen gen değişikliklerine; kakımın kış tüyü ve devetabanının yaprakları çevre etkisine dayanır. Gazete, sporcu ve haber ayrıntıları kurgudur."),
 ],
 istem={"F.8.2.3.3_E3_G1": "Wide 16:9 scene of a newspaper editor's desk in the morning, seen from slightly above. On the left, a woman editor with glasses sits facing right, holding a pencil and looking puzzled. On the desk in front of her lie exactly three large loose photo prints, clearly visible: the first shows a brown stoat with a white belly in summer grass, the second shows the same stoat completely white with a black tail tip on snow, the third shows a white tiger cub with dark stripes sitting beside an orange tiger. A cup of tea in a tulip-shaped glass and a desk lamp stand at the right. Papers have only plain grey lines, no writing. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
)
