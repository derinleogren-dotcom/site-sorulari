SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
DUZEN = '''<svg viewBox="0 0 560 96" width="134mm"><path d="M20 70H540" stroke="#8a6230" stroke-width="4"/><rect x="60" y="34" width="110" height="34" rx="8" fill="#9ec9e8" stroke="#2f6a94" stroke-width="2"/><path d="M170 50q90-16 180 0q-90 16-180 0z" fill="none" stroke="#c9682a" stroke-width="4"/><path d="M350 50h40m-9-7l10 7-10 7" fill="none" stroke="#c01f1f" stroke-width="2.6"/>
<g font-size="15"><text x="115" y="56" text-anchor="middle">Kalem kutusu</text><text x="260" y="30" text-anchor="middle">Paket lastiği</text><text x="400" y="55" fill="#c01f1f">Yavaşça çekiniz</text></g><path d="M170 80H350M170 75v10M350 75v10" stroke="#0b5e44" stroke-width="1.8"/><text x="362" y="90" font-size="15" fill="#0b5e44">Lastiğin boyu (cm)</text></svg>'''
E = dict(
 kod="FB.5.2.1", sinif=5, tur="Keşif (konudan önce)", baslik="Hangi Köpek Daha Çok Çekiyor?", bicim="İkili çalışma", sure="15 dakika",
 kazanim="Kuvveti büyüklüğü ile operasyonel tanımlayabilme",
 amac="Bir çekişin ne kadar güçlü olduğunu gözle görülür duruma getirmenin yolunu aramak.",
 istem={"FB.5.2.1_E1_G1": "A park path in side view. In the CENTRE a young dog walker stands and holds two identical red elastic rubber leashes, one in each hand. On the LEFT a tiny brown dog leans forward and pulls away hard to the left: its red leash is stretched very long, thin and perfectly straight. On the RIGHT a very big shaggy white dog sits calmly on the grass: its red leash is short, thick and hangs loosely in a curve. Trees in the background." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.5.2.1_E1_G1", en=74, metin="<p>Köpek gezdiricisi Tuna’nın iki tasması birbirinin aynısı; ikisi de esneyen lastikten yapılmış. Bir ucunda minik Fındık, öteki ucunda kocaman Pamuk var.</p><p>Yoldan geçen biri, “Büyük olan seni çok yoruyordur!” diyor. Tuna gülümsüyor.</p>"),
  dict(t="gorev", no=1, tur="Gözlem", k="Resme göre hangi köpek daha güçlü çekiyor? Bunu resimdeki hangi ayrıntıdan anladığınızı yazınız.", satir=2,
       cev="Fındık (küçük köpek). Aynı lastik tasmalardan onunki daha çok uzamış, düz ve incelmiş. Pamuk’unki kısa ve gevşek."),
  dict(t="gorev", no=2, tur="Tahmin et, sonra dene", k="Bir paket lastiğini eşyaya takıp eşyayı masada yavaşça çekeceksiniz. Önce tahminlerinizi yazınız, sonra eşya kaymaya başlarken lastiğin boyunu cetvelle ölçünüz.", ciz=DUZEN,
       tablo=dict(yuk=9, gen=["38mm", "29mm", "40mm", "32mm", ""], bas=["Çekilen eşya", "Tahminim: Lastiğin boyu (cm)", "Gerekçem", "Ölçtüm (cm)", "Konu sonunda: Düzeltmem"], satir=[
        ["Kalem kutusu", ("?", "Serbest"), ("?", "Serbest"), ("?", "Örnek: 9"), ("?", "Konu bitince")],
        ["Kalın bir kitap", ("?", ""), ("?", ""), ("?", "Örnek: 12"), ("?", "")],
        ["Üst üste iki kalın kitap", ("?", ""), ("?", ""), ("?", "Örnek: 16"), ("?", "")]])),
  dict(t="gorev", no=3, tur="Bir yol bul", k="Tuna, başka şehirdeki arkadaşına telefonda Fındık’ın ne kadar güçlü çektiğini <b>sayıyla</b> anlatacak. Arkadaşının elinde Tuna’nın lastiği yok. Bir yol önerip çiziniz ya da yazınız.", kutu=24, kutu_gizle=1,
       cev="Her gerekçeli öneri kabul edilir. Örnek: İkisi de aynı lastikten alır, uzama boyunu cetvelle ölçüp söyler. Konu sonunda beklenen: Herkesin kullandığı ortak bir araç ve ortak bir birim gerekir."),
  dict(t="gorev", no=4, tur="Bağ kur", k="Güçlü çekildiğinde ya da itildiğinde şekli değişen iki eşya yazınız.", satir=1,
       cev="Örnek: Trambolin, saç lastiği, sünger, yatak yayı."),
 ]],
 ogretmen=[
  ("Dersteki yeri", "Kuvvetin ölçülmesine başlamadan hemen önce yapılır, puanlanmaz. Öğrencinin kâğıdında “dinamometre” ve “newton” sözcükleri bilerek geçmez; tahminler görülmeden siz de söylemeyiniz."),
  ("Hazırlık", ["İkili başına 1 paket lastiği (boyu en az 6–8 cm), cetvel, 1 kalem kutusu, 2 kalın kitap.", "Lastiği kutunun fermuar halkasına takınız; kitapta lastiği kapağa geçiriniz ya da kitabı iple bağlayıp lastiği ipe takınız.", "Denemeden önce bir ölçümü siz yapınız. Lastik iki kitapta kopacak gibi oluyorsa daha kalın lastik veriniz."]),
  ("Güvenlik", "Lastik yüze doğru çekilmez, kimseye yöneltilmez. Boyu ilk boyunun iki katını çok aşarsa çekme bırakılır."),
  ("Beklenen açıklama", "Aynı lastik, daha büyük kuvvetle çekilince daha çok uzar. Uzama ölçülürse kuvvetler sayıyla karşılaştırılabilir. Kuvveti ölçen araç (dinamometre) bu düşünceyle çalışır; birimi newtondur (N). Ölçümler lastiğe, masaya ve kitaba göre değişir; sıralama değişmez."),
  ("Olası yanılgılar ve sorulacak soru", ["“Büyük olan hep daha güçlü çeker.” Sorunuz: Pamuk’un tasması neden gevşek?", "“Güç, gözle görülmediği için ölçülemez.” Sorunuz: Lastikte ne değişti? Bunu ölçebildiniz mi?", "“Farklı lastikle de aynı sayıyı buluruz.” Sorunuz: Komşu ikilinin kalın lastiği aynı kitapta ne kadar uzadı?"]),
  ("Geri dönüş", "Dinamometreyle ilk ölçümler yapıldıktan sonra aynı eşyalar dinamometreyle çekilir. Son sütuna newton olarak okunan değer ve tahminin düzeltilmişi yazılır; 3. görevdeki öneri yeniden okunur."),
  ("Destek", "Sayı tahmin edemeyen öğrenciden yalnız “en çok, orta, en az” sıralaması isteyiniz."),
  ("Zenginleştirme", "Aynı kitabı ince ve kalın lastikle çekip boyları karşılaştırsınlar: Hangi lastik küçük farkları daha iyi gösteriyor?"),
  ("Dayanak", "Program FB.5.2.1. Öykü ve örnek ölçümler kurgudur, sıralama sınıfta denenerek görülebilir."),
 ])
