u = 4  # 1 mm = 4 birim; haritalar 176 mm genişlikte gerçek ölçüde basılır
RK = "#c0392b"; cos, sin, rad, hy = K.math.cos, K.math.sin, K.math.radians, K.math.hypot
def sam(x, y, ad, dx=0, dy=24, r="#d9465f"): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{r}" stroke="{K.C}" stroke-width="1.2"/>' + K.yaz(x + dx, y + dy, ad, 18, K.K, w=700)
def cem(x, y, r, renk=RK): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="none" stroke="{renk}" stroke-width="1.6"/>'
def tepe(A, B, a, b):
    """A'ya a, B'ye b uzaklıktaki üst nokta."""
    d = hy(B[0]-A[0], B[1]-A[1]); ex, ey = (B[0]-A[0])/d, (B[1]-A[1])/d; t = (a*a - b*b + d*d)/(2*d); h = (a*a - t*t)**.5; return A[0] + t*ex + h*ey, A[1] + t*ey - h*ex
ucg = lambda A, B, C_: f'<polygon points="{A[0]:.1f},{A[1]:.1f} {B[0]:.1f},{B[1]:.1f} {C_[0]:.1f},{C_[1]:.1f}" fill="#fdeeec" stroke="{RK}" stroke-width="2.4" stroke-linejoin="round"/>'
gol = lambda w, h: K.dik(0, 0, w, h, "#f2f9ff", "#8fbfe0", 10, 1.5)
# giriş: gölde iki şamandıra, iki halatla bağlı tekne
def bdr(x, y, ad, yx): return f'<path d="M{x-13} {y}q13 -34 26 0Z" fill="#d9465f" stroke="{K.C}" stroke-width="1.6"/>' + K.dik(x-2, y-36, 4, 18, K.C) + f'<ellipse cx="{x}" cy="{y}" rx="24" ry="5" fill="#8fc7e8"/>' + K.yaz(x + yx, y + 26, ad, 20, K.K, w=700)
gir = K.svg(400, 230, '<defs><clipPath id="gg"><rect x="2" y="2" width="396" height="226" rx="10"/></clipPath></defs><g clip-path="url(#gg)">' + K.dik(0, 0, 400, 230, "#cfe9f7") + K.dik(0, 0, 400, 62, "#eaf5fb") + '<path d="M0 62Q60 12 120 50T250 44T400 62Z" fill="#a3dcbd"/>' + "".join(f'<path d="M{x} {y}q8 -6 16 0t16 0" fill="none" stroke="#8fc7e8" stroke-width="2"/>' for x, y in ((30, 110), (330, 100), (190, 205), (300, 215), (60, 215), (185, 150)))
 + K.cz(80, 176, 186, 98, "#8d6e63", 2.6) + K.cz(312, 182, 222, 98, "#8d6e63", 2.6) + f'<path d="M160 82H248L232 106H178Z" fill="#f59e0b" stroke="{K.C}" stroke-width="1.8"/><path d="M200 82V34L236 74H200Z" fill="#fff" stroke="{K.C}" stroke-width="1.6"/>' + bdr(80, 180, "A", 0) + bdr(312, 186, "B", 0) + "</g>")
# 2. görev: dört harita (A-B uzaklığı, A halatı, B halatı; mm)
H4 = [(30, 20, 25), (30, 20, 20), (30, 30, 20), (25, 25, 25)]
f = lambda v: f"{v/10:g}".replace(".", ",")
def harita(coz):
    W, H, o = 346, 288, ""
    for i, (d, a, b) in enumerate(H4):
        sol, sag = max(a, b - d), max(d + b, a); x0 = (W/u - sol - sag)/2 + sol; A, B = (x0*u, 164), ((x0 + d)*u, 164); T = tepe(A, B, a*u, b*u)
        o += f'<g transform="translate({2 + (i % 2)*354} {2 + (i//2)*(H + 8)})">' + gol(W, H) + (ucg(A, B, T) + cem(*A, a*u) + cem(*B, b*u) + sam(*T, "K", 0, -10, RK) if coz else K.cz(*A, *B, K.C, 1.6)) + sam(*A, "A") + sam(*B, "B") + K.dik(8, 8, W - 16, 28, "#fff", "#8fbfe0", 6, 1.2) + K.yaz(W/2, 28, f"{i+1}. harita · A halatı: {f(a)} cm · B halatı: {f(b)} cm", 16, K.C, w=700) + "</g>"
    return K.svg(704, 2*H + 12, o)
