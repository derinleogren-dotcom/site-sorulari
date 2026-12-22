_g = '<path d="M20 176Q190 170 250 120T470 40" stroke="#a9c1f7" stroke-width="16" fill="none"/>' + f'<g transform="translate(330 72) rotate(-26)"><path d="M-46 14H40q12 0 12 -12M-34 14v-8M26 14v-8" stroke="{K.C}" stroke-width="4" fill="none"/><path d="M-40 4L26 4L34 -6L-6 -12L-36 -8Z" fill="#d9465f" stroke="{K.C}" stroke-width="1.6"/><circle cx="-47" cy="-5" r="10" fill="#f7c948" stroke="{K.C}" stroke-width="1.6"/></g>' + f'<rect x="112" y="6" width="22" height="16" rx="3" fill="#5b6b7a"/><circle cx="123" cy="92" r="72" fill="#fff" stroke="#33414e" stroke-width="7"/>' + K.dik(66, 66, 114, 46, "#1f2a33", rx=6) + K.yaz(123, 99, "52,407", 32, "#a7f3a0", w=700) + K.yaz(123, 136, "saniye", 19, w=700) + K.yaz(400, 178, "Kayan: Ömer", 21, K.K, w=700)
def _yuz(d):
    o = ""; q = 18
    for t, (ad, n) in enumerate((("Ömer ile Asya: 0,4 s", 40), ("Asya ile Deniz: 0,27 s", 27), ("Deniz ile Eymen: 0,06 s", 6))):
        x0 = 14 + 246 * t; o += K.yaz(x0 + 90, 18, ad, 17, K.K, w=700)
        for i in range(100): o += K.dik(x0 + i // 10 * q, 28 + i % 10 * q, q, q, "#f59e0b" if d and i < n else "#fff", "#7f8ea3", sw=1)
        o += K.dik(x0, 28, 10 * q, 10 * q, "none", K.C, sw=2)
    return K.svg(700, 216, o)
def _k(*a): return " + ".join(KS(*z) if isinstance(z, tuple) else str(z) for z in a)
E = dict(kod="MAT.6.1.5", sinif=6, cikti="Gerçek yaşam durumlarında ondalık gösterimlerin basamak değerlerini kesirlerden yararlanarak yorumlayabilme", tur="Pekiştirme (konu bitince)", ad="Saniyenin Küçük Parçaları", calisma="Bireysel, sonra ikili denetim", sure="15 dakika",
 amac="Ondalık yazılan derecelerdeki her rakamın değerini kesirlerle ve çizimle açıklamak.",
 giris="<p>Erzurum'daki kızak yarışında kronometre, saniyenin binde birine kadar ölçer. Kızaklar o kadar hızlıdır ki birinciyi çoğu zaman virgülden sonraki rakamlar belirler.</p><p>Zaman hakemi Nil, derecelerdeki her rakamın ne anlattığını bilmek zorundadır. Bugün Nil'in yerine siz geçiyorsunuz.</p>",
 gorsel=K.svg(490, 194, _g), gorsel_mm=80, kes=3,
 gorevler=[
  ("DERECELERİ PARÇALARINA AYIR", "Örneğe bakıp boş yerleri doldurunuz. Değeri 0 olan basamağa 0 yazınız.", [("tablo", ["Yarışçı", "Derece (s)", "Onlar", "Birler", "Onda birler", "Yüzde birler", "Binde birler"], [
    [O("Eymen"), O("53,182"), O("50"), O("3"), O(KS(1, 10)), O(KS(8, 100)), O(KS(2, 1000))],
    ["Ömer", "52,407", C("50"), C("2"), C(KS(4, 10)), C("0"), C(KS(7, 1000))],
    ["Lina", "49,06", C("40"), C("9"), C("0"), C(KS(6, 100)), C("0")],
    ["Deniz", C("51,039"), "50", "1", "0", KS(3, 100), KS(9, 1000)],
    ["Asya", C("50,8"), "50", "0", KS(8, 10), "0", "0"]], [1.1, 1.2, .9, .9, 1.2, 1.2, 1.2], 12.5)], None),
  ("FARKI KARTTA GÖSTER", "Başka bir turda yarışçılar arasındaki farklar şöyledir. Her kart 1 saniyedir; farkları boyayıp tabloyu doldurunuz.", [("svg", _yuz(0), 160, _yuz(1)), ("tablo", ["Fark (s)", "Dolu sütun (onda bir)", "Artan tek kare (yüzde bir)", "Kesirlerin toplamı olarak"], [["0,4", C("4"), C("0"), C(KS(4, 10))], ["0,27", C("2"), C("7"), C(_k((2, 10), (7, 100)))], ["0,06", C("0"), C("6"), C(KS(6, 100))]], [1, 1.7, 1.9, 2.4], 12)], "En büyük fark 0,4 s'dir: 40 küçük kare kaplar. 0,27'lik fark 27, 0,06'lık fark 6 kare kaplar."),
  ("PANODAKİ ETİKETLER", "Nil'in yardımcısı dört etiket yazmıştır. Her etiketi denetleyip yanlışsa doğrusunu ve yardımcının neyi karıştırdığını yazınız.", [("tablo", ["Etiket", "Yardımcının yazdığı", "Denetim notum"], [
    ["1", f"52,08 = {_k(50, 2, (8, 10))}", C(f"Yanlış: {_k(50, 2, (8, 100))}. Onda birler basamağındaki 0'ı atlamış.")],
    ["2", f"41,605 = {_k(40, 1, (6, 10), (5, 1000))}", C("Doğru. Yüzde birler basamağı 0'dır, yazmak gerekmez.")],
    ["3", "\"52,8 ile 52,08 aynı derecedir, 0 değer katmaz.\"", C(f"Yanlış. Birinde 8'in değeri {KS(8, 10)}, ötekinde {KS(8, 100)}. 52,08 daha kısa süredir. Araya giren 0, 8'in yerini değiştirir.")],
    ["4", "\"0,300 s, 0,3 s'den uzundur. Çünkü 300, 3'ten büyüktür.\"", C(f"Yanlış. {KS(300, 1000)} = {KS(3, 10)}; iki süre eşittir. Virgülden sonrasını doğal sayı gibi okumuş.")]], [.7, 3.4, 4.6], 23)], None),
  ("KİMİN DERECESİ KAYIP?", "Panoda 0, 4, 5 ve 6 rakamları birer kez kullanılmıştır. İpuçlarına uyan iki derece vardır; ikisini de bulup yolunuzu yazınız.", [("kart", [("1. ipucu", f"6 rakamının basamak değeri: {KS(6, 100)}"), ("2. ipucu", "Virgülden önce iki rakam vardır. Derece 50 saniyeden uzundur.")]), ("satir", 3)], "54,06 s ve 50,46 s. 6, yüzde birler basamağındadır. Onlar basamağında 5 olmalıdır; 4 ile başlayan derece 50'den kısadır. Kalan 0 ve 4, birler ile onda birler basamağına iki türlü yerleşir."),
  ("SIRA SENDE", "Virgülden sonra üç basamağı olan bir derece seçiniz. Dereceyi söylemeden, rakamların basamak değerleriyle ipucu yazıp arkadaşınıza buldurunuz.", [("tablo", ["İpuçlarım (basamak değerlerini kesirle yazıyorum)", "Arkadaşımın bulduğu derece", "Tuttu mu?"], [[C(f"Örnek: Tam kısmım 48. İçimde {KS(2, 10)} ve {KS(5, 1000)} var, yüzde birim yok."), C("48,205"), C("Evet")]], [4, 2, 1], 24)], "İpuçlarına tam olarak bir derece uyuyorsa kabul edilir.")],
 ogretmen=[("Dersteki yeri", "Basamak değerleri paydası 10, 100 ve 1000 olan kesirlerle yazıldıktan sonra yapılır. Çözümleme ve kurma (1), modelle gösterme (2), hata bulma (3), koşula göre kurma (4) ve üretme (5) görevleri vardır."),
  ("Uygulama", ["3 dk: 1. görev bireysel yapılır, yanındakiyle denetlenir.", "4 dk: 2. görevde önce kartlar boyanır, sonra tablo doldurulur.", "4 dk: 3. görevde ikililer ikişer etiketi paylaşır, birbirine anlatır.", "2 dk: 4. görev ikili yapılır.", "2 dk: 5. görevde kâğıtlar değiştirilir."])]
 + [("Kabul edilen farklı yanıtlar", ["2. görevde 0,4 için 40 tek kare boyayan öğrenci de doğrudur; bunun 4 sütun ettiğini göstermesi istenir.", f"0,27 için {KS(27, 100)} yazılışı doğrudur, toplam olarak da yazdırılır.", "4. görevde deneyerek bulan öğrenci, 6 ile 5'in yerinin neden değişmediğini söylerse yanıtı tamdır."]),
  ("Olası yanılgılar ve sorulacak soru", ["\"0,06, 0,4'ten büyüktür, çünkü 6 > 4.\" Sorunuz: Hangisi için daha çok kare boyadınız?", "\"0,27'de 7 onda birdir, çünkü sondadır.\" Sorunuz: Virgülden hemen sonra hangi rakam geliyor?", "Kısa süreyi kaybeden sanır. Sorunuz: Yarışı 49 saniyede bitiren mi, 53 saniyede bitiren mi öndedir?"]),
  ("Destek", "Öğrenci dereceyi, sütunlarında onlar, birler, onda birler, yüzde birler ve binde birler yazan tabloya rakam rakam yerleştirerek başlar."),
  ("Zenginleştirme", "4. görev için tek yanıt bırakan bir üçüncü ipucu yazsınlar. Örnek: \"Onda birler basamağının değeri 0'dır.\" yalnız 54,06'yı bırakır."),
  ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.6.1.5. Yarışçılar ve dereceler kurgudur.")])
