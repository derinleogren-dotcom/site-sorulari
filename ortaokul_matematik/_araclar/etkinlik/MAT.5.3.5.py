RK = "#c0392b"; hy = K.math.hypot
def cer(x, y, w, h): return K.dik(x, y, w, h, "#fbfcff", "#8aa5e6", 8, 1.4)
def isik(a, b, no=None, e1=24, e2=24, renk=K.M, w=2.6):
    """a'dan b'ye giden, iki ucundan taşan ışık; numara a'nın gerisine yazılır."""
    d = hy(b[0]-a[0], b[1]-a[1]); x, y = (b[0]-a[0])/d, (b[1]-a[1])/d; p, q = (a[0]-e1*x, a[1]-e1*y), (b[0]+e2*x, b[1]+e2*y)
    return K.cz(*p, *q, renk, w) + (K.yaz(p[0]-11*x, p[1]-11*y+6, no, 17, renk if renk == RK else K.K, w=700) if no else "")
def kapali(N, ox=0, oy=0, renk=K.M, bas=1, dol=None, e=22):
    N = [(x+ox, y+oy) for x, y in N]; n = len(N)
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in N)}" fill="{dol}"/>' if dol else "") + "".join(isik(N[i-1], N[i], str(i + bas), e, e, renk) for i in range(n))
# giriş: karanlık sahnede ışıklar
def lamba(x, y, r): return f'<circle cx="{x}" cy="{y}" r="9" fill="#46566b" stroke="#cfd8e3" stroke-width="1.6"/><circle cx="{x}" cy="{y}" r="4" fill="{r}"/>'
def hzm(x1, y1, x2, y2, r): return f'<g stroke-linecap="round"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="9" opacity=".28"/><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="2.6"/></g>'
_L = [(28, 60, 372, 96, "#7dd3fc"), (330, 24, 250, 222, "#fca5a5"), (372, 190, 52, 196, "#86efac"), (40, 226, 120, 26, "#fde68a")]
gir = K.svg(400, 250, K.dik(2, 2, 396, 246, "#17223a", "#0b1220", 10, 2) + "".join(hzm(*z) for z in _L) + "".join(lamba(z[0], z[1], z[4]) for z in _L))
# 1. görev: altı düzen
def duz(n, r, t0, ez=1): return [(r*K.math.cos(K.math.radians(t0 + 360*i/n)), ez*r*K.math.sin(K.math.radians(t0 + 360*i/n))) for i in range(n)]
W, H = 224, 182
A_ = [(62, 132), (168, 126), (96, 52)]; B_ = [(62, 128), (168, 134), (152, 56), (78, 62)]
F_ = [(x*1.06, y) for x, y in duz(5, 52, 100)]; Y_ = [(x*1.12, y) for x, y in duz(6, 52, 14)]
P_ = isik((50, 110), (180, 80), "1", 12, 12) + isik((72, 128), (140, 26), "2", 4, 12) + isik((50, 66), (180, 36), "3", 12, 12)
T_ = "".join(isik((112 - 68*K.math.cos(K.math.radians(t)), 82 + 58*K.math.sin(K.math.radians(t))), (112 + 68*K.math.cos(K.math.radians(t)), 82 - 58*K.math.sin(K.math.radians(t))), n, 0, 0) for t, n in ((8, "1"), (62, "2"), (128, "3")))
def alti(dol):
    o = ""
    for i, ic in enumerate((lambda: kapali(A_, dol=dol), lambda: P_, lambda: kapali(B_, dol=dol), lambda: kapali(F_, 114, 92, dol=dol), lambda: T_, lambda: kapali(Y_, 114, 92, dol=dol, e=18))):
        x, y = 2 + (i % 3)*232, 2 + (i // 3)*(H + 8); o += f'<g transform="translate({x} {y})">' + cer(0, 0, W, H) + K.yaz(12, 23, "KLMNPR"[i], 18, K.C, "start", 700) + (f'<g transform="translate(0 12)">{ic()}</g>' if i in (1, 4) else ic()) + "</g>"
    return K.svg(692, 2*H + 14, o)
# 3. görev
def iki(h, ic=("", ""), ust=("", "")): return K.svg(692, h + 6, "".join(f'<g transform="translate({2 + i*350} 2)">' + cer(0, 0, 338, h) + K.yaz(12, 23, ust[i], 17, K.K, "start", 700) + ic[i] + "</g>" for i in (0, 1)))
c3 = iki(196, (kapali([(x*1.35, y) for x, y in duz(5, 62, 80)], 170, 106, RK, dol="#fdeeec"), kapali([(x*1.4, y) for x, y in duz(7, 66, 80)], 170, 106, RK, dol="#fdeeec", e=16)), ("5 ışık", "7 ışık"))
# 4. görev: 1 ile 3 paralel başlangıç
_b = isik((92, 150), (122, 40), "1", 14, 14) + isik((92, 150), (238, 150), "2", 40, 40) + isik((238, 150), (268, 40), "3", 14, 14)
_y = lambda x1, t: x1 + 30*t  # y = 150 − 110·t yüksekliğinde ışığın yeri
_p = lambda x1, t: (_y(x1, t), 150 - 110*t)
_d1 = [_p(92, 0), _p(238, 0), _p(238, .72), _p(92, .55)]; _d2 = [_p(92, 0), _p(238, 0), _p(238, .45), (182, 48), _p(92, .45)]
_pol = lambda N: f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in N)}" fill="#fdeeec"/>'
s4 = iki(192, (_b, _b), ("Bir ışık ekleyiniz", "İki ışık ekleyiniz"))
c4 = iki(192, (_pol(_d1) + _b + isik(_d1[2], _d1[3], "4", 40, 34, RK), _pol(_d2) + _b + isik(_d2[2], _d2[3], "4", 34, 26, RK) + isik(_d2[3], _d2[4], "5", 26, 34, RK)), ("Dörtgen oldu", "Beşgen oldu"))
# 5. görev
_u = [(90, 124), (258, 120), (176, 34)]
c5 = K.svg(346, 156, cer(2, 2, 338, 150) + f'<polygon points="{_u[0][0]},{_u[0][1]} {_u[1][0]},{_u[1][1]} 212.9,72.7 137.3,74.5" fill="#fff3c9"/><polygon points="212.9,72.7 137.3,74.5 {_u[2][0]},{_u[2][1]}" fill="#c9ecd9"/>' + kapali(_u, renk=RK, e=10) + isik((137.3, 74.5), (212.9, 72.7), "4", 60, 60, RK) + K.yaz(175, 66, "üçgen", 15, K.C, w=700) + K.yaz(175, 106, "dörtgen", 15, K.C, w=700))
yan = lambda s, m: f'<div style="display:flex;gap:4mm;align-items:center;text-align:left"><div style="width:90mm">{s}</div><div style="flex:1">{m}</div></div>'
E = dict(kod="MAT.5.3.5", sinif=5, cikti="Çokgenleri düzlemde ardışık olarak kesişen doğruların oluşturduğu kapalı şekiller olarak yorumlayabilme", tur="Yapılandırma (konu sırasında)", ad="Işıklardan Şekle", calisma="İkili çalışma", sure="30 dakika",
 amac="Birbirini sırayla kesen doğruların ne zaman kapalı bir şekil oluşturduğunu bulmak.",
 giris="<p>Işık tasarımcısı Tuğrul, konserde sahnenin zeminine ince ışıklar düşürüyor. Işıklar dümdüzdür ve sahnenin iki yanına doğru uzayıp gider. Bu yüzden her biri bir doğru gibi düşünülebilir.</p><p>Işıklar sırayla yanar: 2. ışık birinciyi, 3. ışık ikinciyi keser. Tuğrul, zeminde kapalı şekiller oluşturmak istiyor.</p><p><b>Gerekenler:</b> cetvel, renkli kalem</p>",
 gorsel=gir, gorsel_mm=60, kes=2,
 gorevler=[
  ("BOYA VE İNCELE", "Işıkların kapattığı bölge varsa boyayınız. Her düzeni inceleyip tabloyu doldurunuz.", [("svg", alti(None), 173, alti("#fbd5cf")), ("tablo", ["Düzen", "Işık sayısı", "Son ışık ile ilk ışık kesişiyor mu?", "Kapalı bölge var mı?", "Kenar sayısı", "Köşe sayısı"], [["K", O("3"), O("Evet"), O("Var"), O("3"), O("3")]] + [[a] + [C(z) for z in v] for a, v in (("L", ("3", "Hayır", "Yok", "0", "0")), ("M", ("4", "Evet", "Var", "4", "4")), ("N", ("5", "Evet", "Var", "5", "5")), ("P", ("3", "Evet", "Yok", "0", "0")), ("R", ("6", "Evet", "Var", "6", "6")))], [.9, 1.2, 2.6, 1.8, 1.3, 1.3], 9.4)], "L'de 1. ve 3. ışık paraleldir. P'de üç ışık aynı noktada kesişir, arada bölge kalmaz."),
  ("AYIRT ET", "L ile P'de neden kapalı bölge oluşmadı? Işık sayısı ile kenar sayısı arasında gördüğünüz ilişkiyi yazınız.", [("satir", 4)], "L'de son ışık ilk ışığı kesmez, şekil açık kalır. P'de bütün ışıklar tek noktadan geçer. Kapalı şekil için en az üç doğru sırayla kesişmeli, son doğru da ilkini başka bir noktada kesmelidir. Kapalı şeklin kenar sayısı ışık sayısına eşittir."),
  ("KENDİ IŞIKLARINI YAK", "Soldaki kutuda 5, sağdaki kutuda 7 ışıkla kapalı birer şekil çiziniz. Işıkları yanma sırasıyla numaralandırınız.", [("svg", iki(196, ust=("5 ışık", "7 ışık")), 173, c3)], "Çizimler örnektir. Her ışık bir öncekini kesmeli, son ışık ilkiyle kesişmelidir. Köşelerden taşan parçalar ışığın uzantısıdır, sorun değildir. Beşgen ve yedigen oluşur."),
  ("YARIM KALAN GÖSTERİ", "Üç ışık yanmış, şekil kapanmamıştır. Yeni ışıklar ekleyerek iki kutudaki şekli de kapatınız.", [("svg", s4, 173, c4), ("metin", "Oluşan şekillerin kenar sayıları: soldaki ………… , sağdaki …………")], "Soldaki 4, sağdaki 5 kenarlıdır. 1. ve 3. ışık paralel olduğu için bu üç ışık kendi başına üçgen oluşturamaz."),
  ("DÖRT IŞIK, İKİ ŞEKİL", "Yalnız dört ışıkla yan yana bir üçgen ve bir dörtgen oluşturunuz. İki ışıkla kapalı şekil yapılıp yapılamayacağını gerekçesiyle yazınız.", [("svg", yan(K.svg(346, 156, cer(2, 2, 338, 150)), '<div class="sat"></div>'*4), 176, yan(c5, '<div class="cev">Üçgenin iki kenarını kesen dördüncü ışık onu bir üçgen ve bir dörtgene ayırır.<br>İki ışıkla yapılamaz. İki doğru en çok bir noktada kesişir, bölgeyi kapatacak üçüncü kenar yoktur.</div>'))], "Hiçbiri paralel olmayan ve üçü aynı noktadan geçmeyen her dört doğru doğru yanıttır.")],
 ogretmen=[("Süreç", "a) Sırayla kesişen doğruların oluşturduğu durumlar incelenir (1 ve 2). b) Verilen sayıda doğruyla yeni şekiller oluşturulur, kural sınanır (3 ve 4). c) Şeklin doğruların sırayla kesişmesinden oluştuğu ve kenar sayısı ilişkisi ifade edilir (2 ve 5)."),
  ("Uygulama", ["9 dk: 1. görev. K satırı birlikte okunur, kalanı ikililer yapar.", "5 dk: 2. görev. Herkes önce kendi cümlesini yazar.", "6 dk: 3. görev. İkililer kâğıtlarını değiştirip ışıkları sayar.", "5 dk: 4. görev.", "5 dk: 5. görev, birkaç çizim tahtada karşılaştırılır."]),
  ("Adlar ne zaman verilir?", "\"Çokgen\" adını 2. görevden sonra, öğrencinin cümlesine bağlayarak tanıtınız. Köşe, kenar ve iç açıyı M şekli üzerinde gösteriniz. Beşgenin köşelerini harflendirip kenarlarını [AB] biçiminde yazdırınız."),
  ("Olası yanılgılar ve sorulacak soru", ["Işıkların uzantısını da kenar sayar. Sorunuz: Boyadığınız bölgenin çevresinde parmağınızı gezdirince kaç kez yön değiştiriyorsunuz?", "Kesişen her üç doğrudan üçgen çıkar sanır. Sorunuz: P'deki üç ışığın arasında boyayacak bir yer var mı?", "Şekli boşluk bırakarak kapatır. Sorunuz: Son ışığı uzatınca ilk ışığa değiyor mu?"]),
  ("Kabul edilen farklı yanıtlar", "3. görevde ışıklar uzatılınca şeklin dışında yeni kesişmeler ve küçük bölgeler oluşabilir. Öğrenci numaralı ışıkların sırayla oluşturduğu şekli gösterebiliyorsa çizim doğrudur."),
  ("Destek", "Öğrenci önce köşe olacak noktaları koyar, sonra her iki komşu noktadan geçen ışığı cetvelle çizer. Pipetlerle masada denemesi de olur."),
  ("Zenginleştirme", "Beş ışıkla aynı anda iki üçgen ve bir beşgen oluşturmayı denesinler. (Beşgenin ışıkları uzatılınca dışarıda üçgenler belirir.)"),
  ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.5.3.5. İçe girintili şekiller kapsam dışıdır. Konser kurgudur.")])
