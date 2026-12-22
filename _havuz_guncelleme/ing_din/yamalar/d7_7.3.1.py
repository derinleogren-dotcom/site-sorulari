# ---- ortak yardımcılar (d7 hattı): kısa yazım ve cizer.py'de bulunmayan şablonlar ----
def on(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc)
    if cd: d["celdiriciler"] = cd
    d.update(k); return d
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, **k):
    if "g" not in k: k.setdefault("gorsel", None); k.setdefault("uyaran", "metin")
    return dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, **k)
YOK = None
def tablo(bas, kol, sat, gen=None, fs=12):
    W = 420; g = gen or [1 / len(kol)] * len(kol); w = [x * (W - 16) / sum(g) for x in g]; o = ""; y = 6
    if bas: o += C.kutu(8, y, W - 16, 28, bas, 13, C.KOYU, C.KOYU, True, "#fff", 4, 60); y += 32
    for r, s in enumerate([kol] + sat):
        L = [C.sar(h, max(5, int((w[i] - 8) / (fs * .55)))) for i, h in enumerate(s)]; h = 11 + 15 * max(map(len, L)); x = 8
        for i, l in enumerate(L):
            o += f'<rect x="{x:.1f}" y="{y}" width="{w[i]:.1f}" height="{h}" fill="{C.ANA if r == 0 else "#fff" if r % 2 else C.ACIK}" stroke="{C.ANA}"/>'
            for j, z in enumerate(l): o += C.t(x + w[i] / 2, y + h / 2 + 4.3 + (j - (len(l) - 1) / 2) * 15, z, fs, b=r == 0 or i == 0, c="#fff" if r == 0 else C.MET)
            x += w[i]
        y += h
    return C.svg(W, y + 6, o)
def defter(bas, sat, no=False, fs=12.5):
    """Çizgili defter sayfası; no=True ise maddeler (1), (2)… diye numaralanır."""
    o = ""; y = 58
    for i, s in enumerate(sat):
        for j, l in enumerate(C.sar(s, 50)):
            if no and j == 0: o += C.t(66, y, f"({i + 1})", fs, "end", True, C.KIR)
            o += C.t(72, y, l, fs, "start") + f'<path d="M12 {y + 5}H408" stroke="#cfe0ea"/>'; y += 21
    H = y + 2
    f = f'<rect x="6" y="4" width="408" height="{H - 8}" rx="4" fill="#fffef8" stroke="#9aa8b0" stroke-width="1.3"/><path d="M40 4V{H - 4}" stroke="#e39a90"/>'
    f += "".join(f'<circle cx="22" cy="{q}" r="4" fill="#dde6ea" stroke="#9aa8b0"/>' for q in range(24, H - 12, 36))
    return C.svg(420, H, f + C.t(224, 28, bas, 14, b=True, c=C.KOYU) + o)
def form(bas, sat, alt="", sol=140):
    """Belge/form: alan adı + değer."""
    o = C.t(210, 27, bas, 14, b=True, c=C.KOYU) + f'<path d="M20 38H400" stroke="{C.ANA}" stroke-width="2"/>'; y = 60
    for a, d in sat:
        L = C.sar(d, int((380 - sol) / 6.9)); o += C.t(22, y, a, 12.5, "start", True)
        for l in L or [""]: o += C.t(sol + 20, y, l, 12.5, "start"); y += 17
        o += f'<path d="M{sol + 16} {y - 11}H400" stroke="#b9c7cc" stroke-dasharray="3 3"/>'; y += 8
    if alt:
        for l in C.sar(alt, 60): o += C.t(210, y + 4, l, 11.5, c=C.KOYU); y += 15
    return C.svg(420, y + 4, f'<rect x="4" y="4" width="412" height="{y - 6}" fill="#fff" stroke="{C.KOYU}" stroke-width="1.6"/>' + o)
def cizelge(bas, L, fs=12):
    """Dikey zaman çizelgesi: [(zaman, olay)]."""
    o = C.t(210, 20, bas, 13.5, b=True, c=C.KOYU) if bas else ""; y = 34 if bas else 8; y0 = y
    for i, (z, m) in enumerate(L):
        s = C.sar(m, 40); zz = C.sar(z, 15); h = 14 + 15 * max(len(s), len(zz))
        o += f'<rect x="136" y="{y}" width="276" height="{h}" rx="6" fill="{C.ACIK}" stroke="{C.ANA}"/>'
        for j, l in enumerate(s): o += C.t(146, y + h / 2 + 4.3 + (j - (len(s) - 1) / 2) * 15, l, fs, "start")
        for j, l in enumerate(zz): o += C.t(104, y + h / 2 + 4.3 + (j - (len(zz) - 1) / 2) * 15, l, fs, "end", True, C.KOYU)
        o += f'<circle cx="120" cy="{y + h / 2}" r="6" fill="{C.PAL[i % 6]}" stroke="{C.KOYU}"/>'; y += h + 8
    return C.svg(420, y, f'<path d="M120 {y0}V{y - 8}" stroke="{C.KOYU}" stroke-width="2"/>' + o)
def venn(a, b, sa, sb, ort="?"):
    o = f'<circle cx="150" cy="128" r="98" fill="#5aa9c9" fill-opacity=".22" stroke="{C.ANA}" stroke-width="1.6"/><circle cx="270" cy="128" r="98" fill="#e8a33d" fill-opacity=".22" stroke="{C.KIR}" stroke-width="1.6"/>'
    o += C.t(125, 18, a, 13.5, b=True, c=C.KOYU) + C.t(295, 18, b, 13.5, b=True, c=C.KIR)
    for x, L in ((108, sa), (312, sb), (210, [ort] if isinstance(ort, str) else ort)):
        S = []
        for s in L: S += C.sar(s, 16 if x != 210 else 11) + [""]
        S = S[:-1]
        for i, l in enumerate(S): o += C.t(x, 132 + (i - (len(S) - 1) / 2) * 14, l, 24 if l == "?" else 11.5, b=l == "?", c=C.KIR if l == "?" else C.MET)
    return C.svg(420, 234, o)
def kupe(L):
    """Hayvan kulak küpesi etiketleri: [(ad, satır, satır)]."""
    o = ""; n = len(L); w = (420 - 10 * (n + 1)) / n
    for i, s in enumerate(L):
        x = 10 + i * (w + 10)
        o += f'<path d="M{x + 14:.1f} 34H{x + w / 2 - 16:.1f}V20a16 16 0 0 1 32 0V34H{x + w - 14:.1f}a10 10 0 0 1 10 10V118a10 10 0 0 1 -10 10H{x + 14:.1f}a10 10 0 0 1 -10 -10V44a10 10 0 0 1 10 -10z" fill="#f6d65b" stroke="{C.KOYU}" stroke-width="1.4"/><circle cx="{x + w / 2:.1f}" cy="21" r="5" fill="#fff" stroke="{C.KOYU}"/>'
        o += C.t(x + w / 2, 58, s[0], 13, b=True)
        for j, l in enumerate(s[1:]): o += C.t(x + w / 2, 80 + j * 17, l, 11.5)
    return C.svg(420, 134, o)
# ---- Din 7 · 7.3.1 Yorum farklılıklarının sebepleri ----
def bilgi_haritasi():
    """Şehirler enlem ve boylama göre yerleşir (Şam batıda, Kûfe ve Basra doğuda, Medine güneyde)."""
    K = {"Şam": (36.3, 33.5), "Kûfe": (44.4, 32.0), "Basra": (47.8, 30.5), "Medine": (39.6, 24.5)}
    P = {a: (70 + (b - 36.3) * 24, 62 + (33.5 - e) * 17) for a, (b, e) in K.items()}
    o = '<rect x="4" y="4" width="412" height="262" rx="8" fill="#f6eedd" stroke="#b79f74" stroke-width="1.4"/>' + C.t(210, 25, "İki âlimin bilgi yolculuğu", 13.5, b=True, c="#6b4e1d")
    for a, b in (("Kûfe", "Basra"), ("Basra", "Medine"), ("Medine", "Şam")):
        (x1, y1), (x2, y2) = P[a], P[b]; o += f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="#8a6a35" stroke-width="2" stroke-dasharray="6 4"/>'
    for a, kim, dx, dy, an in (("Şam", "2. âlim", 0, -26, "middle"), ("Kûfe", "1. ve 2. âlim", 0, -26, "middle"), ("Basra", "2. âlim", 12, -3, "start"), ("Medine", "2. âlim", 0, 20, "middle")):
        x, y = P[a]; o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{C.ANA}" stroke="#fff" stroke-width="2"/>'
        o += C.t(x + dx, y + dy, a, 13, an, True, C.KOYU) + C.t(x + dx, y + dy + 14, kim, 11.5, an)
    o += '<path d="M262 250h22" stroke="#8a6a35" stroke-width="2" stroke-dasharray="6 4"/>' + C.t(290, 254, "2. âlimin yolculuğu", 11.5, "start")
    o += f'<path d="M392 62V38" stroke="{C.MET}" stroke-width="1.4" marker-end="url(#a)"/>' + C.t(392, 76, "K", 12, b=True)
    return C.svg(420, 270, o)