# 5. görev: iki yeni şamandıra çifti, eğik
def yeni(coz):
    o = ""
    for i, (d, t, r, y) in enumerate(((26, 14, 26, "Eşkenar üçgen"), (27, -12, 21, "İkizkenar ama eşkenar olmayan üçgen"))):
        W, H = 346, 268; dx, dy = d*u*cos(rad(t)), d*u*sin(rad(t)); A, B = (W/2 - dx/2, 150 + dy/2), (W/2 + dx/2, 150 - dy/2); T = tepe(A, B, r*u, r*u); ad = ("CD", "EF")[i]
        o += f'<g transform="translate({2 + i*354} 2)"><defs><clipPath id="y{i}"><rect width="{W}" height="{H}" rx="10"/></clipPath></defs>' + gol(W, H) + (f'<g clip-path="url(#y{i})">' + ucg(A, B, T) + cem(*A, r*u) + cem(*B, r*u) + sam(*T, "", 0, 0, RK) + "</g>" if coz else K.cz(*A, *B, K.C, 1.6)) + sam(*A, ad[0]) + sam(*B, ad[1]) + (K.dik(10, 6, W - 20, 26, "#f2f9ff") + K.yaz(W/2, 25, y, 17, K.K, w=700)) + "</g>"
    return K.svg(704, 272, o)
