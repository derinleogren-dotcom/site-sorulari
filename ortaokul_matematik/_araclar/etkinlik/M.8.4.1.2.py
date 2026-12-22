import math as _m
def _eks(x0, w, kat, ust, ad, k=.92, ta=40):
    """Boş eksen; yükseklik px = k · değer"""
    H = 40 + ust * k; o = K.yaz(x0 - 44, 22, ad, 15, K.K, "start", 700); a = w / len(kat)
    for v in range(0, ust + 1, ta // 2): o += K.cz(x0, H - v * k, x0 + w, H - v * k, K.C if v == 0 else ("#aab5c3" if v % ta == 0 else "#dfe4ea"), 1.6 if v == 0 else 1) + (K.yaz(x0 - 8, H - v * k + 5, v, 15, a="end") if v % ta == 0 else "")
    o += K.cz(x0, 34, x0, H, K.C, 1.6)
    for i, n in enumerate(kat): o += K.yaz(x0 + a * (i + .5), H + 20, n, 15)
    return o, (lambda i, v: (x0 + a * (i + .5), H - v * k)), H
def _sut(x0, w, kat, L, ust, ad, r="#7ea6f5", b=44, k=.92, ta=40):
    o, f, H = _eks(x0, w, kat, ust, ad, k=k, ta=ta)
    for i, v in enumerate(L): x, y = f(i, v); o += K.dik(x - b / 2, y, b, H - y, r, K.C, sw=1.2)
    return o
def _dai(cx, cy, r, L, ic, renk=None):
    o = ""; a = -90; p = lambda t, q: (cx + q * _m.cos(_m.radians(t)), cy + q * _m.sin(_m.radians(t)))
    for i, (d, t) in enumerate(zip(L, ic)):
        (x1, y1), (x2, y2) = p(a, r), p(a + d, r); xm, ym = p(a + d / 2, r * .62)
        o += f'<path d="M{cx} {cy}L{x1:.1f} {y1:.1f}A{r} {r} 0 {int(d>180)} 1 {x2:.1f} {y2:.1f}Z" fill="{(renk or K.ACIK)[i]}" stroke="{K.C}" stroke-width="1.8"/>'
        for j, l in enumerate(t.split("|")): o += K.yaz(xm, ym + 5 + 18 * (j - (t.count("|")) / 2), l, 15, w=700)
        a += d
    return o
TUR, TS = ["Roman", "Öykü", "Bilim", "Çizgi roman"], [90, 60, 50, 40]
KOY, KD, KS = ["Akpınar", "Beyören", "Çamlı", "Dereiçi"], [120, 105, 90, 45], [80, 70, 60, 30]
AY, AS = ["Eylül", "Ekim", "Kasım", "Aralık", "Ocak", "Şubat"], [240, 220, 180, 120, 60, 100]
def _cv(x): return '<g class="cvp" display="none">' + x + "</g>"
R = ["#f3b5ad", "#fbdcd8", "#f3b5ad", "#fbdcd8"]
g1 = K.svg(760, 270, _sut(60, 380, TUR, TS, 100, "Kitap sayısı", k=2, ta=20) + f'<circle cx="620" cy="138" r="112" fill="#fff" stroke="{K.C}" stroke-width="2"/>' + _cv(_dai(620, 138, 112, [135, 90, 75, 60], ["Roman|135°", "Öykü|90°", "Bilim|75°", "Çizgi r.|60°"], renk=R)) + f'<circle cx="620" cy="138" r="3.5" fill="{K.C}"/>' + K.cz(620, 138, 620, 26, K.C, 1.8))
_o, _f, _H = _eks(330, 400, KOY, 80, "Kitap sayısı", k=2.2, ta=20)
g2 = K.svg(760, 250, _dai(120, 128, 110, KD, [f"{n}|{d}°" for n, d in zip(KOY, KD)]) + _o + _cv("".join(K.dik(_f(i, v)[0] - 24, _f(i, v)[1], 48, _H - _f(i, v)[1], R[0], "#c0392b") for i, v in enumerate(KS))))
_o, _f, _H = _eks(150, 590, AY, 240, "Kitap sayısı", k=.7)
_o += K.yaz(14, _H + 44, "Alınan kitap", 16, K.K, "start", 700) + "".join(K.yaz(_f(i, 0)[0], _H + 44, v, 17, w=700) for i, v in enumerate(AS))
g3 = K.svg(760, 262, _o + _cv("".join(K.cz(*_f(i, AS[i]), *_f(i + 1, AS[i + 1]), "#c0392b", 2.8) for i in range(5)) + "".join(f'<circle cx="{_f(i, v)[0]:.1f}" cy="{_f(i, v)[1]:.1f}" r="5.5" fill="#c0392b"/>' for i, v in enumerate(AS))))
S = "<style>.cvp{display:inline}</style>"
def arac():
    o = K.dik(20, 30, 250, 100, "#cfe0ff", K.C, 10, 2) + f'<path d="M270 60h46l28 34v36h-74Z" fill="#7ea6f5" stroke="{K.C}" stroke-width="2"/><path d="M284 70h27l19 24h-46Z" fill="#fff" stroke="{K.C}" stroke-width="1.6"/>' + K.dik(40, 48, 208, 62, "#fff", K.C, 3, 1.6)
    x = 46
    for i, (w, h) in enumerate([(14, 46), (18, 52), (12, 40), (16, 50), (20, 44), (13, 53), (17, 47), (15, 38), (19, 51), (12, 45), (16, 53)]): o += K.dik(x, 109 - h, w, h, K.ACIK[i % 5], K.C, 1, 1.3); x += w + 2
    for c in (76, 296): o += f'<circle cx="{c}" cy="132" r="20" fill="#46566b" stroke="{K.C}" stroke-width="2"/><circle cx="{c}" cy="132" r="8" fill="#fff"/>'
    return K.svg(364, 160, o)
E = dict(kod="M.8.4.1.2", sinif=8, cikti="Verileri sütun, daire veya çizgi grafiği ile gösterir ve bu gösterimler arasında uygun olan dönüşümleri yapar.", tur="Karar verme (konu sonu)", ad="Panoya Hangi Grafik Asılsın?", calisma="Grup çalışması (3-4 kişi)", sure="40 dakika",
 amac="Aynı kaydı farklı grafiklerle göstermek ve soruya en uygun grafiği kanıtla seçmek.",
 giris="<p>Belediyenin gezici kütüphane aracı dört köye kitap götürmektedir. Görevli Sevgi, köylülerin ödünç aldığı kitapları üç ayrı kayıtta tutmuştur: türler, köyler ve aylar.</p><p>Belediye girişindeki panoda ise tek grafiklik yer vardır. Hangi grafiğin asılacağına grubunuz karar verecektir.</p>",
 gorsel=arac(), gorsel_mm=64, kes=3,
 gorevler=[
  ("SÜTUNDAN DAİREYE", "Sütun grafiği, eylülde alınan 240 kitabın türlerini gösteriyor. Merkez açıları hesaplayıp daireyi açıölçerle bölünüz.", [("svg", g1, 172), ("tablo", ["Tür", "Roman", "Öykü", "Bilim", "Çizgi roman", "Toplam"], [["Kitap sayısı"] + [C(z) for z in ("90", "60", "50", "40")] + ["240"], ["Merkez açı"] + [C(z) for z in ("135°", "90°", "75°", "60°")] + [C("360°")]], [1.3, 1, 1, 1, 1.2, 1], 9)], S + "240 kitap 360° olduğundan bir kitaba 1,5° düşer: 90 · 1,5 = 135°."),
  ("DAİREDEN SÜTUNA", "Daire grafiği, aynı 240 kitabın köylere dağılımını gösteriyor. Her köyün kitap sayısını bulup sütun grafiğini çiziniz.", [("svg", g2, 172), ("satir", 2)], S + "Akpınar 80, Beyören 70, Çamlı 60, Dereiçi 30. Örnek: 240 · 120 ÷ 360 = 80."),
  ("AYLARI GÖSTER", "Eksenin altında altı ayda alınan kitap sayıları yazıyor. Azalıp artmayı en iyi gösterecek grafiği seçip çiziniz.", [("svg", g3, 150)], S + "Zaman içindeki değişim için çizgi grafiği uygundur. En büyük azalış 60 kitaptır: kasımdan aralığa ve aralıktan ocağa."),
  ("KANITLARI KULLAN VE KARAR VER", "Her soruya en uygun kaydı ve grafiği seçiniz. Sonra panoya asacağınız grafiği yazıp en az iki kanıtla savununuz.", [("kart", [("Belediye başkanı", "“Gelecek kış hangi ay sefer sayısını azaltalım?”"), ("Kitap alım görevlisi", "“Alınan kitapların ne kadarı roman? Bütçeyi buna göre böleceğim.”"), ("Aracın sürücüsü", "“Hangi köyde kaç kitap verildi, köyler arasında fark ne kadar?”"), ("Pano", "Tek grafik sığar. Önünden geçenler kısa süre bakar. En çok sorulan soru, seferlerin ne zaman azalacağıdır.")]), ("tablo", ["Soran", "Kullanacağı kayıt", "En uygun grafik", "Neden bu grafik?"], [["Başkan", C("Aylar"), C("Çizgi"), C("Zamanla değişimi gösterir.")], ["Alım görevlisi", C("Türler"), C("Daire"), C("Parçanın bütündeki payını gösterir.")], ["Sürücü", C("Köyler"), C("Sütun"), C("Sayılar karşılaştırılır, fark okunur.")]], [1.2, 1.3, 1.3, 3.4], 8), ("satir", 4)], "Beklenen karar: ayların çizgi grafiği. Panoda en çok sorulan soruyu yanıtlar; ocaktaki en düşük değer (60 kitap) bir bakışta görülür. Başka grafiği seçen grup, hangi okura yaradığını ve neyi gösteremediğini iki kanıtla yazarsa kabul edilir."),
  ("DÖNÜŞÜR MÜ?", "Sürücü, köylerin belediyeye uzaklığını (12, 18, 25 ve 30 km) daire grafiğiyle göstermek istiyor. Bu isteğin uygun olup olmadığını gerekçesiyle yazınız.", [("satir", 2)], "Uygun değildir. Uzaklıkların toplamı anlamlı bir bütün oluşturmaz, dilimler bir bütünün payını göstermez. Uzaklıklar sütun grafiğiyle karşılaştırılır."),
  ("ÇALIŞMAMI DEĞERLENDİRİYORUM", "Her satırda size uyan kutuyu işaretleyiniz.", [("tablo", ["", "Evet", "Kısmen", "Henüz değil"], [["Merkez açıların toplamını denetledim.", "☐", "☐", "☐"], ["Grafiği seçerken soruyu dikkate aldım.", "☐", "☐", "☐"]], [4, 1, 1, 1.3], 6)], None)],
 ogretmen=[("Süreç", "Uygun dönüşümleri yapma (1 ve 2. görev), veriye uygun gösterimi seçip çizme (3), amaca göre karar verme (4), uygun olmayan dönüşümü ayırt etme (5)."),
  ("Hazırlık", "Her gruba açıölçer, cetvel ve hesap makinesi veriniz."),
  ("Uygulama", ["11 dk: 1. görev. Açılar bölüşülerek hesaplanır, toplam 360° ile denetlenir, daire çizilir.", "8 dk: 2. görev.", "7 dk: 3. görev. Grafik türü çizimden önce konuşulur.", "9 dk: 4. görev. İki grup kararını sınıfa savunur.", "5 dk: 5 ve 6. görevler."]),
  ("Kabul edilen farklı yanıtlar", ["1. görevde dilimlerin sırası değişebilir, açıda 2°'lik çizim payı kabul edilir.", "3. görevde sütun grafiği çizen gruba değişimin nasıl okunacağı sorulur; değerler doğruysa çizim kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["Kitap sayısını derece diye yazar. Sorunuz: 90, 60, 50 ve 40'ı toplayınca 360 oluyor mu?", "Yüzdeyle dereceyi karıştırır. Sorunuz: Dairenin tamamı kaç derece? Yarısı kaç kitap?", "“Her veri her grafiğe çevrilir.” Sorunuz: Uzaklıkları toplayınca çıkan 85 km neyin bütünüdür?"]),
  ("Destek", "“240 kitap 360°, 120 kitap 180°, 60 kitap 90°” merdivenini yazdırınız; öteki sayılara buradan geçsinler."),
  ("Zenginleştirme", "Türlerin ve köylerin yüzdelerini bulsunlar: roman yüzde 37,5; Dereiçi yüzde 12,5."), ("Dayanak", "2018 programı M.8.4.1.2. Köyler ve veriler kurgudur.")],
 puanlama=[["Dönüştürme", "Bütün açılar ve kitap sayıları doğru", "Bir ya da iki değer yanlış", "Oran kurar ama değerlerin çoğu yanlış"], ["Çizim", "Üç grafik de doğru; eksen, ad ve dilimler tam", "Grafiklerden birinde değer ya da ad hatası var", "Yalnız bir grafik doğru"], ["Grafik seçme", "Üç soruya da uygun grafiği gerekçesiyle seçer", "İki soruya uygun grafiği gerekçesiyle seçer", "Grafikleri gerekçesiz seçer"], ["Karar", "Kararını en az iki kanıtla savunur, grafiğin gösteremediğini de yazar", "Kararını iki kanıtla savunur", "Kararını tek kanıtla ya da kanıtsız yazar"]])