BT = []
BO = []
T = {
1: on("Aynı metne farklı bakış açılarıyla yaklaşanlar farklı anlamlara ulaşabilir.", "Tabloda dağ aynı; kuzeyden sivri, güneyden yayvan, doğudan iki tepeli görünüyor.", "Dağ kaynağı, köyler bakış açısını, görünüşler yorumları anlatır.",
  istem="The same single mountain shown in three side-by-side panels of equal size, each seen from a different village. Left panel: a sharp, snow-covered pointed peak behind three small stone houses. Middle panel: the mountain as a wide, gentle green slope behind three wooden houses with an orchard. Right panel: the mountain as a rocky shape with two peaks behind three white houses. Daylight in all panels, thin white border between panels, an empty strip under each panel for a label. No people, no writing.",
  **sec("B", "Aynı metne farklı açılardan bakan kişiler farklı anlamlara ulaşabilir.", [("Metne en yakından bakan kişinin anladığı tek doğru anlamdır.", "Köylerden birini üstün tutar; üç gözlem de aynı dağa aittir."), ("Farklı yorumların her biri başka bir kaynaktan doğar.", "Görünüşleri ayrı dağlar sanır; tabloda dağ, yani kaynak tektir."), ("Metin okuyana göre değişir, bu yüzden yorumlar ayrılır.", "Değişenin dağ olduğunu düşünür; değişen bakılan yerdir.")])),
2: on("Yaşanan yerin iklimi ve geçim biçimi, insanların karşılaştığı dinî soruları belirler.", "Çölde su bulmak, kuzeyde yatsı vakti, limanda gemide namaz sorun oluyor.", "Sebep coğrafi ve kültürel çevredir.",
  dict(B="Dille ilgili bir sebep seçer; tabloda sözcük anlamı değil bölge şartları var.", C="Bölgeleri dönem sanır; tabloda yıl ya da çağ bilgisi verilmemiştir.", D="Sorunu yaşayanla açıklayanı karıştırır; tabloda âlimlerin bilgisi yer almıyor.")),
3: on("Bir sözcüğün birden çok anlama gelmesi, aynı metnin farklı anlaşılmasına yol açabilir.", "Tabloda yüz, dil ve kara sözcüklerinin her biri için iki ya da üç anlam yazılı.", "Sebep, dilin çok anlamlı yapısıdır.",
  **sec("C", "Sözcüklerin birden fazla anlama gelebilmesi", [("Bazı rivayetlerin herkese ulaşmamış olması", "Anlam çokluğunu bilgi eksikliği sanır; tablodaki bilgiler herkese açıktır."), ("İnsanların yaşadığı coğrafyanın farklı olması", "'Kara' sözcüğünü coğrafya bilgisi sanır; tablo anlamları sıralıyor."), ("Zamanla yeni sorunların ortaya çıkması", "Sözcüklere sonradan anlam eklendiğini düşünür; tabloda zaman bilgisi yoktur.")])),
4: on("Âlimin ulaştığı kaynak ve öğrendiği hoca sayısı arttıkça dayandığı deliller de değişebilir.", "1. âlim 3 kitap, 2 hoca, tek şehir; 2. âlim 40 kitap, 25 hoca, dört şehir.", "Görüş farkının sebebi bilgi birikimidir.",
  **sec("D", "Bilgi birikimlerinin farklı olması", [("Sözcüklere farklı anlam vermeleri", "Dil sebebini seçer; tabloda sözcük ya da anlam bilgisi yoktur."), ("Farklı kutsal kitaplara inanmaları", "Kitap sayısını kutsal kitap farkı sanır; satır hadis kitaplarını sayıyor."), ("Farklı yüzyıllarda yaşamaları", "Kaynak farkını dönem farkına bağlar; tabloda yıl verilmemiştir.")])),
5: on("Yaşam şartları değişince kaynaklarda doğrudan anlatılmayan yeni durumlar çıkar ve yeni yorum gerekir.", "Çizelge otomobil, uçak, kredi kartı ve uzay istasyonunu onar yıllarla gösteriyor.", "Sebep zamanın ve yaşam şartlarının değişmesidir.",
  **sec("D", "Zamanın ve yaşam şartlarının değişmesi", [("Kur'an metninin yeni gelişmelere uyarlanması", "Yorum ile metni karıştırır; değişen metin değil, karşılaşılan durumdur."), ("Âlimlerin farklı bölgelerde yaşaması", "Uçağın gittiği yerleri düşünür; çizelge yerleri değil yılları gösteriyor."), ("Dinî sözcüklerin birden çok anlama gelmesi", "Dil sebebini seçer; örnek uçakta namazdır, bir sözcüğün anlamı değildir.")])),
6: on("Yorumlar, Kur'an ve sünneti anlama çabasıdır; kaynak ortak, sonuçlar farklı olabilir.", "Şemada oklar tek kutudan üç yoruma gidiyor; üçünün altında da ayet ve hadis gerekçesi var.", "Farklı yorumların hepsi aynı temel kaynaklara dayanır.",
  **sec("C", "Farklı yorumların hepsi aynı temel kaynaklara dayanır.", [("Yorumlar çoğaldıkça temel kaynakların sayısı da artar.", "Dalların çoğalmasını kaynağın çoğalması sanır; üstte tek kutu var."), ("Her yorumun gerekçesi yalnız âlimin kendi düşüncesidir.", "Alt kutulardaki 'ayet ve hadis' gerekçesini okumaz."), ("Birinci yorum kaynağa ötekilerden daha yakındır.", "Numarayı önem sırası sanır; üç ok da aynı kaynaktan çıkıyor.")])),
7: yen("KG3", "21 Haziran gece süreleri", "2 ve 31 ile aynı 'çevre etkisi' benzetmesi, şıkları bariz",
  "Akşam namazının vakti güneşin batmasıyla girer. Bir öğrenci, dört şehrin 21 Haziran'daki yaklaşık gece süresini, yani güneşin batışıyla doğuşu arasındaki zamanı grafikte göstermiştir.\n\n**Âlimlerin, o gün akşam namazının vakti için özel bir açıklama yapmasına en çok hangi şehirde ihtiyaç duyulur?**",
  sec("D", "Tromsø", [("Mekke", "En uzun sütunu seçer; orada güneş battığı için vakit gözlemle belirlenir."), ("Ankara", "Kendi yaşadığı ülkeyi düşünür; 9 saatlik gecede akşam vakti açıktır."), ("Oslo", "Kısa geceyi sorun sayar; gece 5 saat olsa da güneş batıyor.")]),
  "Dinî hükümler uygulanırken yaşanan yerin doğal şartları yeni sorular doğurabilir.", "Tromsø'da gece süresi 0 saattir; güneş batmadığı için vakit gözlemle belirlenemez.", "Özel açıklamaya en çok Tromsø'da ihtiyaç duyulur.",
  uyaran="grafik", gorsel_islev="Şehirlerin gece süreleri yalnız grafiktedir.",
  g=lambda y: svgyaz(y, C.sutun(["Mekke", "Ankara", "Oslo", "Tromsø"], {"a": [10.5, 9, 5, 0]}, "Gece süresi (saat)", ymax=12, adim=2, H=240))),
8: on("Her örnek, onu doğuran sebeple eşleştirilir: sözcük → dil, iklim → çevre, yeni durum → zaman, duyulmayan hadis → bilgi.", "a hadis duymamak, b 'yed' sözcüğü, c soğuk bölge, d uçakta namaz.", "Eşleştirme 1-b, 2-c, 3-d, 4-a'dır.",
  dict(A="Çevre ile zamanı karıştırır; uçak örneğini coğrafyayla eşler.", B="Hadis duymamayı dil sorunu, 'yed' sözcüğünü bilgi birikimi sanır.", D="Dili soğuk bölgeyle, çevreyi 'yed' sözcüğüyle eşler; ilk iki satırı ters okur.")),
9: on("Yorum, bir metni anlama ve açıklama çabasıdır; metnin kendisini değiştirmez.", "Soru, sözcüğün din anlayışındaki anlamını istiyor: Kur'an ve sünneti anlamak.", "Yorum, dinin kaynaklarını anlama ve açıklama çabasıdır.",
  **sec("A", "Dinin kaynaklarını anlama ve açıklama çabası", [("Dinin kaynaklarını yeni şartlara göre değiştirme", "Yeni duruma çözüm bulmayı metni değiştirmek sanır."), ("Dinin kaynaklarına yeni bilgiler ekleme çabası", "Açıklama ile ekleme arasındaki farkı gözetmez; kaynaklar tamamlanmıştır."), ("Dinin kaynaklarını ezberleyip aktarma çabası", "Aktarmayı yorum sayar; yorum anlam çıkarmayı gerektirir.")])),
10: yen("KG11", "okuma deneyi", "33 ile aynı Benî Kurayza metni",
  "Bir sınıf, yorum farklılıklarının sebeplerinden bilgi birikimini küçük bir deneyle göstermek ister. Dört gruba kısa birer hadis okutulacak, sonra grupların yorumları karşılaştırılacaktır. Grupların okuma şartları tabloda verilmiştir.\n\n**Bilgi birikiminin yoruma etkisini görmek için hangi iki grubun yorumları karşılaştırılmalıdır?**",
  sec("C", "1 ve 2", [("1 ve 3", "Bilgi farkını bulur ama okunan hadisin de değiştiğini görmez."), ("2 ve 4", "Hadisi aynı tutar; süre farkını bilgi birikimi farkı sanır."), ("3 ve 4", "Olayın iki gruba da anlatılmadığını, hadisle sürenin değiştiğini fark etmez.")]),
  "Bilgi birikimi, kişinin konu hakkında bildikleridir; hadisin hangi olay üzerine söylendiğini bilmek de buna girer. Etkisi, yalnız bu bilginin farklı olduğu gruplarda görülür.", "1 ve 2: aynı hadis (A), aynı süre (10 dakika); yalnız hadisin söylendiği olayı bilme durumu farklı.", "Karşılaştırılacak gruplar 1 ve 2'dir.",
  uyaran="tablo", gorsel_islev="Grupların şartları yalnız tablodadır.",
  g=lambda y: svgyaz(y, tablo("Okuma deneyi", ["Grup", "Okunan hadis", "Hadisin söylendiği olay", "Süre"], [["1", "A", "Anlatıldı", "10 dk"], ["2", "A", "Anlatılmadı", "10 dk"], ["3", "B", "Anlatılmadı", "10 dk"], ["4", "A", "Anlatılmadı", "20 dk"]], [.16, .26, .4, .18]))),
11: on("Ayet, Müslümanları ortak kaynakta birleşmeye ve bölünmemeye çağırır.", "'Allah'ın ipine sımsıkı sarılın' birleşme, 'parçalanıp bölünmeyin' ayrılmama buyruğudur.", "Yorum farklı olsa da birlik korunmalıdır.",
  **sec("D", "Yorumlar farklı olsa da birlik ve kardeşlik korunmalıdır.", [("Birlik için bütün Müslümanlar tek yorumda buluşmalıdır.", "Birliği aynı düşünmek sanır; ayet ortak kaynağa sarılmayı ister."), ("Farklı yorumu olanlarla dinî konular konuşulmamalıdır.", "Bölünmeyi susarak önlemeyi düşünür; ayet uzaklaşmayı önermez."), ("Çoğunluğun yorumu dışındaki yorumlar terk edilmelidir.", "Ayetten sayı üstünlüğü çıkarır; ayette çoğunluk ölçüsü yoktur.")])),
12: yen("KG9", "iki âlimin yaşam öyküsü", "37 ve 38 ile aynı 'yanlış bilgi hangisi' kalıbı",
  "İki âlim aynı konuda farklı görüş bildirmiştir. Yağız, bu farkın bilgi birikiminden kaynaklandığını düşünmekte ve âlimlerin yaşam öykülerini karşılaştırmaktadır.\n\n**Yağız'ın düşüncesini sınamak için tabloya hangi satırı eklemesi gerekir?**",
  sec("B", "Konuyla ilgili hangi hadisleri bildikleri", [("Görüşlerini hangi mevsimde açıkladıkları", "Her yeni ayrıntıyı yararlı sanır; mevsim bilgi birikimini göstermez."), ("Yaşadıkları şehrin nüfusunun ne kadar olduğu", "Çevreyle ilgili bilgi ister; tabloda şehirleri zaten aynıdır."), ("Görüşlerinin kaç kişi tarafından benimsendiği", "Sonucu sebep sanır; benimseyenlerin sayısı görüşün nedenini açıklamaz.")]),
  "Bir sebebi sınamak için o sebebi doğrudan gösteren bilgi gerekir.", "Şehir, dönem ve dil aynı; bunlar farkı açıklamıyor. Eksik olan, bildikleri kaynaklardır.", "Konuyla ilgili bildikleri hadisler karşılaştırılmalıdır.",
  uyaran="tablo", gorsel_islev="Âlimlerin ortak özellikleri yalnız tablodadır.",
  g=lambda y: svgyaz(y, tablo("İki âlim", ["", "1. âlim", "2. âlim"], [["Yaşadığı şehir", "Kûfe", "Kûfe"], ["Yaşadığı dönem", "Hicri 2. yüzyıl", "Hicri 2. yüzyıl"], ["Konuştuğu dil", "Arapça", "Arapça"]], [.36, .32, .32]))),
13: yen("KG1", "dört âlimin özellikleri", "soru işaretli kutu; 24, 31, 42 ile aynı",
  "Bir araştırmacı, bilgi birikiminin yoruma etkisini incelemek istemektedir. Bunun için yaşadığı çevre aynı, ulaştığı rivayet sayısı farklı olan iki âlim seçecektir.\n\n**Araştırmacı hangi iki âlimi seçmelidir?**",
  sec("B", "K ve M", [("K ve L", "Rivayet sayısı aynı olanları seçer; ikisinin çevresi farklıdır."), ("L ve N", "İki özelliği de farklı olan âlimleri seçer, çevreyi sabit tutmaz."), ("M ve N", "Rivayet farkına bakar, çevrelerinin aynı olmadığını atlar.")]),
  "Bir özelliğin etkisini görmek için öteki özellikleri aynı olanlar seçilir.", "K: çöl, 200; M: çöl, 900. L: liman, 200; N: dağ köyü, 500.", "Çevresi aynı, rivayet sayısı farklı olan âlimler K ve M'dir.",
  uyaran="belge", gorsel_islev="Âlimlerin çevresi ve rivayet sayıları yalnız kartlardadır.",
  g=lambda y: svgyaz(y, C.kartlar([("K", "Çevresi: çöl. Ulaştığı rivayet: 200"), ("L", "Çevresi: liman. Ulaştığı rivayet: 200"), ("M", "Çevresi: çöl. Ulaştığı rivayet: 900"), ("N", "Çevresi: dağ köyü. Ulaştığı rivayet: 500")]))),
14: on("Farklı yorumu benimsemek dinden çıkmak değildir; yorumlar aynı kaynağa dayanır.", "I zenginlik, II saygı, IV ortak kaynak diyor; III farklı düşüneni dinden çıkmış sayıyor.", "Bağdaşmayan madde III'tür.",
  dict(B="Zenginlik sözünü abartılı bulur; farklı yorumlar düşünce zenginliğidir.", C="Saygıyı o yorumu benimsemek sanır, bu yüzden II'yi yanlış sayar.", D="Farklı yorumların kaynağının da farklı olduğunu düşünür.")),
15: on("Yorumlar Kur'an ve sünnetin farklı anlaşılmasından doğar, temel inanç esaslarını değiştirmez, çevreden etkilenir.", "I. yargı D, II. yargı Y, III. yargı D: ağaçta D – Y – D yolu izlenir.", "Bu yol 3 numaralı çıkışa götürür.",
  dict(A="Yorumların inanç esaslarını değiştirdiğini sanar: D – D – D yolunu izler.", C="Coğrafyanın etkisini kabul etmez: D – Y – Y yolunu izler.", D="Yorumların kaynağını Kur'an ve sünnet dışında arar: Y – Y – D yolunu izler.")),
16: yen("KG17", "kütüphane kuralı", "akış şemasında soru işaretli son kutu; 40 ile aynı",
  "Okul kütüphanesinde “Burada telefon kullanılmaz.” yazmaktadır. Nehir, bilmediği bir sözcük için telefonunun sözlüğüne sessizce bakmıştır. Atlas aynı ihtiyacı duymuş ama telefonunu çantasından çıkarmamış, basılı sözlük aramıştır. İkisi de kurala uyduğunu düşünmektedir.\n\n**İki öğrencinin farklı davranmasının sebebi nedir?**",
  sec("D", "Kuralı birinin amacına, ötekinin sözüne göre anlaması", [("Kuralı birinin görmesi, ötekinin görmemesi", "Farkı bilgi eksikliğine bağlar; ikisi de kurala uyduğunu düşünüyor."), ("Kuralı birinin benimsemesi, ötekinin reddetmesi", "Nehir'in kurala karşı çıktığını sanır; o da sessizliği bozmamıştır."), ("Kuralın iki öğrenci için ayrı yazılmış olması", "Farklı davranıştan farklı kural çıkarır; metinde tek kural var.")]),
  "Bir söz, kelimesi kelimesine ya da amacına bakılarak farklı anlaşılabilir.", "Nehir 'sessizlik bozulmasın' amacına, Atlas 'telefon kullanılmaz' sözüne bakıyor.", "Fark, kuralı anlama biçiminden doğmuştur; dinî metinlerde de benzeri görülür."),
17: on("Dilden kaynaklanan yorum farkında aynı sözcüğe farklı anlamlar verilir.", "2. kart, 'yed' sözcüğünün hem 'el' hem 'güç, kudret' diye anlaşıldığını yazıyor.", "Dil örneği 2. karttır.",
  dict(A="Soğuk bölge örneğini seçer; bu, coğrafi çevreyle ilgilidir.", B="Duyulmayan hadisi 'söz' olduğu için dil sanır; bu bilgi birikimidir.", D="'Açıklama' sözcüğüne takılır; uçak örneği zamanla ilgilidir.")),
18: yen("KG8", "yurt dışında ortak cami", "44 ile aynı 'yol ayrımı' kalıbı, gerekçeleri bariz",
  "Almanya'daki bir camiye Türkiye, Bosna ve Pakistan'dan gelmiş Müslümanlar devam etmektedir. Ramazan programı hazırlanırken iki ölçüt belirlenmiştir: Herkes aynı cemaatte buluşacak ve kimse kendi dua geleneğini bırakmak zorunda kalmayacaktır.\n\n**Hangi öneri iki ölçütü de karşılar?**",
  sec("D", "Teravihi birlikte kılmak, duaları sırayla her topluluğun geleneğine göre yapmak", [("Teravihi birlikte kılmak, bütün duaları en kalabalık topluluğun geleneğine göre yapmak", "Birlikteliği sağlar, öteki toplulukların geleneğini dışarıda bırakır."), ("Teravihi her topluluğun kendi dua geleneğiyle ayrı saatlerde kıldırmak", "Gelenekleri korur ama cemaati üçe böler."), ("Teravihi birlikte kılmak, farklılık çıkmasın diye duaları programdan kaldırmak", "Anlaşmazlığı önler, herkesin dua geleneğini bırakmasına yol açar.")]),
  "Karar verilirken önerinin ölçütlerin hepsini karşılayıp karşılamadığına bakılır.", "Birlikte kılmak ilk ölçütü, sırayla dua yapmak ikinci ölçütü karşılıyor.", "İki ölçütü birden karşılayan öneri, namazı birlikte kılıp duaları sırayla yapmaktır."),
19: on("Çevre ve kültür, uygulamanın biçimini etkiler; dinin temel hükümleri her yerde aynıdır.", "Notlarda ikram, minare biçimi, yatsı saati ve fener geleneği bölgeye göre değişiyor.", "Beş vakit namazın farz oluşu değişmez.",
  dict(A="Endonezya notundaki pirinç keki ikramının yöreye özgü olduğunu görmez.", C="Fas notundaki kare minarenin yerel mimariden geldiğini atlar.", D="Namazın farz oluşu ile vaktin saatini karıştırır; Norveç'te yatsı saati farklıdır.")),
20: on("Aynı sözcüğün birden çok anlamı varsa metin farklı açıklanabilir.", "'Yed' sözcüğü el, güç ve nimet anlamlarına geliyor; bazı âlimler 'kudret' anlamını seçmiş.", "Sebep dilin özellikleridir.",
  **sec("A", "Dilin özellikleri", [("Coğrafi çevre", "Arapçayı bir bölgeyle özdeşleştirir; örnekte iklim ya da yer şartı yok."), ("Zamanın değişmesi", "Açıklamanın sonradan yapıldığını düşünür; yeni bir durum anlatılmıyor."), ("Bilgi birikimi", "Âlimlerin bilgisini sebep sanır; fark sözcüğün anlamlarından doğuyor.")])),
21: on("Farklı şehirlerde farklı rivayetler bilinirdi; yolculuk yapan âlim daha çok delile ulaşırdı.", "1. âlim yalnız Kûfe'de; 2. âlim Kûfe, Basra, Şam ve Medine'de bulunmuş, görüşünü oradaki hadise dayandırmış.", "Temel sebep, ulaştıkları bilgi ve kaynakların farklı olmasıdır.",
  **sec("A", "Ulaştıkları bilgi ve kaynakların farklı olması", [("Yaşadıkları iklimin ve doğanın farklı olması", "Haritayı görünce çevre sebebini seçer; ikisi de Kûfe'de bulunmuştur."), ("Metindeki sözcüklere farklı anlam vermeleri", "Dil sebebini seçer; soruda sözcük değil hadis derlemek anlatılıyor."), ("Birbirinden çok farklı çağlarda yaşamaları", "Yolculuğu zaman farkı sanır; haritada dönem bilgisi yoktur.")]),
  gorsel_islev="Âlimlerin gittiği şehirler yalnız haritadadır.", g=lambda y: svgyaz(y, bilgi_haritasi())),
22: on("Yorumlar temel esaslarda değil ayrıntılarda farklılaşır; farklı düşünenler dışlanmaz.", "I temel esas–ayrıntı ayrımını, II zenginliği doğru anlatıyor; III dışlamayı istiyor.", "Doğru yargılar I ve II'dir.",
  dict(A="I'i bulur, farklı yorumların düşünceyi zenginleştirdiğini kabul etmez.", C="Kendi yorumuna bağlılığı başkasını dışlamak sanır, I'i de gözden kaçırır.", D="III'teki 'dışlamalıdır' sözünün birliğe aykırı olduğunu fark etmez.")),
23: on("Bir sözcük birbirinden ayrı anlamlar taşıyabilir; dinî metinlerdeki kimi yorum farkları da buradan doğar.", "Oklar çay takımına ve küçük akarsuya gidiyor; 'çay' ikisinin de adıdır.", "Kutuya 'çay' yazılır.",
  dict(A="Yalnız soldaki resmi adlandırır; demlik akarsuyu anlatmaz.", B="Yalnız sağdaki resmi adlandırır; nehir içecekle ilgili değildir.", D="İki resimde ortak bulunan maddeyi yazar; 'su' çay takımının adı olamaz.")),
24: yen("KG18", "İmam Şâfiî'nin hayatı", "soru işaretli çark; 6, 26, 42 ile aynı cevap",
  "Miray, “Yaşanan çevre ve edinilen yeni bilgiler, aynı âlimin yorumunu bile değiştirebilir.” görüşünü savunmaktadır. Sunumunda İmam Şâfiî'nin hayatından dört bilgi kartı hazırlamıştır.\n\n**Miray'ın görüşünü en iyi destekleyen kart hangisidir?**",
  sec("A", "I. kart", [("II. kart", "Bilgili olmayı yeterli kanıt sayar; kartta görüş değişikliği yoktur."), ("III. kart", "Hocadan öğrenmeyi yorumun değişmesi sanır; kart ders almayı anlatıyor."), ("IV. kart", "Görüşlerin yayılmasını görüşlerin değişmesiyle karıştırır.")]),
  "Bir iddiayı, iddiadaki değişimi doğrudan gösteren bilgi destekler.", "I. kartta âlim aynı, yaşadığı yer değişmiş ve bazı görüşleri farklılaşmış.", "Kanıt I. karttır.",
  uyaran="belge", gorsel_islev="Âlimin hayatına ait bilgiler yalnız kartlardadır.",
  g=lambda y: svgyaz(y, C.kartlar([("I", "Bağdat'ta açıkladığı bazı görüşleri, Mısır'a yerleştikten sonra değiştirmiştir."), ("II", "Kur'an'ı çocuk yaşta ezberlemiştir."), ("III", "Medine'de İmam Mâlik'ten ders almıştır."), ("IV", "Görüşleri öğrencileri aracılığıyla geniş bir bölgeye yayılmıştır.")]))),
25: on("Mü'minler kardeştir; ayrıntıdaki görüş farkı bu bağı koparmamalıdır.", "İki arkadaş namazdaki bir ayrıntı yüzünden kırılmış; ayet kardeşliği hatırlatıyor.", "Uygun öneri, saygıyı ve kardeşliği korumaktır.",
  **sec("B", "Birbirlerinin gerekçesini dinleyip dostluklarını sürdürmeleri", [("Haklı olan anlaşılana kadar birbirleriyle konuşmamaları", "Önce tartışmanın sonuçlanmasını bekler; ayet kardeşliği şarta bağlamaz."), ("Aralarında oylama yapıp kazanan yoruma uymaları", "Yorumun değerini oy sayısıyla ölçer; saygı aynı uygulamayı gerektirmez."), ("Bir daha birlikte namaz kılmamaya karar vermeleri", "Tartışmayı önlemek için uzaklaşır, kardeşlik bağını zayıflatır.")])),
26: on("Benzetmede her öge bir şeyi karşılar: çıkış noktası kaynak, ondan ayrılanlar yorumlardır.", "Haritada üç dere tek pınardan çıkıyor; öğretmen dereleri yorumlara benzetiyor.", "Pınar, yorumların dayandığı tek kaynağı temsil eder.",
  istem="A hand-drawn style landscape map seen from above. At the top centre a single spring coming out of a rock with clear blue water. From this one spring three separate streams flow down: the first curves left to a small village of stone houses, the second goes straight down to a village with wheat fields, the third curves right to a village with palm trees. All three streams clearly start at the same spring. Leave an empty light area beside the spring and beside each village for labels. No people, no writing.",
  **sec("B", "Yorumların dayandığı ortak kaynağı", [("Yorum yapan âlimlerin yaşadığı yeri", "Köylerle pınarı karıştırır; yaşanan yerler derelerin ulaştığı köylerdir."), ("Yorumları değiştiren zaman şartlarını", "Suyun akmasını zamanın geçmesi sanır; pınar akışın başladığı yerdir."), ("Yorumların sonunda ulaşılan ortak görüşü", "Akış yönünü ters okur; dereler pınarda birleşmiyor, oradan ayrılıyor.")])),
27: yen("KG3", "dinî soru hattı", "2 ile aynı bölge–sorun tablosu ve aynı cevap",
  "Bir dinî bilgilendirme hattına bir günde dört soru gelmiştir. Görevli, soruları “zamanın değişmesiyle ortaya çıkanlar” ve “yaşanılan çevreden kaynaklananlar” diye iki dosyaya ayıracaktır.\n\n**Sorular hangi seçenekte doğru ayrılmıştır?**",
  sec("A", "Zaman: 1 ve 3, çevre: 2 ve 4", [("Zaman: 1 ve 2, çevre: 3 ve 4", "Karın kışın yağmasını zaman değişimi sayar, elektronik cüzdanı çevreye bağlar."), ("Zaman: 2 ve 4, çevre: 1 ve 3", "İki dosyanın adını ters kullanır; kar ve susuzluk çevre şartıdır."), ("Zaman: 3 ve 4, çevre: 1 ve 2", "Su sıkıntısını yeni bir sorun sanır; internet alışverişini çevreye bağlar.")]),
  "Eskiden bulunmayan bir buluşla gelen soru zamana, iklim ve yer şartından doğan soru çevreye bağlıdır.", "1 internet, 3 elektronik cüzdan: yeni buluş. 2 kar, 4 susuz çöl: doğal çevre.", "Zaman 1 ve 3, çevre 2 ve 4'tür.",
  uyaran="belge", gorsel_islev="Hatta gelen dört soru yalnız listededir.",
  g=lambda y: svgyaz(y, defter("GELEN SORULAR", ["Ürünü görmeden internetten satın almak dinen uygun mudur?", "Yolumuz kardan kapanınca cuma namazı için ne yapmalıyız?", "Elektronik cüzdanımdaki paranın zekâtını nasıl hesaplarım?", "Çölde çalışıyoruz, suyumuz yetmeyince abdesti nasıl alırız?"], True))),
28: on("Sözlük dili, harita çevreyi, saat zamanı, kütüphane bilgi birikimini anlatır.", "I sözlükle sözcük anlamlarını, II saatle zamanı doğru eşliyor; III Kur'an'ın değiştiğini söylüyor.", "Kur'an değişmediği için doğru yargılar I ve II'dir.",
  dict(A="Saatin yalnız namaz vaktini anlattığını düşünür, II'yi elemiş olur.", C="Kütüphanedeki kitap çokluğunu Kur'an'ın değişmesi sanır, I'i de atlar.", D="III'teki 'Kur'an'ın değişmesi' ifadesini bilginin artmasıyla karıştırır.")),
29: yen("KG6", "âlimin çalışma notları", "iki sayıdan büyüğünü bulmaktan ibaret",
  "Bir âlimin aynı konuda değişik zamanlarda tuttuğu notlar aşağıda verilmiştir.\n\n**Âlimin görüşünü değiştirmesine ne yol açmıştır?**",
  sec("D", "Yeni bir hadis öğrenmesi", [("Başka bir şehre taşınması", "Basra adını görünce taşınma düşünür; oradan gelen kişi öğrencidir."), ("Konunun başka bir konuya dönmesi", "Görüşün değişmesini konunun değişmesi sanır; üç not da aynı konudadır."), ("Bir sözcüğün anlamını unutması", "Dille ilgili sebep arar; notlarda sözcük anlamından söz edilmiyor.")]),
  "Bilgi birikimi arttıkça yorum da değişebilir; yeni bir delil önceki görüşü gözden geçirtir.", "Önce hadis bilinmiyor, sonra öğrenci bir hadis aktarıyor, ardından görüş değişiyor.", "Değişikliğe yeni öğrenilen hadis yol açmıştır.",
  uyaran="belge", gorsel_islev="Görüş değişikliğinin öncesi ve sonrası yalnız notlardadır.",
  g=lambda y: svgyaz(y, defter("ÇALIŞMA NOTLARIM", ["Bu konuda bana ulaşan bir hadis yok; görüşümü ayetten çıkardım.", "Basra'dan gelen öğrencim, aynı konuda sağlam bir hadis aktardı.", "Hadisi inceledim; önceki görüşümden vazgeçtim."], True))),
30: on("Araç ve yöntemler zamana göre değişir; inanç esasları değişmez.", "Tabloda ulaşım, para ve aydınlatma satırlarında geçmişle günümüz farklı.", "Allah'ın bir olduğuna inanmak değişmez.",
  dict(B="Hac ibadetinin sürmesine bakar; tabloda deve kervanının yerini uçak almıştır.", C="Zekâtın farz kalmasına bakar; altın sikkenin yerini banka havalesi almıştır.", D="Camilerin hep aydınlatılmasına bakar; kandilden elektriğe geçilmiştir.")),
31: yen("KG12", "gözlük benzetmesi", "tohum–toprak benzetmesi; 7, 26, 42, 47 ile aynı küme",
  "Öğretmen şu benzetmeyi yapmıştır: “Hepimiz aynı kitaba bakarız ama her birimizin gözlüğü farklıdır. Gözlüğün camını bilgimiz ve yaşadığımız çevre oluşturur.”\n\n**Bu benzetmeye göre gözlüğün camı değişince ne değişir?**",
  sec("D", "Kitaptaki ayrıntıların anlaşılma biçimi", [("Kitapta yazılı olan sözcükler", "Bakanla bakılanı karıştırır; gözlük değişse de kitabın yazısı aynı kalır."), ("Kitabın dayandığı kaynak", "Yorumun değişmesini kaynağın değişmesi sanır."), ("Kitaptaki temel inanç esasları", "Ayrıntıdaki farkı temel esaslara taşır; bunlar ortaktır.")]),
  "Benzetmede kitap ortak kaynağı, gözlük kişinin bilgi ve çevresini anlatır.", "Cam bilgiyle ve çevreyle oluşuyor; kitap herkes için aynı.", "Değişen, ayrıntıların anlaşılma biçimi yani yorumdur."),
32: on("Aynı sözcüğün cümleye göre farklı anlaşılması dilden kaynaklanan bir durumdur.", "Defterde 'gül' bir cümlede çiçek, ötekinde gülmek anlamında.", "Benzer örnek, ayetteki bir sözcüğün farklı anlaşılmasıdır.",
  **sec("A", "Ayetteki bir sözcüğe âlimlerin farklı anlam vermesi", [("Bir âlimin başka şehirdeki rivayete ulaşamaması", "Yanlış anlama ile bilgi eksikliğini aynı sayar; bu bilgi birikimidir."), ("Soğuk bölgede yaşayanlara kolaylık önerilmesi", "Farklı duruma farklı çözümü benzer bulur; bu çevreyle ilgilidir."), ("Uçak yolculuğu için yeni açıklama yapılması", "Farklı açıklamaya takılır; bu, zamanın değişmesiyle ilgilidir.")])),
33: on("Bir söz, kelimelerine ya da amacına bakılarak anlaşılabilir.", "Yolda kılanlar 'acele etmemizi istedi' diyor; ötekiler söylenen yere varmayı bekliyor.", "Yolda kılanlar amaca, varınca kılanlar kelimelere öncelik vermiştir.",
  **sec("C", "Yolda kılanlar sözün amacına, varınca kılanlar kelimelerine bakmıştır.", [("Yolda kılanlar sözü duymamış, varınca kılanlar ise sözü duymuştur.", "Farkı bilgi eksikliğine bağlar; yolda kılanlar da sözü anlatarak yorumluyor."), ("Yolda kılanlar sözün kelimelerine, varınca kılanlar amacına bakmıştır.", "İki grubu yer değiştirir; 'acele etmemizi istedi' sözü amacı gösterir."), ("Yolda kılanlar vakti, varınca kılanlar savaş hazırlığını düşünmüştür.", "Varınca kılanların gerekçesini metinde olmayan bir nedene bağlar.")])),
34: yen("KG14", "ortak konular listesi", "'iki temel kaynak hangisidir' ezber sorusu",
  "Bir öğretmen, Müslümanların görüş birliği içinde olduğu konularla farklı yorumladığı konuları iki sütuna ayırmıştır. Öğrencilerden sütunların kuralını bulup yeni bir örnek eklemelerini istemiştir.\n\n**Hangi konu ikinci sütuna eklenebilir?**",
  sec("B", "Namazda otururken parmakların tutuluş biçimi", [("Ramazan ayında oruç tutmanın farz oluşu", "İbadetle ilgili her konuyu ayrıntı sanır; orucun farz oluşu ortaktır."), ("Hz. Muhammed'in (sav) son peygamber oluşu", "Peygamberle ilgili konuyu yoruma açık sanır; bu bir inanç esasıdır."), ("Meleklerin varlığına inanmanın gerekli oluşu", "Görülmeyen varlıklar konusunda görüş ayrılığı olduğunu düşünür; bu iman esasıdır.")]),
  "İnanç esasları ve temel farzlar ortaktır; yorum farkı uygulamanın ayrıntılarında görülür.", "İkinci sütunda ellerin duruşu ve kan akmasının abdeste etkisi var; bunlar ayrıntıdır.", "Parmakların tutuluş biçimi de uygulama ayrıntısıdır.",
  uyaran="tablo", gorsel_islev="Sütunların kuralını veren örnekler yalnız tablodadır.",
  g=lambda y: svgyaz(y, tablo("", ["1. sütun: Görüş birliği olanlar", "2. sütun: Farklı yorumlananlar"], [["Allah'ın bir olduğu", "Namazda ayakta dururken ellerin bağlanması ya da salınması"], ["Beş vakit namazın farz olduğu", "Vücuttan kan akmasının abdesti bozup bozmadığı"]], [.45, .55]))),
35: on("Sözcük anlamı dille, duyulmayan hadis bilgi birikimiyle, iklim coğrafyayla ilgilidir.", "a başka şehirdeki hadisi duymamak, b soğuk iklim, c sözcüğün çok anlamlılığı.", "Eşleştirme 1-c, 2-a, 3-b'dir.",
  dict(A="Dili soğuk iklimle eşler, coğrafyayı sözcük anlamına bağlar.", B="Duyulmayan hadisi dil sorunu, çok anlamlı sözcüğü bilgi birikimi sanır.", C="Dili doğru bulur, bilgi birikimi ile coğrafyanın örneklerini değiştirir.")),
36: on("Kur'an ve sünnetten çıkarılan farklı uygulamalar saygıyla karşılanır.", "Selin, elleri salarak namaz kılmanın hadislerin farklı yorumuna dayandığını öğrenmiş.", "Uygun tutum, dayanağını bilip saygı duymaktır.",
  **sec("A", "Uygulamanın dinî bir dayanağı olduğunu bilip saygı duymak", [("Kendi uygulamasını bırakıp o camide ellerini salmak", "Saygıyı uyum sağlamak sanır; kendi yorumunu bırakması gerekmez."), ("Namazdan sonra o kişilere doğru uygulamayı öğretmek", "Kendi bildiğini tek doğru sayar; öteki uygulama da hadise dayanıyor."), ("O camide bir daha namaz kılmamaya karar vermek", "Farklılıktan uzaklaşmayı çözüm sanır, birlik duygusunu zedeler.")])),
37: yen("KG3", "sınıf anketi", "12 ve 38 ile aynı mesaj/kart kalıbı",
  "Bir sınıfta 30 öğrenciye “Dinî bir konuda sizinkinden farklı bir yorumla karşılaşınca ilk ne yaparsınız?” diye sorulmuş, cevaplar grafikte gösterilmiştir.\n\n**Grafikten hangi sonuç çıkarılır?**",
  sec("C", "Çoğunluk farklı yorumu gerekçesini sorarak ya da saygıyla karşılamaktadır.", [("Gerekçesini soranlar, öteki öğrencilerin toplamından fazladır.", "En büyük dilimi yarıdan çok sanır; 12, geri kalan 18'den azdır."), ("Yanlış olduğunu söyleyenler, saygı duyduğunu belirtenlerden fazladır.", "İki dilimi karıştırır; 6 öğrenci 9 öğrenciden azdır."), ("Öğrencilerin yarısı farklı yorumlarla ilgilenmemektedir.", "En küçük dilimi büyütür; ilgilenmeyenler 30 öğrencinin 3'üdür.")]),
  "Dilimler toplanarak ortak tutumu gösterenlerin sayısı bütünle karşılaştırılır.", "Gerekçesini soran 12 + saygı duyan 9 = 21; 21, 30'un yarısından fazladır.", "Çoğunluk farklı yoruma olumlu yaklaşmaktadır.",
  uyaran="grafik", gorsel_islev="Cevapların dağılımı yalnız grafiktedir.",
  g=lambda y: svgyaz(y, C.daire([("Gerekçesini sorarım: 12", 12), ("Saygı duyarım: 9", 9), ("Yanlış derim: 6", 6), ("İlgilenmem: 3", 3)], "30 öğrencinin cevabı", yuzde=False))),
38: yen("KG2", "uçakta namaz sorusu", "12 ve 37 ile aynı 'yanlış bilgi' kalıbı",
  "Uçakta seyahat eden bir yolcunun namazla ilgili sorusuna iki din görevlisi aşağıdaki cevapları vermiştir.\n\n**İki yorumda da değişmeyen nokta hangisidir?**",
  sec("A", "Namazın vakti içinde kılınması gerektiği", [("Namazın koltukta oturarak kılınması gerektiği", "Yalnız birinci cevaptaki uygulamayı ikisine de ait sanır."), ("Namaz için uçağın inmesinin beklenmesi gerektiği", "Yalnız ikinci cevaptaki öneriyi ortak nokta sayar."), ("Yolculukta namazın daha sonraya bırakılabileceği", "Beklemeyi vakti geçirmek sanır; ikinci cevap 'vakit çıkmadan' diyor.")]),
  "Yorumlar uygulamanın ayrıntısında ayrılır, temel hüküm ortak kalır.", "Birinci: 'vakti geçirmeden koltuğunda'; ikinci: 'vakit çıkmadan inecekse yerde'.", "Ortak nokta, namazın vakti içinde kılınmasıdır.",
  uyaran="belge", gorsel_islev="İki görevlinin cevabı yalnız yazışmadadır.",
  g=lambda y: svgyaz(y, C.sohbet([("Yolcu", "Uçaktayken namaz vakti girerse ne yapmalıyım?", "sag"), ("1. görevli", "Vakti geçirmeden, koltuğunda oturarak kılabilirsin.", "sol"), ("2. görevli", "Uçak vakit çıkmadan inecekse bekleyip yerde kılman daha uygundur.", "sol")], "Soru–cevap"))),
39: yen("KG10", "sınıf içi genelleme", "15 ile aynı D/Y ağacı",
  "Baran, “Âlimler arasındaki görüş farkı, birinin bildiği hadisi ötekinin bilmemesinden doğar; herkes aynı hadisleri bilseydi fark kalmazdı.” demiştir.\n\n**Baran'ın genellemesinin eksik olduğunu gösteren örnek hangisidir?**",
  sec("C", "Aynı hadisi bilen iki âlimin hadisteki bir sözcüğü farklı anlaması", [("Bir âlimin yeni bir hadis öğrenince eski görüşünden dönmesi", "Genellemeyi destekleyen örneği çürüten örnek sanır."), ("Şehirler arası yolculuk yapan âlimin daha çok hadis derlemesi", "Bilgi birikimini anlatan örneği seçer; bu, Baran'ın görüşüyle uyumludur."), ("Bir hadisi duyan sahabilerin aynı kararda birleşmesi", "Hadis öğrenilince farkın kalktığını gösteren örneği seçer.")]),
  "Bir genellemeyi, koşulu sağladığı hâlde sonucu sağlamayan örnek çürütür.", "Koşul: iki âlim de hadisi biliyor. Sonuç: görüşleri yine farklı; sebep dildir.", "Aynı hadisi farklı anlayan âlimler genellemenin eksik olduğunu gösterir."),
40: yen("KG9", "yeni bir ilaç sorusu", "16 ile aynı akış şeması kalıbı",
  "Bir din kurulu, yeni geliştirilen bir ilacın orucu bozup bozmadığını görüşecektir. Üyeler, oruçla ilgili ayet ve hadisleri bir araya getirmiştir.\n\n**Kurulun karar vermeden önce uzmanlardan hangi bilgiyi alması en gereklidir?**",
  sec("C", "İlacın vücuda nasıl girdiği ve ne yaptığı", [("İlacın kaç liraya satıldığı ve nerede üretildiği", "İlaçla ilgili her bilgiyi gerekli sayar; fiyat orucu etkilemez."), ("İlacı geçen yıl kaç kişinin kullandığı", "Yaygınlığı dinî hükmün ölçüsü sanır."), ("İlacın adının hangi dilden geldiği", "Dil sebebini düşünür; burada çözülecek olan bir sözcük değildir.")]),
  "Zamanla ortaya çıkan yeni durumlar, konunun uzmanından bilgi alınarak kaynaklara göre yorumlanır.", "Oruç yeme ve içmeyle bozulur; ilacın bunlara benzeyip benzemediği bilinmelidir.", "Gerekli bilgi, ilacın vücuda girişi ve etkisidir."),
41: yen("KG8", "dergi kapağı", "11 ve 25 ile aynı ayet ve aynı sonuç",
  "Bir okul dergisi, yorum farklılıkları için özel sayı hazırlamaktadır. Kapak başlığı hem “Mü'minler ancak kardeştirler.” (Hucurât suresi, 10. ayet) ayetinin mesajını hem de yorumların ortak dayanağını yansıtmalıdır.\n\n**İki ölçüte de uyan başlık hangisidir?**",
  sec("D", "“Kaynağımız bir, yorumlarımız çeşitli, kardeşliğimiz ortak”", [("“Kardeşliğimiz ortak, kaynaklarımız ayrı, yollarımız çeşitli”", "Kardeşlik ölçütünü bulur, kaynağın ortak olduğunu gözden kaçırır."), ("“Kaynağımız bir, yorumumuz bir, düşüncemiz bir”", "Birliği tek yorum sanır; özel sayının konusu yorumların farklılığıdır."), ("“Kaynağımız bir, yorumlarımız çeşitli, yolumuz ayrı”", "Kaynağı doğru yazar, 'yolumuz ayrı' sözüyle kardeşliği zayıflatır.")]),
  "İki ölçüt vardır: ortak kaynak (Kur'an ve sünnet) ve mü'minlerin kardeşliği.", "D başlığı kaynağın birliğini, yorumların çeşitliliğini ve kardeşliği birlikte söylüyor.", "İki ölçüte de uyan başlık odur."),
42: yen("KG6", "eski bir el yazması", "soru işaretli kart; 6, 24, 26 ile aynı benzetme",
  "Bir müzede, adı bilinmeyen bir âlimin yüzyıllar önce yazdığı ilmihâl sergilenmektedir. Eserin günümüze ulaşan içindekiler sayfası aşağıdadır.\n\n**Konulara bakılırsa âlimin nerede yaşamış olması beklenir?**",
  sec("C", "Çöl kıyısındaki bir kervan şehrinde", [("Karla kaplı yüksek bir dağ köyünde", "Zor doğa şartlarını kışla özdeşleştirir; sayfada kar ya da soğuk yok."), ("Balıkçılıkla geçinen bir ada kasabasında", "'Yolcu' sözcüğünü denizciliğe bağlar; konular kum ve kervan."), ("Bol yağış alan bir nehir ovasında", "Su konularının çokluğunu bol su sanır; konular su kıtlığını anlatıyor.")]),
  "Âlimler çevrelerinde yaşanan sorunları daha ayrıntılı ele alır; konular çevrenin ipucudur.", "Kum fırtınası, kervan, yetmeyen su ve kuyu paylaşımı çöl hayatını gösteriyor.", "Âlim çöl kıyısındaki bir kervan şehrinde yaşamış olmalıdır.",
  uyaran="belge", gorsel_islev="Eserin konuları yalnız içindekiler sayfasındadır.",
  g=lambda y: svgyaz(y, defter("İÇİNDEKİLER", ["Kum fırtınasında namaz vaktini belirlemek", "Suyu yetmeyen yolcunun teyemmümü", "Kervanda toplu namaz", "Ortak kuyudan su almada hak"], True))),
43: yen("KG13", "hadis yolculuğu planı", "8 ve 35 ile aynı sebep–örnek eşleştirmesi",
  "Bir âlim, incelediği konudaki beş hadisin tamamını doğrudan rivayet edenlerden dinlemek ve en az sayıda şehre gitmek istemektedir. Hadisler harflerle, hangi şehirde rivayet edildikleri tabloda gösterilmiştir.\n\n**Âlimin gideceği şehirler ve bu yolculukla azalacak yorum farklılığı sebebi hangi seçenekte doğru verilmiştir?**",
  sec("A", "Medine ve Basra; bilgi birikimindeki fark", [("Medine ve Kûfe; bilgi birikimindeki fark", "Sebebi doğru bulur; E hadisinin bu iki şehirde bulunmadığını atlar."), ("Medine ve Basra; sözcüklere verilen anlam farkı", "Şehirleri doğru bulur; hadise ulaşmayı sözcüğü farklı anlamakla karıştırır."), ("Medine, Basra ve Şam; yaşanan çevredeki fark", "Şam'ın yeni hadis eklemediğini görmez, yolculuğu çevre sebebine bağlar.")]),
  "Âlimlerin ulaştığı hadislerin farklı olması, yorum farklılığının bilgi birikimiyle ilgili sebebidir; hadis yolculukları bu farkı azaltır.", "Medine: A, B, C; Basra: D, E. İki şehir beş hadisi tamamlıyor; başka hiçbir ikili bunu sağlamıyor.", "Âlim Medine ve Basra'ya gider; bilgi birikimindeki fark azalır.",
  uyaran="tablo", gorsel_islev="Hadislerin şehirlere dağılımı yalnız tablodadır.",
  g=lambda y: svgyaz(y, tablo("Hadislerin rivayet edildiği şehirler", ["Şehir", "Hadisler"], [["Medine", "A, B, C"], ["Kûfe", "C, D"], ["Basra", "D, E"], ["Şam", "A, E"]]))),
44: yen("KG10", "gazete köşesi", "18 ile aynı 'yol ayrımı' kalıbı",
  "Okul gazetesindeki bir yazıda “Farklı yorumlar Peygamberimizden çok sonra, dinin zayıfladığı dönemde çıkmıştır.” denmektedir.\n\n**Bu iddiayı çürüten bilgi hangisidir?**",
  sec("B", "Peygamberimizin bir sözünü sahabiler farklı anlamış, o da iki grubu kınamamıştır.", [("Hicri ikinci yüzyılda âlimlerin görüşleri çevresinde mezhepler oluşmuştur.", "Yorumların sonradan sistemleşmesini anlatan bilgiyi seçer; bu, iddiayı çürütmez."), ("Uçak ve uzay yolculuğu için günümüzde yeni dinî açıklamalar yapılmıştır.", "Yakın döneme ait örneği seçer; iddia da geç dönemden söz ediyor."), ("Âlimler hadis öğrenmek için şehirler arasında uzun yolculuklar yapmıştır.", "Bilgi birikimini anlatan doğru bir bilgiyi iddiayla ilgili sanır.")]),
  "Bir iddiayı, onun söylediğinin tersini gösteren kesin bir örnek çürütür.", "Benî Kurayza olayı Peygamberimiz hayattayken yaşanmış; iki anlayış da kınanmamıştır (Buhârî, Salâtü'l-havf, 5).", "Yorum farkı onun döneminde de vardı, dinin zayıflığı değildir."),
45: on("Bir hadisin herkesçe bilinmemesi, görüşlerin farklılaşmasına yol açabilir.", "Sahabiler önce farklı görüş bildiriyor; Abdurrahman b. Avf hadisi aktarınca tartışma bitiyor.", "Sebep, hadisin herkes tarafından bilinmemesidir.",
  **sec("D", "İlgili hadisin herkes tarafından bilinmemesi", [("Hadisteki bir sözcüğün birkaç anlama gelmesi", "Dil sebebini seçer; hadis aktarılınca anlam tartışması çıkmıyor."), ("Şam'ın ikliminin Medine'den farklı olması", "Yolculuğu çevre sebebine bağlar; tartışma iklim yüzünden değildir."), ("Salgının daha önce hiç yaşanmamış olması", "Yeni sorun çıktığını sanır; Peygamberimizin bu konuda öğüdü vardı.")])),
46: on("Âlimlerin bildiği hadisler farklıysa dayandıkları deliller de farklı olabilir.", "Konuyla ilgili D hadisi yalnız 2. âlimin dairesinde; B ve C ortak.", "Görüş farkı ulaşılan bilgi farkından doğabilir.",
  **sec("C", "1. âlim, konuyla ilgili hadisi bilmediği için farklı görüş bildirmiş olabilir.", [("İki âlimin ortak bildiği hadis yoktur, bu yüzden görüşleri ayrılmıştır.", "Kesişim bölgesindeki B ve C hadislerini okumaz."), ("2. âlim daha az hadis bildiği için konuyla ilgili hadise ulaşamamıştır.", "Âlimlerin yerini değiştirir; 1. âlim üç, 2. âlim dört hadis biliyor."), ("İki âlim D hadisini farklı anladığı için farklı görüş bildirmiştir.", "D hadisini ortak sanır; bu hadis yalnız 2. âlimin bölümündedir.")])),
47: on("Benzetmede pınar ortak kaynağı, kaplar çevreyi, suyun aldığı biçim yorumu anlatır.", "I tek pınarı kaynağa, II kapları çevreye bağlıyor; III aynı suyu farklı kaynak sayıyor.", "Doğru yargılar I ve II'dir.",
  dict(A="Kapların suya biçim vermesini çevrenin etkisiyle ilişkilendiremez.", C="Biçim değişikliğini kaynak değişikliği sanır, I'deki tek pınarı atlar.", D="III'teki 'farklı kaynaklar' ifadesinin tek pınarla çeliştiğini görmez.")),
48: on("Aynı şeye farklı açıdan bakınca farklı ayrıntılar görülür; bakılan şey değişmez.", "Önden iki minare, yandan dört minare, havadan avlu görünüyor; üç kart da aynı camiye ait.", "'Yalnız biri camiye aittir' yargısına ulaşılamaz.",
  kok="Bir fotoğraf yarışmasında aynı caminin üç farklı açıdan çekilmiş fotoğrafları kartlarda tanıtılmıştır. Öğretmen bu kartları yorum farklılıklarını anlatmak için kullanmıştır.\n\n**Kartlardaki bilgilerle aşağıdaki yargılardan hangisine <u>ulaşılamaz</u>?**",
  istem="Three equal photo frames side by side showing the same domed stone mosque from three angles. Left frame: front view, one large dome and two minarets visible. Middle frame: side view, four minarets and a row of half domes visible. Right frame: view from the air, the large dome and a square courtyard with a fountain visible, four minarets at the corners. Same pale stone and same grey-blue domes in every frame, clear sky. Leave an empty strip under each frame for a label. No people, no writing.",
  **sec("B", "Fotoğraflardan yalnız biri bu camiye aittir.", [("Aynı yapı farklı açılardan farklı görünebilir.", "Minare sayısındaki farkın bakış açısından doğduğunu fark etmez."), ("Avlu, yalnız havadan çekilen fotoğrafta görünmektedir.", "Avlunun ilk iki kartta geçmediğini denetlemez."), ("Fotoğraflar birlikte camiyi daha iyi tanıtır.", "Görünüşlerin birbirini tamamladığını düşünmez.")])),
49: on("Yorum farkı ayrıntılardadır; temel esaslar ve kaynak ortaktır.", "Kerem farklılıktan 'doğru yok' sonucunu çıkarıyor; Deniz temelde birlik, ayrıntıda fark diyor.", "Doğru değerlendirme Deniz'in görüşünü destekler.",
  **sec("D", "Deniz'in sözü doğrudur; yorumlar ortak kaynağa ve temel esaslara bağlıdır.", [("İkisinin sözü de doğrudur; temel esaslar da kişiye göre yorumlanabilir.", "Ayrıntıdaki farkı temel esaslara taşır."), ("Kerem'in sözü doğrudur; farklı yorumların birlikte doğru yanı olamaz.", "Farklı görüşlerin aynı kaynağa dayanabileceğini hesaba katmaz."), ("İkisinin sözü de yanlıştır; dinde ayrıntılarda da farklı yorum bulunmaz.", "Yorum farkının varlığını kabul etmez; sahabe döneminde bile örneği vardır.")])),
50: on("Eskiden olmayan durumlar, âlimlerin kaynaklara bakarak yeni açıklama yapmasını gerektirir.", "Haberde uzay istasyonunda 16 gün doğumu ve 'geçmişte hiç karşılaşılmamış' ifadesi var.", "Sebep zamanın ve şartların değişmesidir.",
  dict(B="Haberdeki 'vakit' sözcüğünün anlamına takılır; sorun sözcükten doğmuyor.", C="Açıklama yapan âlimlere bakar; haberde bilgilerinin farklı olduğu yazmıyor.", D="Astronotların farklı ülkelerden oluşunu din farkı sanır; haberde bu bilgi yok.")),
}
O = {
1: dict(karar="onar", kurgu="KG12", parts=[
  ("Silindirin ve gölgelerin din anlayışında neye benzetilebileceğini yazınız.", "Silindir dinin ortak kaynağına (Kur'an ve sünnet), gölgeler bu kaynağın farklı yorumlarına benzer.", 4, (2, "Silindir ya da gölgelerden yalnız birini doğru açıklayan cevap 2 puan alır.")),
  ("Yalnız 1. gölgeyi gören birinin cismin küre olduğunu düşünmesinin yorumlarla ilgili neyi gösterdiğini açıklayınız.", "Tek bir açıdan bakmanın eksik anlamaya yol açabileceğini; farklı yorumların birlikte daha iyi anlamayı sağladığını gösterir.", 4, (2, "“Yanılmış” yazıp tek açıdan bakmanın eksikliğine bağlamayan cevap 2 puan alır."))]),
2: dict(karar="yenile", kurgu="KG17", baglam_alani="dört âlimin mektupları", neden="dört sebebi ezberden yazdırıyor",
  kok="Tarih boyunca âlimler farklı şartlarda çalışmıştır. Aşağıda dört âlimin mektuplarından kısa bölümler verilmiştir.",
  parts=[
  ("Her mektubun yorum farklılığının hangi sebebini gösterdiğini yazınız.", "1: coğrafi çevre; 2: bilgi birikimi; 3: dilin özellikleri; 4: zaman ve şartların değişmesi.", 4, (1, "Doğru yazılan her sebep 1 puandır.")),
  ("2. mektubu yazan âlimin görüşünün ileride değişip değişmeyeceğini gerekçesiyle belirtiniz.", "Değişebilir; Medine'deki hadisleri öğrenince yeni bir delile ulaşabilir.", 3, (1, "“Değişebilir” yazıp yeni bilgiye bağlamayan cevap 1 puan alır.")),
  ("4. mektuptakine benzer, günümüzden bir örnek yazınız.", "Yapay zekâyla hazırlanan sözleşmeler, elektronik parayla zekât vb.", 2, (1, "Yeni bir araç yazıp dinî bir soruyla ilişkilendirmeyen cevap 1 puan alır."))],
  uyaran="belge", gorsel_islev="Âlimlerin karşılaştığı durumlar yalnız mektup kartlarındadır.",
  g=lambda y: svgyaz(y, C.kartlar([("1. mektup", "Köyümüz yılın beş ayı kar altında; halk abdest için ılık su bulamıyor."), ("2. mektup", "Medine'de rivayet edilen hadisler henüz bana ulaşmadı."), ("3. mektup", "Ayetteki sözcük hem 'el' hem 'güç' demek; ben ikincisini seçtim."), ("4. mektup", "Matbaa kuruldu; Kur'an'ın baskıyla çoğaltılmasını soruyorlar.")]))),
3: dict(karar="yenile", kurgu="KG4", baglam_alani="sınıf sözlüğü", neden="kavram tanımını ezberden yazdırıyor",
  kok="Bir öğrenci, sınıf sözlüğü için dört madde yazmıştır. Öğretmen, iki maddede hata bulunduğunu söylemiştir.",
  parts=[
  ("Hatalı iki maddenin numarasını yazınız.", "2 ve 4.", 2, (1, "Numaralardan yalnız biri doğruysa 1 puan verilir.")),
  ("Hatalı maddelerin doğrusunu yazınız.", "2: Yorumların temel kaynakları Kur'an ve sünnettir. 4: Yorum farklılığı temel inanç esaslarında değil, ayrıntılarda görülür.", 4, (2, "Maddelerden yalnız birini doğru düzelten cevap 2 puan alır.")),
  ("4. maddedeki hata düzeltilmezse okuyanların nasıl yanlış bir düşünceye kapılacağını açıklayınız.", "Müslümanların Allah'a ve ahirete imanda da ayrıldığını, farklı yorumların farklı dinler olduğunu sanabilirler.", 3, (1, "“Yanlış öğrenirler” yazıp yanlış düşünceyi belirtmeyen cevap 1 puan alır."))],
  uyaran="belge", gorsel_islev="Sözlük maddeleri yalnız defter sayfasındadır.",
  g=lambda y: svgyaz(y, defter("SINIF SÖZLÜĞÜ", ["Yorum: Dinin kaynaklarını anlama ve açıklama çabası.", "Yorumların kaynağı: Âlimlerin yaşadığı yerin gelenekleri.", "Bilgi birikimi: Âlimin ulaştığı ayet, hadis ve kaynaklar.", "Yorum farklılığı: İman esaslarının kişiye göre değişmesi."], True))),
4: dict(karar="onar", kurgu="KG2", parts=[
  ("İki kitaplığı karşılaştırarak âlimler arasındaki farkı yazınız.", "1. âlimin birkaç kitabı, 2. âlimin üç raf dolusu kitabı vardır; ulaştıkları bilgi farklıdır.", 3, (1, "Yalnız kitap sayısının farklı olduğunu yazıp bilgi birikimine bağlamayan cevap 1 puan alır.")),
  ("Bu farkın aynı konudaki yorumlarını nasıl etkileyebileceğini açıklayınız.", "2. âlim, 1. âlimin bilmediği bir hadise dayanarak farklı bir sonuca ulaşabilir.", 3, (1, "“Farklı yorum yaparlar” yazıp sebebini belirtmeyen cevap 1 puan alır.")),
  ("“Kitabı çok olanın her yorumu doğrudur.” düşüncesini değerlendiriniz.", "Doğru değildir; bilgi önemlidir ama kaynakları nasıl anladığı da önemlidir, çok bilen de yanılabilir.", 3, (1, "“Yanlıştır” yazıp gerekçe göstermeyen cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG15", parts=[
  ("Resimlerdeki yerlerin gösterdiği yorum farklılığı sebebini yazınız.", "Coğrafi ve kültürel çevrenin farklı olması.", 2, (1, "“Yerleri farklı” yazıp çevre etkisini adlandırmayan cevap 1 puan alır.")),
  ("Her yer için orada yaşayanların sorabileceği dinî bir soru yazınız.", "Çöl: Su yoksa nasıl abdest alırım? Dağ köyü: Kar yolu kapatınca cumaya nasıl giderim? Liman: Gemide kıbleyi nasıl bulurum?", 6, (2, "Yerin şartlarıyla ilişkili her soru 2 puandır.")),
  ("Bu üç yerde değişmeyen dinî bir esası gerekçesiyle yazınız.", "Namazın farz oluşu değişmez; çevre uygulamanın biçimini etkiler, temel hükmü değiştirmez.", 3, (1, "Esası yazıp neden değişmediğini açıklamayan cevap 1 puan alır."))]),
6: dict(karar="onar", kurgu="KG17", parts=[
  ("Resimdeki değişimin gösterdiği yorum farklılığı sebebini yazınız.", "Zamanın ve yaşam şartlarının değişmesi.", 2, (1, "Yalnız resimdeki araçların değiştiğini yazan cevap 1 puan alır.")),
  ("Kervanla ve otobüsle yolculuk yapan iki kişinin namazla ilgili sorularının nasıl farklılaşacağını yazınız.", "Kervandaki kişi su bulmayı ve kıbleyi sorar; otobüsteki kişi aracın ne zaman duracağını, koltukta kılıp kılamayacağını sorar.", 4, (2, "Yolculardan yalnız birinin sorusunu yazan cevap 2 puan alır.")),
  ("Âlimlerin yeni şartlarda da Kur'an ve sünnete başvurmasının nedenini açıklayınız.", "Yorumun geçerli olması için dinin kaynaklarına dayanması gerekir; şartlar değişse de kaynak aynıdır.", 3, (1, "“Kaynak oldukları için” yazıp şart değişimiyle ilişki kurmayan cevap 1 puan alır."))]),
7: dict(karar="onar", kurgu="KG12", parts=[
  ("Gövdedeki boş kutuya yazılması gerekeni yazınız.", "Kur'an ve sünnet.", 2, (1, "Yalnız Kur'an'ı ya da yalnız sünneti yazan cevap 1 puan alır.")),
  ("Şemadan yorum farklılıklarıyla ilgili çıkarılabilecek iki sonuç yazınız.", "Kaynak birdir, yorumlar çoktur; bütün yorumlar aynı kaynağa bağlıdır.", 4, (2, "Şemaya uygun sonuçlardan yalnız birini yazan cevap 2 puan alır.")),
  ("Gövdeden kopmuş bir dalın yorumlar açısından neyi anlatacağını açıklayınız.", "Kur'an ve sünnete dayanmayan bir görüşü anlatır; dayanağı olmadığı için dinî yorum sayılmaz.", 3, (1, "“Kötü bir yorum” yazıp kaynağa dayanmadığını belirtmeyen cevap 1 puan alır."))]),
8: dict(karar="onar", kurgu="KG1", parts=[
  ("İki grubun Peygamberimizin sözünü nasıl anladığını açıklayınız.", "Yolda kılanlar sözün amacına (acele etmeye), varınca kılanlar sözün kelimelerine öncelik vermiştir.", 4, (2, "Gruplardan yalnız birinin anlayışını açıklayan cevap 2 puan alır.")),
  ("Peygamberimizin iki grubu da kınamamasından çıkan sonucu yazınız.", "Söze uymak için iyi niyetle yapılan farklı yorumlar hoş görülür.", 3, (1, "“İkisini de affetti” gibi yorumlara genellemeyen cevap 1 puan alır.")),
  ("Okulda bir kuralın sözüne ve amacına göre farklı anlaşılabileceğine bir örnek veriniz.", "“Bahçede top oynanmaz.” kuralında biri hafif süngerle oynar, çünkü amacın camları korumak olduğunu düşünür; öteki hiç oynamaz.", 4, (2, "Kuralı yazıp iki anlayıştan yalnız birini gösteren cevap 2 puan alır."))]),
9: dict(karar="yenile", kurgu="KG18", baglam_alani="röportaj metni", neden="T8 ve T35 ile aynı sebep–örnek eşleştirmesi",
  kok="Okul gazetesi, bir ilahiyat öğretim üyesiyle yorum farklılıkları üzerine röportaj yapmıştır. Röportajdan bir bölüm aşağıdadır.",
  parts=[
  ("Öğretim üyesinin sözünü ettiği iki sebebi yazınız.", "Bilgi birikimi (hadisin ulaşmaması) ve zamanın değişmesi (telefonla nikâh gibi yeni durumlar).", 4, (2, "Sebeplerden yalnız birini doğru adlandıran cevap 2 puan alır.")),
  ("“Farklılık dinin eksikliği değildir.” sözünü röportajdaki bir bilgiyle destekleyiniz.", "Âlimlerin hepsi aynı kaynağa başvurmuştur; farklılık kaynağın eksikliğinden değil, ona ulaşma ve anlama farkından doğmuştur.", 3, (1, "Röportajdan bilgi seçip sözle ilişkisini açıklamayan cevap 1 puan alır.")),
  ("Röportaja eklenmek üzere, dilin yoruma etkisini öğretecek bir soru yazınız.", "“Kur'an'daki bir sözcüğün birden çok anlama gelmesi yorumları nasıl etkilemiştir?”", 2, (1, "Yorumla ilgili olup dilden söz etmeyen soru 1 puan alır."))],
  uyaran="belge", gorsel_islev="Öğretim üyesinin sözleri yalnız röportaj görselindedir.",
  g=lambda y: svgyaz(y, C.sohbet([("Muhabir", "Âlimler neden farklı görüş bildirmiş?", "sag"), ("Öğretim üyesi", "Eskiden bir hadisin başka bir şehre ulaşması yıllar alabiliyordu.", "sol"), ("Muhabir", "Bugün her bilgi elimizin altında. Fark kalmadı mı?", "sag"), ("Öğretim üyesi", "Şimdi de telefonla nikâh gibi yeni sorular var. Hepsi aynı kaynağa başvuruyor. Farklılık dinin eksikliği değildir.", "sol")], "Röportaj"))),
10: dict(karar="onar", kurgu="KG5", parts=[
  ("Başlangıçtaki görüş farkının sebebini yazınız.", "Peygamberimizin salgınla ilgili hadisinin herkes tarafından bilinmemesi.", 3, (1, "“Farklı düşünmüşler” yazıp hadisin bilinmediğini belirtmeyen cevap 1 puan alır.")),
  ("Hadis aktarılınca tartışmanın bitmesinin yorumların kaynağı hakkında neyi gösterdiğini açıklayınız.", "Sahabilerin kendi görüşlerini değil, Peygamberimizin sünnetini ölçü aldığını gösterir.", 3, (1, "“Hadis önemlidir” yazıp görüşlerden vazgeçildiğini belirtmeyen cevap 1 puan alır.")),
  ("Abdurrahman b. Avf o gün orada olmasaydı tartışmanın nasıl sürebileceğini yazınız.", "Hadis bilinmediği için sahabiler kendi değerlendirmeleriyle karar verir, görüş farkı sürebilirdi.", 3, (1, "“Tartışma sürerdi” yazıp nedenini belirtmeyen cevap 1 puan alır."))]),
11: dict(karar="onar", kurgu="KG12", parts=[
  ("Resimdeki tohumu, toprağı ve bitkileri yorum farklılıklarıyla ilişkilendiriniz.", "Tohum dinin kaynağını, toprak yaşanılan çevreyi, bitkiler farklı yorumları anlatır.", 6, (2, "Doğru ilişkilendirilen her öge 2 puandır.")),
  ("Bu benzetmenin dilden kaynaklanan yorum farkını anlatmaya yetip yetmediğini gerekçesiyle yazınız.", "Yetmez; benzetmede yalnız çevre (toprak) değişiyor, sözcüklerin farklı anlamlarını gösteren bir öge yok.", 3, (1, "“Yetmez” yazıp eksik ögeyi belirtmeyen cevap 1 puan alır.")),
  ("Yorum farklılıklarını anlatan yeni bir benzetme kurunuz.", "Aynı manzaraya ayrı pencerelerden bakan komşular: manzara kaynak, pencere bakış açısı, anlatılanlar yorumdur.", 3, (1, "Ortak kaynağı ya da farklılığı eksik bırakan benzetme 1 puan alır."))]),
12: dict(karar="onar", kurgu="KG15", parts=[
  ("İki ayetin ortak mesajını yazınız.", "Müslümanlar kardeştir; bölünmeden, ortak kaynakları Kur'an'da birleşmelidir.", 3, (1, "Ayetlerden yalnız birinin mesajını yazan cevap 1 puan alır.")),
  ("“Bölünmeyin” buyruğunun farklı yorum yapmayı yasaklayıp yasaklamadığını gerekçesiyle açıklayınız.", "Yasaklamaz; ayet düşünmeyi değil, görüş farkını düşmanlığa çevirmeyi yasaklar. Kardeşler farklı düşünebilir.", 4, (2, "“Yasaklamaz” yazıp bölünme ile yorum farkını ayırmayan cevap 2 puan alır.")),
  ("Okulunuzda bu mesaja uygun bir davranış örneği yazınız.", "Mescitte farklı uygulamayla namaz kılan arkadaşıyla aynı safta durmak.", 2, (1, "“Saygılı olmak” gibi davranış belirtmeyen cevap 1 puan alır."))]),
13: dict(karar="onar", kurgu="KG8", parts=[
  ("Ece'nin “Bunlar yanlış kılıyor.” sözünü annesinin verdiği bilgiye dayanarak değerlendiriniz.", "Doğru bir yaklaşım değildir; elleri salmak da hadislerin farklı yorumuna dayanır.", 4, (2, "“Yanlış söylemiş” yazıp uygulamanın dayanağını belirtmeyen cevap 2 puan alır.")),
  ("Ece'nin böyle bir durumda izleyebileceği iki adımı sırasıyla yazınız.", "Önce uygulamanın gerekçesini sorup öğrenir, sonra saygı göstererek kendi bildiği gibi kılar.", 4, (2, "Adımlardan yalnız birini yazan cevap 2 puan alır.")),
  ("Ece'nin kendi uygulamasını değiştirmesinin gerekip gerekmediğini açıklayınız.", "Gerekmez; onun uygulaması da bir yoruma dayanır, saygı aynı şeyi yapmak değildir.", 3, (1, "“Gerekmez” yazıp gerekçe göstermeyen cevap 1 puan alır."))]),
14: dict(karar="onar", kurgu="KG10", parts=[
  ("Hangi öğrencinin görüşüne katıldığınızı gerekçesiyle yazınız.", "Deniz'e; yorumlar aynı kaynağa dayanır ve temel esaslarda değil ayrıntılarda farklılaşır.", 4, (2, "“Deniz” yazıp gerekçe göstermeyen cevap 2 puan alır.")),
  ("Kerem'in sözünü çürüten, yorum farkı bulunmayan iki temel esas yazınız.", "Allah'ın birliği, ahirete iman, namazın farz oluşu, Kur'an'ın Allah'ın sözü oluşu (ikisi yeterli).", 4, (2, "Doğru yazılan her esas 2 puandır.")),
  ("Kerem'e, onu kırmadan söylenebilecek bir cümle yazınız.", "“Farklı yorumlar kafanı karıştırmış olabilir; ama hepsinin birleştiği esaslara bakınca ortak doğruyu görebiliriz.”", 2, (1, "Yalnız “Yanılıyorsun” anlamı taşıyan cümle 1 puan alır."))]),
15: dict(karar="onar", kurgu="KG8", parts=[
  ("Panoya, biri kaynak birliğini, biri yorum farkının bir sebebini, biri saygıyı anlatan üç madde yazınız.", "“Kaynağımız Kur'an ve sünnettir.” “Bir sözcüğün birden çok anlamı yorumları etkiler.” “Farklı yorumu benimseyene saygı gösteririz.”", 6, (2, "İstenen konuya uyan her madde 2 puandır.")),
  ("Panoya konulacak bir resim önerip neden uygun olduğunu açıklayınız.", "Tek pınardan çıkan üç dere; kaynağın bir, yorumların çok olduğunu gösterir.", 3, (1, "Resmi yazıp konuyla ilişkisini açıklamayan cevap 1 puan alır.")),
  ("Bir arkadaşınızın “En doğru yorumu oylayalım.” önerisinin panoya uyup uymadığını gerekçesiyle yazınız.", "Uymaz; yorumun değeri oy sayısıyla değil dayandığı delille ölçülür, oylama arkadaşları karşı karşıya getirebilir.", 3, (1, "“Uymaz” yazıp gerekçe göstermeyen cevap 1 puan alır."))]),
}