E = dict(kod="MAT.5.3.7", sinif=5, cikti="Matematiksel araç ve teknoloji yardımıyla düzlemde iki noktada kesişen çember çiftinin merkezleri ve kesişim noktalarından biri ile inşa edilen üçgenlerin kenar özelliklerine yönelik çıkarım yapabilme", tur="Yapılandırma (konu sırasında)", ad="Göldeki İki Şamandıra", calisma="İkili çalışma", sure="35 dakika",
 amac="Kesişen iki çemberle üçgenler çizmek, üçgenin kenarlarını çemberlerin nasıl belirlediğini bulmak.",
 giris="<p>Balıkçı Yaşar teknesini iki halatla bağlıyor. Halatların biri A şamandırasına, öteki B şamandırasına uzanıyor. İki halat da gergin duruyor.</p><p>Gergin halatın ucu, şamandıranın çevresinde bir çember çizer. Tekne iki çemberin kesiştiği yerde durabilir. Haritalarda 1 cm, göldeki 10 m'yi gösterir.</p><p><b>Gerekenler:</b> pergel, cetvel</p>",
 gorsel=gir, gorsel_mm=58, kes=3,
 gorevler=[
  ("ÇİZMEDEN ÖNCE DÜŞÜN", "Teknenin yeri K olsun. ABK üçgeninin iki kenarının ya da üç kenarının eş olması için halatlar nasıl olmalıdır? Tahmininizi yazınız.", [("satir", 2)], "Her tahmin kabul edilir, 4. görevde yeniden bakılır."),
  ("TEKNEYİ YERLEŞTİR", "Her haritada pergeli halat kadar açıp A ve B merkezli çemberleri çiziniz. Kesişme noktalarından birine K deyip ABK üçgenini çiziniz.", [("svg", harita(False), 176, harita(True))], "Öteki kesişme noktasıyla çizilen üçgen de doğrudur, kenar uzunlukları aynıdır."),
  ("CETVELSİZ KARŞILAŞTIR", "Üçgenlerin kenarlarını cetvelle ölçmeden, pergel açıklıklarından yararlanarak yazınız. Tablonun kalanını doldurunuz.", [("tablo", ["Harita", "|AK| (cm)", "|BK| (cm)", "|AB| (cm)", "Eş olan kenarlar", "Kenarlarına göre üçgenin adı"], [["1", O("2"), O("2,5"), "3", O("Yok"), O("Çeşitkenar")], ["2", C("2"), C("2"), "3", C("[AK] ile [BK]"), C("İkizkenar")], ["3", C("3"), C("2"), "3", C("[AK] ile [AB]"), C("İkizkenar")], ["4", C("2,5"), C("2,5"), "2,5", C("Üçü de"), C("Eşkenar")]], [.8, 1, 1, 1, 1.9, 2.3], 9)], "|AK|, A merkezli çemberin; |BK|, B merkezli çemberin yarıçapıdır. 3. haritada yarıçaplar farklıdır ama biri |AB| kadar olduğu için üçgen yine ikizkenardır."),
  ("KOŞULUNU YAZ", "Üçgenin çeşitkenar, ikizkenar ve eşkenar olması için iki yarıçapın ve |AB| uzunluğunun nasıl olması gerektiğini üç önermeyle yazınız. İlk tahmininizle karşılaştırınız.", [("satir", 5)], "Çeşitkenar: Yarıçaplar birbirinden de |AB|'den de farklıdır. İkizkenar: Yarıçaplar birbirine eşittir ya da yalnız biri |AB|'ye eşittir. Eşkenar: İki yarıçap da |AB|'ye eşittir."),
  ("ÖNERMENİ SINA", "Cetvelin sayılarına bakmadan, yalnız pergel ve düz bir kenar kullanarak adı yazılan üçgenleri çiziniz. Sonra kenarları ölçerek denetleyiniz.", [("svg", yeni(False), 176, yeni(True))], "Soldaki: Pergel C ile D arası kadar açılır, iki uçtan aynı açıklıkla çember çizilir (2,6 cm). Sağdaki: |EF|'nin yarısından büyük, |EF|'den farklı bir açıklık seçilir; çizimde 2,1 cm. Sağda yalnız bir halatı |EF| kadar alan çizim de doğrudur."),
  ("ÖLÇMEDEN EMİN OLMAK", "Bir arkadaşınız cetvelle ölçerek eşkenar üçgen çizmeye çalışıyor. Çemberle çizmenin ona ne kazandıracağını gerekçesiyle yazınız.", [("satir", 3)], "Çemberin üstündeki her nokta merkeze eşit uzaklıktadır. Pergel açıklığı değişmediği için kenarlar ölçü okumadan eş olur. Cetvelde üçüncü köşenin yeri denenerek aranır, çemberler ise bu yeri doğrudan gösterir.")],
 ogretmen=[("Süreç", "a) Kenarlar hakkında varsayım kurulur (1). b) Çember çiftleriyle üçgenler inşa edilir, çeşidi belirlenir (2 ve 3). c) Sonuç varsayımla karşılaştırılır (4). ç) Önerme yazılıp yeni noktalarda sınanır (4 ve 5). d) Önermenin katkısı değerlendirilir (6)."),
  ("Hazırlık", "Kâğıdı küçültmeden, gerçek boyutta basınız. Pergelin ucu sivri, kalemi ince olmalıdır. Olanak varsa aynı çizim bir geometri yazılımında yarıçaplar değiştirilerek gösterilir."),
  ("Uygulama", ["3 dk: 1. görev. Tahminler düzeltilmeden bırakılır.", "11 dk: 2. görev. Herkes kendi kâğıdına dört haritayı da çizer.", "5 dk: 3. görev.", "6 dk: 4. görev. Önce bireysel yazılır, sonra ikili uzlaşır.", "7 dk: 5. görev.", "3 dk: 6. görev bireysel çıkış yanıtıdır."]),
  ("Olası yanılgılar ve sorulacak soru", ["Yarıçaplar farklıysa üçgen hep çeşitkenar olur sanır. Sorunuz: 3. haritada [AK] ile [AB]'yi karşılaştırınca ne görüyorsunuz?", "Yarıçaplar eşitse üçgen eşkenar olur sanır. Sorunuz: 2. haritada üçüncü kenar da aynı uzunlukta mı?", "Pergelin açıklığı çizerken değişir. Sorunuz: Çemberin başladığı ve bittiği yer üst üste geldi mi?"]),
  ("Kabul edilen farklı yanıtlar", "Tam çember yerine kesişme yerinde yay çizen öğrencinin inşası doğrudur. Eşkenar üçgenin aynı zamanda ikizkenar olduğunu söyleyen öğrenci de haklıdır."),
  ("Destek", "Önce 4. harita yapılır. Halat yerine iki ucuna düğüm atılmış ip ve raptiye ile çemberin nasıl oluştuğu gösterilir."),
  ("Zenginleştirme", "A ile B arası 3 cm iken halatlar 1 cm ve 1,5 cm olsa ne olurdu? (Çemberler kesişmez, üçgen oluşmaz.) Öklid'in \"Elemanlar\" kitabındaki ilk çizimin 5. görevin sol kutusundaki çizim olduğunu araştırsınlar."),
  ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.5.3.7. Balıkçı ve göl kurgudur.")])
