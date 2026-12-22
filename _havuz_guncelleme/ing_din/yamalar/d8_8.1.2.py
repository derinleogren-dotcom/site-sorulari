# Din 8 · 8.1.2 · yama
# ---- bu yamanın yerel çizim yardımcıları (yalnız C.svg, C.t, C.sar, C.kutu üzerine kurulu) ----
import math as _m
def on(c=None, **k): return dict(karar="onar", **({"celdiriciler": c} if c else {}), **k)
def _n(w, fs=12): return max(6, int(w / (fs * .54)))
def _yaz(x, y, s, w, fs=12, anc="middle", b=False, c=C.MET, ar=1.25):
    L = C.sar(s, _n(w, fs)); return "".join(C.t(x, y + i * fs * ar, l, fs, anc, b, c) for i, l in enumerate(L)), len(L) * fs * ar
def tb(y, baslik, kol, sat, gen, renk=C.ANA, fs=12):
    """tablo: gen = sütun genişlik oranları"""
    W = 420; top = sum(gen); ws = [(W - 12) * g / top for g in gen]; o = ""; yy = 6
    if baslik: o += C.t(W / 2, 20, baslik, 13.5, b=True, c=C.KOYU); yy = 30
    for r, s in enumerate(([kol] if kol else []) + sat):
        bas = kol and r == 0; h = max(len(C.sar(x, _n(w - 10, fs))) for x, w in zip(s, ws)) * fs * 1.25 + 13; x = 6
        for x_, w in zip(s, ws):
            o += f'<rect x="{x:.1f}" y="{yy:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{renk if bas else ("#fff" if r % 2 else "#eef6f6")}" stroke="#8fa5ad" stroke-width="1"/>'
            n = len(C.sar(x_, _n(w - 10, fs))); o += _yaz(x + w / 2, yy + h / 2 - (n - 1) * fs * .625 + fs * .36, x_, w - 10, fs, b=bool(bas), c="#fff" if bas else C.MET)[0]; x += w
        yy += h
    svgyaz(y, C.svg(W, yy + 6, o))
def zaman(y, baslik, ol, bugun=None):
    """zaman çizelgesi: ol = [(tarih, metin)]; bugun = kaçıncı aralıkta kesik çizgi"""
    W = 420; n = len(ol); g = (W - 12) / n; h = max(len(C.sar(m, _n(g - 14, 11.5))) for _, m in ol) * 14.5 + 14
    o = C.t(W / 2, 18, baslik, 13, b=True, c=C.KOYU) + f'<path d="M8 62H{W - 10}" stroke="{C.KOYU}" stroke-width="3" marker-end="url(#a)"/>'
    for i, (a, m) in enumerate(ol):
        cx = 6 + g * (i + .5); o += f'<circle cx="{cx:.1f}" cy="62" r="7" fill="#fff" stroke="{C.KIR}" stroke-width="3"/>' + C.t(cx, 46, a, 12.5, b=True, c=C.KIR)
        o += f'<path d="M{cx:.1f} 70V84" stroke="{C.MET}" stroke-width="1.2"/><rect x="{cx - g / 2 + 4:.1f}" y="84" width="{g - 8:.1f}" height="{h:.1f}" rx="6" fill="#fffdf6" stroke="#b9a77c"/>' + _yaz(cx, 101, m, g - 14, 11.5)[0]
    svgyaz(y, C.svg(W, 92 + h, o))
def defter(y, baslik, sat, fs=12.5):
    """çizgili defter sayfası; sat = satır listesi"""
    W = 420; L = []
    for s in sat: L += C.sar(s, _n(W - 78, fs)) + [None]
    H = 52 + sum(19 if l else 7 for l in L) + 8
    o = f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" fill="#fffef8" stroke="#8b8b7a" stroke-width="1.4"/><path d="M46 4V{H - 4}" stroke="#d98a8a" stroke-width="1.3"/>' + "".join(f'<circle cx="24" cy="{v}" r="5" fill="#dcdcd2" stroke="#8b8b7a"/>' for v in range(24, int(H) - 12, 38))
    o += C.t(56, 30, baslik, 13.5, "start", True, C.KOYU); yy = 54
    for l in L:
        if l: o += f'<path d="M50 {yy + 5}H{W - 14}" stroke="#cfdbe6" stroke-width=".9"/>' + C.t(56, yy, l, fs, "start"); yy += 19
        else: yy += 7
    svgyaz(y, C.svg(W, H, o))
def icice(y, ad):
    """iç içe üç daire, dıştan içe ad[0..2]"""
    o = ""
    for i, (r, f) in enumerate(((112, "#e4f4f4"), (78, "#fdf3dc"), (42, "#fbece8"))):
        o += f'<circle cx="210" cy="{236 - r}" r="{r}" fill="{f}" stroke="{C.KOYU}" stroke-width="1.8"/>' + C.t(210, 236 - 2 * r + (22 if i < 2 else 48), ad[i], 14, b=True, c=C.KOYU)
    svgyaz(y, C.svg(420, 246, o))
def halka(y, n):
    """ağaç kesiti: n yıllık halka"""
    o = '<ellipse cx="210" cy="126" rx="122" ry="118" fill="#7a5230" stroke="#4d3118" stroke-width="2"/>'; R = 112; d = R / (n + .6)
    for i in range(n): r = R - i * d; o += f'<circle cx="210" cy="126" r="{r:.1f}" fill="{"#f0d9ae" if i % 2 else "#e7c98f"}" stroke="#6b4420" stroke-width="1.7"/>'
    o += '<circle cx="210" cy="126" r="2.5" fill="#6b4420"/>'; svgyaz(y, C.svg(420, 252, o))
def levha(y, lv, cols=2):
    """ahşap uyarı levhaları [(no, metin)]"""
    W = 420; cw = 200; h = max(len(C.sar(m, _n(cw - 22))) for _, m in lv) * 15 + 34; o = ""
    for i, (a, m) in enumerate(lv):
        x = 6 + (i % cols) * 208; yy = 6 + (i // cols) * (h + 34)
        o += f'<rect x="{x + 94}" y="{yy + h}" width="12" height="24" fill="#8a6239"/><rect x="{x}" y="{yy}" width="{cw}" height="{h}" rx="5" fill="#f3e2c3" stroke="#8a6239" stroke-width="2.5"/>' + C.t(x + cw / 2, yy + 19, a, 13, b=True, c="#6b4420") + _yaz(x + cw / 2, yy + 37, m, cw - 22)[0]
    svgyaz(y, C.svg(W, 6 + _m.ceil(len(lv) / cols) * (h + 34), o))
def venn(y, a, b, sa, ort, sb, W=420):
    """iki küme: başlıklar ve üç bölge metinleri (liste)"""
    o = f'<ellipse cx="148" cy="130" rx="138" ry="98" fill="#5aa9c9" fill-opacity=".22" stroke="{C.KOYU}" stroke-width="1.8"/><ellipse cx="272" cy="130" rx="138" ry="98" fill="#e8a33d" fill-opacity=".22" stroke="{C.KOYU}" stroke-width="1.8"/>' + C.t(110, 20, a, 13, b=True, c=C.KOYU) + C.t(310, 20, b, 13, b=True, c=C.KOYU)
    for cx, L, w in ((72, sa, 112), (210, ort, 118), (348, sb, 112)):
        P = [C.sar(s, _n(w, 11.5)) for s in L]; hh = sum(len(p) * 14 + 7 for p in P) - 7; yy = 134 - hh / 2 + 8
        for p in P:
            for l in p: o += C.t(cx, yy, l, 11.5); yy += 14
            yy += 7
    svgyaz(y, C.svg(W, 236, o))
def gazete(y, ad, baslik, metin):
    W = 420; B1 = C.sar(baslik, 40); M = []
    for m in metin: M += C.sar(m, 62)
    H = 58 + len(B1) * 20 + len(M) * 16 + 14
    o = f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" fill="#f8f7f2" stroke="#55534a" stroke-width="1.5"/>' + C.t(W / 2, 25, ad, 13, b=True, c="#55534a") + f'<path d="M14 33H{W - 14}M14 36H{W - 14}" stroke="#55534a" stroke-width="1"/>'; yy = 58
    for l in B1: o += C.t(W / 2, yy, l, 16, b=True); yy += 20
    yy += 2
    for l in M: o += C.t(18, yy, l, 12, "start"); yy += 16
    svgyaz(y, C.svg(W, H, o))
def yatay(y, baslik, d, birim="", mx=None):
    """yatay çubuk grafik [(ad, değer)]"""
    W = 420; mx = mx or max(v for _, v in d); o = C.t(W / 2, 18, baslik, 13, b=True, c=C.KOYU); yy = 32
    for i, (a, v) in enumerate(d):
        L = C.sar(a, 22); o += "".join(C.t(146, yy + 16 - (len(L) - 1) * 7 + k * 14, l, 12, "end") for k, l in enumerate(L))
        w = 214 * v / mx; o += f'<rect x="154" y="{yy}" width="{w:.1f}" height="24" fill="{C.PAL[i % 6]}" stroke="{C.KOYU}" stroke-width=".8"/>' + C.t(160 + w, yy + 17, f"{C.num(v)}{birim}", 12.5, "start", True); yy += 36
    o += f'<path d="M154 26V{yy - 4}" stroke="{C.MET}" stroke-width="1.4"/>'; svgyaz(y, C.svg(W, yy + 4, o))
def dongu(y, ad, bas=""):
    """dört kutulu döngü"""
    P = [(210, 34), (330, 116), (210, 198), (90, 116)]; o = C.t(210, 122, bas, 13, b=True, c=C.KOYU)
    for (cx, cy), s in zip(P, ad): o += C.kutu(cx - 78, cy - 26, 156, 52, s, 12, C.KIRA if s == "?" else C.ACIK, C.KIR if s == "?" else C.ANA, s == "?")
    o += "".join(C.ok(*k) for k in ((290, 42, 326, 86), (326, 144, 292, 190), (130, 190, 94, 144), (94, 86, 128, 42))); svgyaz(y, C.svg(420, 232, o))
# ---- soru verisi ----
def kararsema(y):
    S = ["Akıl sağlığı yerinde ve ergenlik çağına girmiş mi?", "Yapması gerekeni biliyor muydu?", "Kendi isteğiyle mi davrandı?"]; o = ""
    for i, s in enumerate(S):
        yy = 6 + i * 66; o += C.kutu(10, yy, 250, 44, s, 12.5) + C.ok(260, yy + 22, 330, yy + 22) + C.t(294, yy + 16, "Hayır", 12, b=True, c=C.KIR) + C.kutu(334, yy + 4, 74, 36, str(i + 1), 15, C.KIRA, C.KIR, True, C.KIR)
        o += C.ok(135, yy + 44, 135, yy + 65) + C.t(162, yy + 60, "Evet", 12, b=True, c=C.ANA)
    svgyaz(y, C.svg(420, 252, o + C.kutu(98, 206, 74, 36, "4", 15, C.KIRA, C.KIR, True, C.KIR)))
BT = [10, 21, 22, 28, 40, 49]
BO = []
T = {
3: on(dict(A="Seçemediğimiz durumlarla seçtiklerimizi tam tersine yerleştirir.", C="II ve IV'ü bulur, doğulan aileyi de insanın seçimi sanır.", D="II ve IV'ü bulur, göz renginin doğuştan geldiğini gözden kaçırır.")),
4: on(dict(A="Ayetteki 'dileyen' sözünü atlayıp insanın zorlandığını düşünür.", C="İnancı kişinin tercihine değil çevresine bağlar; ayet seçimi insana verir.", D="İradeyi günlük işlerle sınırlar; ayet doğrudan inanma ve inkârdan söz eder.")),
5: on(dict(A="Allah'ın bilmesini insanı zorlamak olarak anlar, Ece'nin itirazını okumaz.", B="Baran'ın 'seçimimizin önemi yok' sözünü kader inancının gereği sanır.", C="Birbirine karşıt görüşleri aynı anda doğru kabul eder."),
  veri="Deniz ve Baran kaderi çalışmamaya gerekçe yapıyor; Ece, Allah'ın bilmesinin zorlamadığını ve seçimin insana ait olduğunu söylüyor."),
6: on(dict(A="Uyuyan, çocuk ve akıl hastası arasında aile bağı kurar; hadiste böyle bir bilgi yoktur.", B="Sorumluluğu akla ve bilince değil maddi duruma bağlar.", D="Kalemin kaldırılmasını ibadetleri tamamlamanın ödülü sanır.")),
7: on(dict(A="Ekran süresinin çarşambadan sonra 60 dakikanın altına indiğini okuyamaz.", B="İki sütunun rengini karıştırır; artan ders, azalan ekran süresidir.", C="Grafiği doğru okur ama sonucu ayetteki çalışmaya değil şansa bağlar.")),
9: on(dict(B="Örnekteki öğrencinin çalışmadığı için başarısız olduğunu, yani sorumlu olduğunu göremez.", C="Öğretmenin bilmesinin başarısızlığın nedeni olmadığı cümlesini atlar.", D="Metnin son cümlesindeki 'kıyaslanamaz' uyarısını okumaz.")),
11: on(dict(A="Seçim yapmayı ömürle, ayırt etmeyi tevekkülle karıştırır.", B="İki boşluğun işini ayırmaz; ayırt etmeyi iradeye, seçmeyi ecele verir.", C="Aklı ikinci boşluğa yazar; akıl seçmeyi değil ayırt etmeyi sağlar.")),
12: on(dict(A="Allah'ın bilmesini zorlama sayıp I'e D der.", B="I'e Y, II'ye D der; ağaçta III. yargının dalını izlerken yukarıdaki çıkışa döner.", D="I ve II'yi doğru değerlendirir, göz renginden sorumlu olunduğunu düşünüp III'e Y der.")),
13: on(dict(A="Grafikteki %62'yi okur, ayetteki 'kendi lehinedir' ifadesinin III'ü desteklediğini görmez.", B="%12'lik şans diliminin ayetin mesajına ters düştüğünü fark etmez.", D="I ve III'ü doğrular, II'deki şans anlayışını ayetle karşılaştırmaz.")),
16: on(dict(A="I'i bulur, çöp bırakanların bunu isteyerek yaptığını değerlendirmez.", B="Kaderi, isteyerek yapılan yanlışın bahanesi olarak kabul eder.", D="II'yi doğrular ama III'ün II ile çeliştiğini fark etmez."),
  istem="Two panels side by side separated by a thin vertical line, showing exactly the same corner of a city park from the same viewpoint. Both panels: one wooden bench on the left, one green litter bin beside it, a curved path, three trees and low houses far behind. Left panel: clean grass in morning light. Right panel: evening light, the same litter bin is empty, and on the grass lie two crushed drink cans, one plastic bottle, one pizza box, one torn plastic bag and paper napkins. No people, no animals. Leave an empty white strip under each panel. No writing on any object."),
18: on(dict(B="Ayetteki 'iyilik ve kötülük kabiliyeti' ifadesinin yalnız ilk yarısını okur.", C="'Kendini arıtan' ifadesindeki kişisel çabayı görmez.", D="Kaderi sorumluluğun karşısına koyar; ayet kazananı ve kaybedeni kişinin davranışına bağlar.")),
19: on(dict(A="Yanlış bir iş yapan herkesi sorumlu sayar, sorumluluğun şartlarına bakmaz.", C="Ali'yi doğru değerlendirir, uyuyan kişinin iradesinin bulunmadığını atlar.", D="Yaşı büyük olanı sorumlu, öğrenciyi çocuk sayar; 14 yaşında bilerek yapılan davranışı atlar.")),
23: on(dict(A="Elif'in kararını kendisinin vermesini kaderle çelişir sanır.", B="Yanlış bir seçimin isteyerek yapılamayacağını düşünür.", D="Yalnız Can'ın sonuçla karşılaşacağını sanır; her seçimin bir sonucu vardır."),
  veri="1, 2 ve 4. cümleler seçimi ve sonucunu insana bağlıyor. 3. cümle, Allah'ın önceden bilmesini zorunluluk nedeni sayıyor."),
24: on(dict(A="Annenin 'yapabileceğin şeyler vardı' sözünün tam tersini seçer.", B="Annenin 'sadece' sözünü atlar; anne tek sebepten söz etmiyor.", C="Önlemi kazayı kesin engelleyen bir güvence sanır.")),
25: on(dict(A="II'de ayetteki 'kendi aleyhinedir' ifadesini 'başkalarının aleyhine' diye okur.", C="Teraziyi karşılığın simgesi olarak yorumlayamaz; IV'te kaderi hesabı kaldıran bir gerekçe sayar.", D="Ayetin asıl mesajı olan III'ü yanlış sayar.")),
26: on(dict(A="Yön tabelası yerine kitabı seçimin simgesi sanır; kitap bilgiyi gösterir.", B="Ampulü yaşın simgesi sayar; ampul düşünceyi, yani aklı gösterir.", D="Doğru iki kartı bulur ama soruda istenen sırayı ters yazar.")),
27: on(dict(A="Tablodaki davranış satırını okur, asıl farkın seçenek satırında olduğunu görmez.", B="Sorumluluğu canlının büyüklüğüne ve ömrüne bağlar; tabloda bu bilgi yoktur.", C="İşin zorluğunu ölçüt sayar; petek örmek de kolay bir iş değildir.")),
29: on(**sec("A", "Çalışma süresi arttıkça puanlar genel olarak arttığı için veriler Selin'in düşüncesini destekler.", [
    ("Puanlar çalışma süresinden bağımsız olarak değiştiği için veriler Selin'in düşüncesini çürütür.", "Yalnız M'den N'ye geçerken görülen küçük düşüşe bakıp genel artışı görmez."),
    ("En çok çalışan öğrenci en düşük puanı aldığı için veriler çalışmanın yararsız olduğunu gösterir.", "P satırını yanlış okur; 11 saat çalışan P en yüksek puanı almıştır."),
    ("Puanlar çalışmadan önce belirlenmiş olduğu için veriler çabanın sonucu etkilemediğini gösterir.", "Tablodaki verinin yerine kaderle ilgili yanlış anlayışını koyar.")])),
30: on(dict(A="Boşluğu son taşlarla karıştırır; ayakta kalan taşlar sonuçtur.", B="Boşluğu itilen ilk taşla karıştırır; ilk taş oyun oynama kararıdır.", C="Devrilen taşlardan birini boşluk sanır ve insanın gidişi değiştiremeyeceğini düşünür.")),
31: on(dict(B="Öğretmenin fideleri emanet ettiği bilgisini kullanmaz.", C="Barış'ın sulamayı unuttuğunu okur, bunu solmanın nedenleri arasında saymaz.", D="Düzenli sulamanın bilinçli bir karar olduğunu fark etmez.")),
32: on(dict(A="I'i bulur, tablodaki 450 ağacın izinsiz ve isteyerek kesildiğini değerlendirmez.", B="II'yi bulur, güney yamacındaki selin köylüleri de etkilediğini atlar.", D="Yağışın iki yamaçta eşit olduğunu görür ama yağmuru insan iradesine bağlı sayar.")),
33: on(dict(A="Kuralları koyanı da oyuncu sanır; ikinci boşluk sınırsız iradeyi anlatır.", B="Kavramların kime ait olduğunu bilir, boşlukların sırasını ters okur.", D="İnsanın sınırlı seçme gücünü de her şeyi kapsayan irade sayar.")),
37: on(dict(B="Ayetin ikinci cümlesindeki 'kendi lehine, kendi aleyhine' ifadesini okumaz.", C="'Gücünün yeteceğinden başkasını yüklemez' ifadesinin anlamını kaçırır.", D="Olumsuz kökü atlayıp ayetten çıkan doğru bir yargıyı işaretler.")),
38: on(dict(A="Allah'ın bilmesiyle insanın seçmesini çelişkili sanır.", C="Doğuştan gelen özelliklerden de sorumlu olunduğunu düşünür.", D="Kaderin kötü davranış için gerekçe olabileceğini kabul eder.")),
39: on(dict(B="Allah'ın ilminin özelliğini insanın ilmine de verir.", C="Bilginin öğrenilerek arttığını atlar, doğuştan geldiğini sanır.", D="İlim kavramını, yasaları koyan kudretle karıştırır.")),
42: on(dict(A="Doğukan'ın arkadaşlarına konuşmasından yardım beklediği sonucunu çıkarır.", B="'Allah biliyordu' sözünü, Doğukan'ın da geleceği bildiği biçiminde yorumlar.", C="Projeyi son güne bırakmasını ödevi gereksiz görmesine bağlar; metinde bu yoktur.")),
43: on(dict(A="Cümlenin doğru olan ilk yarısını bozar; insan seçimlerinden sorumludur.", B="Cüzi ve külli irade kavramlarını karıştırır; doğru olan terimi değiştirir.", D="İki durumdaki sorumluluğu aynı sayan yanlışı fark etmez."),
  veri="Cümlenin ilk yarısı doğrudur: insan seçimlerinden sorumludur. İkinci yarısı irade dışı olayları da aynı kapsama alıyor."),
44: on(dict(A="Şemadaki 'Herkes böyle yapıyor' sözünü doğruluk ölçüsü sayar.", C="Kararı doğru verir ama sorumluluğu yalnız kendine gelen zararla sınırlar.", D="Teklifi kabul edenin de seçim yaptığını, bu yüzden sorumlu olduğunu atlar.")),
45: on(dict(B="Depremi engelleyememekle zararını azaltamamayı aynı şey sayar.", C="Melis'in binadan söz ettiğini görmez, depremi insan iradesine bağlar.", D="Aynı konudan söz etmeyi aynı görüşte olmak sanır.")),
48: on(dict(A="Baskı altında yaptırılan işte iradenin bulunmadığını fark etmez.", B="Hayvanların akıl sahibi olmadığı için sorumlu tutulmadığını bilmez.", C="Dinî bilgiye ulaşmanın sorumluluk şartı olduğunu atlar.")),
50: on(dict(B="Allah'ın bilmesini, sonucun hesabını kaldıran bir gerekçe sayar.", C="İnsanın kendi seçtiği her şeyi doğru kabul eder; seçim yanlış da olabilir.", D="Davranışın toplum içinde yapılmasını sorumluluğun başkasına geçmesi sanır.")),
1: dict(karar="yenile", kurgu="KG18", baglam_alani="sebze bahçesi günlüğü", neden="39 ile aynı '?' kutulu kavram şeması",
  kok="Emine, iradenin sınırlarını anlatacağı konuşma için bahçe günlüğünden örnek arıyor. Cüzi iradenin sınırlı olduğunu, yani insanın her şeyi belirleyemediğini gösteren cümleyi okuyacak.\n\n**Emine'nin okuması gereken cümle aşağıdakilerden hangisidir?**",
  **sec("B", "2. cümle", [("1. cümle", "Cüzi iradenin var olduğunu gösteren karar cümlesini, sınırlı olduğunun kanıtı sanır."), ("3. cümle", "Olaydan sonra yapılan seçimi okur; burada insan yine iradesini kullanıyor."), ("4. cümle", "Paylaşmanın bir seçim olduğunu fark etmez, iradenin dışında sayar.")]),
  ilke="Cüzi irade, insana verilen sınırlı seçme gücüdür. Sınırını, insanın belirleyemediği olaylar gösterir.", veri="Domates ekmek, fideleri bağlamak ve ürünü paylaşmak Emine'nin seçimidir. Dolunun yağması onun seçimi değildir.", sonuc="İradenin sınırını gösteren cümle 2. cümledir.",
  uyaran="belge", gorsel_islev="Cümleler yalnız günlük sayfasındadır.",
  g=lambda y: defter(y, "Bahçe günlüğüm", ["(1) Bu yıl biber yerine domates ekmeye karar verdim.", "(2) Haziranda yağan dolu, fidelerimin yarısını kırdı.", "(3) Kalan fideleri çubuklara bağlayıp korudum.", "(4) Topladığım domateslerin bir kısmını komşulara dağıttım."])),
2: dict(karar="yenile", kurgu="KG10", baglam_alani="sınıf tartışmasında karşı örnek", neden="8 ve 44 ile aynı yol ayrımı şeması; cevap metinde hazır", gorsel=None, uyaran="metin",
  kok="Bir tartışmada Kerem, “Bir şeyi önceden bilen, o şeyin olmasına da sebep olur.” dedi. Öğretmeni, bu genellemenin yanlış olduğunu tek bir örnekle göstermek istedi.\n\n**Öğretmenin seçmesi gereken örnek aşağıdakilerden hangisidir?**",
  **sec("D", "Gökbilimcinin Güneş tutulmasının saatini bir yıl önceden bilmesi", [
    ("Antrenörün maçta kimin oynayacağını bir gün önceden bilmesi", "Takımı antrenörün kendisinin kurduğunu, yani sebep olduğunu görmez."),
    ("Yazılımcının robotun hangi yöne döneceğini önceden bilmesi", "Robotu yönlendiren komutu yazılımcının verdiğini fark etmez."),
    ("Öğretmenin sınavda hangi soruların çıkacağını önceden bilmesi", "Soruları hazırlayanın öğretmen olduğunu gözden kaçırır.")]),
  ilke="Bilmek, zorlamak ya da sebep olmak değildir. Genellemeyi çürütmek için bilenin olaya sebep olmadığı bir örnek gerekir.", veri="Antrenör, yazılımcı ve öğretmen bildikleri şeyi kendileri belirliyor. Gökbilimci tutulmayı bilir ama onu oluşturmaz.", sonuc="Karşı örnek gökbilimcidir; örnek, Allah'ın ilminin insanı zorlamadığını anlamaya yardımcı olur."),
8: dict(karar="yenile", kurgu="KG9", baglam_alani="kütüphanede yırtılan sayfa", neden="2 ve 44 ile aynı yol ayrımı; cevap metinde yazıyor", gorsel=None, uyaran="metin",
  kok="Okul kütüphanesinde, Berk'in masasındaki kitabın bir sayfası yırtılmış bulundu. Kütüphane görevlisi, Berk'in bu olaydan sorumlu tutulup tutulmayacağına karar vermek istiyor.\n\n**Görevlinin karar vermesi için öncelikle öğrenmesi gereken bilgi aşağıdakilerden hangisidir?**",
  **sec("A", "Sayfayı kimin, bilerek ve isteyerek mi yırttığı", [
    ("Yırtılan sayfayı onarmanın ne kadara mal olacağı", "Zararın büyüklüğünü sorumluluğun ölçüsü sayar; ücret ancak sonra gerekir."),
    ("Sayfanın yırtıldığı sırada olayı kaç kişinin gördüğü", "Sorumluluğu, davranışın görülmesine bağlar; görülmese de sorumluluk vardır."),
    ("Berk'in o dönemde kütüphaneden kaç kitap aldığı", "Kişinin iyi bir okur olmasını, bu olaydaki sorumluluğunu belirleyen bilgi sanır.")]),
  ilke="İnsan, bilerek ve kendi iradesiyle yaptığı davranıştan sorumludur.", veri="Kitabın Berk'in masasında olması onu Berk'in yırttığını göstermez; sayfa kazayla ya da başkası tarafından da yırtılmış olabilir.", sonuc="Gerekli bilgi, davranışı yapan kişi ile iradesidir."),
14: dict(karar="yenile", kurgu="KG2", baglam_alani="karışan çanta", neden="48 ile aynı D/Y kartı; tanım yoklaması",
  kok="Naz'ın bir akşam yaşadıkları zaman çizelgesinde gösterilmiştir.\n\n**Naz'ın bilerek ve isteyerek yaptığı, bu yüzden sorumlu tutulacağı yanlış davranış aşağıdakilerden hangisidir?**",
  **sec("A", "Çantayı sahibine ulaştırmayıp dolaba saklaması", [
    ("Otobüsten başkasına ait bir çantayla inmesi", "Sonuca bakar; Naz o anda çantayı kendisinin sanıyordu, bilgisi yoktu."),
    ("Evde, çantanın içindeki kimliği okuması", "Kimliği okumak yanlış değildir; çantanın sahibini öğrenmesini sağlar."),
    ("Çantanın kendi çantasına çok benzemesi", "Naz'ın davranışı olmayan, iradesi dışındaki bir durumu seçer.")]),
  ilke="Sorumluluk bilgi ve iradeyle başlar: Kişi yaptığının ne olduğunu bilmeli ve onu kendi isteğiyle yapmalıdır.", veri="17.40'ta Naz yanıldığını bilmiyor. 18.10'da gerçeği öğreniyor. 18.15'te bile bile çantayı saklıyor.", sonuc="Sorumlu tutulacağı yanlış davranış çantayı saklamasıdır.",
  uyaran="zaman çizelgesi", gorsel_islev="Naz'ın neyi ne zaman bildiği yalnız çizelgededir.",
  g=lambda y: zaman(y, "NAZ'IN AKŞAMI", [("17.40", "Otobüsten, kendisininkine çok benzeyen bir çantayı alıp iner."), ("18.10", "Evde içindeki kimliği okur, çantanın Sude'nin olduğunu anlar."), ("18.15", "Kimseye haber vermez, çantayı dolabına saklar.")])),
15: dict(karar="yenile", kurgu="KG18", baglam_alani="pano yazısı için ayet seçimi", neden="23 ve 43 ile aynı 'hatalı cümleyi bul' işi ve aynı yanlış", belge=None,
  kok="Oya, panoya “Yolu göstermek başkadır, yolda zorla yürütmek başkadır.” cümlesini yazdı. Bu cümlenin altına, Allah'ın insana doğruyu bildirdiğini ama seçimi insana bıraktığını anlatan bir ayet ekleyecek.\n\n**Oya'nın seçmesi gereken ayet aşağıdakilerden hangisidir?**",
  **sec("C", AYET.INSAN3, [
    (AYET.HUD6, "Allah'ın canlılara rızık verdiğini anlatan ayeti seçer; burada insanın seçimi yoktur."),
    (AYET.RAHMAN5, "Evrendeki düzeni anlatan ayetle insanın iradesini anlatan ayeti karıştırır."),
    (AYET.ANKEBUT57, "İnsanın seçemediği bir gerçeği, ölümü anlatan ayeti seçer.")]),
  ilke="Allah insana doğru yolu bildirmiş, inanıp inanmama ve şükredip etmeme konusunda onu serbest bırakmıştır.", veri="İnsan suresi 3. ayette 'yol gösterdik' yolu bildirmeyi, 'kimi şükreder, kimi de nankörlük' insanların farklı seçimler yaptığını anlatır.", sonuc="Pano cümlesiyle örtüşen ayet C'dedir."),
17: dict(karar="yenile", kurgu="KG5", baglam_alani="laboratuvarı su basması", neden="50 ile aynı düşünme-seçme-sonuç zinciri", gorsel=None, uyaran="metin",
  kok="Serkan, laboratuvardaki “Çıkarken musluğu kapatınız.” uyarısını okuduğu hâlde musluğu bile bile açık bıraktı. Gece laboratuvarı su bastı.\n\n**Olayda hangi koşul değişseydi Serkan su baskınından sorumlu tutulmazdı?**",
  **sec("B", "Su, Serkan musluğu kapatıp çıktıktan sonra patlayan bir borudan aksaydı", [
    ("Musluğu açık bıraktığını laboratuvardaki arkadaşlarından kimse görmeseydi", "Sorumluluğu başkalarının görmesine bağlar; davranış yine Serkan'ındır."),
    ("Su baskınında laboratuvardaki aletler zarar görmeseydi", "Zararın az olmasını sorumluluğun kalkması sanır; isteyerek yapılan davranış aynıdır."),
    ("Serkan, laboratuvardaki deneylerde sınıfın en başarılı öğrencisi olsaydı", "Kişinin başarısını, yaptığı yanlışın hesabını silen bir neden sayar.")]),
  ilke="İnsan, kendi iradesiyle yaptığı davranışın sonucundan sorumludur; iradesi dışındaki olaydan sorumlu değildir.", veri="Kimsenin görmemesi, zararın az olması ya da Serkan'ın başarısı davranışın isteyerek yapıldığı gerçeğini değiştirmez. Borunun patlaması ise onun iradesi dışındadır.", sonuc="Serkan'ı sorumluluktan çıkaran tek koşul B'dir."),
20: dict(karar="yenile", kurgu="KG8", baglam_alani="izci kampı görev dağılımı", neden="25 ile aynı iyilik-kötülük terazisi",
  kok="İzci lideri, görevleri “Allah, hiçbir kimseye gücünün yeteceğinden başkasını yüklemez.” (Bakara suresi, 286. ayet) ifadesini örnek alarak dağıtmak istiyor. Üç izciye birer görev verilecek; dördüncü görevi lider kendisi yapacak.\n\n**İzcilerin durumlarına ve görevlerin gereklerine uygun dağılım aşağıdakilerden hangisidir?**",
  **sec("D", "Can: yemek listesi · Ela: çadır kurma · Mert: su taşıma", [
    ("Can: çadır kurma · Ela: yemek listesi · Mert: su taşıma", "Çadır kurmanın iki eli gerektirdiğini, Can'ın kolunun alçıda olduğunu birlikte düşünmez."),
    ("Can: yemek listesi · Ela: gece nöbeti · Mert: su taşıma", "Ela'nın ilacı nedeniyle 21.30'da uyuduğunu nöbet saatiyle karşılaştırmaz."),
    ("Can: su taşıma · Ela: çadır kurma · Mert: gece nöbeti", "Ela ve Mert'i uygun yerleştirir, tek eliyle bidon taşıyamayacak Can'ı atlar.")]),
  ilke="Sorumluluk, kişinin gücü ve imkânı ölçüsündedir.", veri="Can sol elini kullanamıyor: çadır ve su olmaz, sağ eliyle yazabilir. Ela 21.30'da uyuyor: gece nöbeti olmaz. Mert'in engeli yok.", sonuc="Can listeyi yazar, Ela çadırı kurar, Mert suyu taşır.",
  uyaran="tablo", gorsel_islev="İzcilerin durumu ve görevlerin gerekleri yalnız tablodadır.",
  g=lambda y: svgyaz(y, C.kartlar([("İZCİLER", "Can: Sol kolu alçıda, yazıyı sağ eliyle yazıyor.\nEla: İlacı nedeniyle 21.30'da uyuyor.\nMert: Bir engeli yok."), ("GÖREVLER", "Çadır kurma: iki el gerekir.\nGece nöbeti: 22.00-24.00\nSu taşıma: iki kulplu ağır bidon\nYemek listesi: yazı yazmak\n")]))),
34: dict(karar="yenile", kurgu="KG17", baglam_alani="lokantada alerji uyarısı", neden="yalnız yüzde hesabı; öğrenme çıktısını ölçmüyor",
  kok="Fındık alerjisi olan bir müşteri, garsona fındıksız tatlı istediğini söyledi; buna rağmen tatlıyı yiyince rahatsızlandı. Lokanta sahibi, o akşamın kayıtlarını inceledi.\n\n**Kayıtlara göre bu olaydan öncelikle sorumlu tutulacak kişi ve gerekçesi aşağıdakilerin hangisinde verilmiştir?**",
  **sec("B", "Aşçı; çünkü uyarıyı okuduğu hâlde tatlıya fındık katmıştır.", [
    ("Garson; çünkü tatlıyı müşteriye götüren son kişi odur.", "Zincirin son halkasını sorumlu sayar; garson uyarıyı iletmiş, fındığı bilmiyordu."),
    ("Müşteri; çünkü alerjisini garsona söylememiştir.", "Müşterinin 19.05'te uyarı yaptığını kayıttan okumaz."),
    ("Garson; çünkü uyarıyı mutfağa bildirmemiştir.", "Mutfak fişinde uyarının yazılı olduğunu gözden kaçırır.")]),
  ilke="Sorumluluk bilgi ve iradeyle ilişkilidir; sonucunu bilerek davranan kişi sorumludur.", veri="Müşteri uyarmış, garson fişe yazmış, aşçı fişi okuyup imzalamış ve yine de fındık eklemiştir. Garson servis sırasında fındığı bilmiyor.", sonuc="Bilgisi olduğu hâlde bu işi yapan aşçı sorumludur.",
  uyaran="tablo", gorsel_islev="Kimin neyi bildiği yalnız kayıtlardan anlaşılır.",
  g=lambda y: tb(y, "Akşam kayıtları", ["Saat", "Kayıt"], [["19.05", "Müşteri, fındık alerjisi olduğunu garsona söyledi."], ["19.08", "Garson mutfak fişine “FINDIKSIZ” yazdı."], ["19.10", "Aşçı fişi okuyup imzaladı."], ["19.20", "Aşçı “Bir şey olmaz.” deyip tatlının içine fındık ezmesi kattı."], ["19.25", "Garson, içindekini bilmeden tatlıyı servis etti."]], [.5, 3], C.KOYU)),
35: dict(karar="yenile", kurgu="KG2", baglam_alani="ikiz kardeşler", neden="1 ve 39 ile aynı irade tanımı yoklaması",
  kok="Bir dergi, ikiz kardeşler Asım ve Akif'in yaşamını karşılaştıran bir tablo yayımladı.\n\n**Tablodaki bilgiler, insanın iradesiyle ilgili aşağıdaki düşüncelerden hangisini destekler?**",
  **sec("C", "Aynı koşullarda yaşayan insanlar, iradeleriyle farklı yollar seçebilir.", [
    ("İnsanın seçimlerini, doğduğu aile ve yaşadığı şehir belirler.", "Aile ve şehrin aynı, seçimlerin farklı olduğunu karşılaştırmaz."),
    ("Doğum günleri aynı olan insanlar, hayatları boyunca aynı kararları verir.", "Yalnız ilk satırdaki benzerliğe bakar, son iki satırı okumaz."),
    ("Koşulları eşit olan insanlar, yaptıklarından birlikte sorumlu tutulur.", "Eşit koşulu ortak sorumluluk sanır; herkes kendi seçiminden sorumludur.")]),
  ilke="İnsan bazı koşulları seçemez ama bu koşullar içinde iradesiyle seçim yapar.", veri="Doğum, aile ve okul iki kardeşte aynıdır. Boş zaman ve harçlık konusundaki seçimleri farklıdır.", sonuc="Koşullar aynıyken seçimlerin farklı olması, insanın iradesiyle davrandığını gösterir.",
  uyaran="tablo", gorsel_islev="Aynı ve farklı olan özellikler yalnız tablodadır.",
  g=lambda y: tb(y, "İkiz kardeşler", ["", "Asım", "Akif"], [["Doğum", "3 Mart 2012, Bursa", "3 Mart 2012, Bursa"], ["Aile ve okul", "Aynı ev, aynı sınıf", "Aynı ev, aynı sınıf"], ["Boş zamanı", "Her akşam ekran başında", "Haftada iki gün hayvan barınağında"], ["Harçlığı", "Haftanın ilk günü bitiyor", "Bir bölümünü biriktiriyor"]], [.8, 1.3, 1.3])),
36: dict(karar="yenile", kurgu="KG14", baglam_alani="ameliyat ve narkoz", neden="19 ile birebir aynı 'üç kişiden kim sorumlu' tablosu", tablo=None, uyaran="metin",
  kok="“Üç kişiden kalem kaldırılmıştır: Uyanıncaya kadar uyuyandan, büluğa erinceye kadar çocuktan, akıllanıncaya kadar akıl hastasından.” (Ebû Dâvûd, Hudûd, 17)\n\nSelma, hadiste her durum için “…-ıncaya kadar” ifadesinin kullanıldığını fark etti ve buradan bir kural çıkardı. Bu kuralı, ameliyat sırasında narkozla uyutulan 45 yaşındaki dayısının durumuna uyguladı.\n\n**Hadisteki kurala göre dayının sorumluluğuyla ilgili aşağıdakilerden hangisi söylenir?**",
  **sec("B", "Narkozun etkisi altındayken sorumlu değildir, uyanınca yeniden sorumlu olur.", [
    ("Ergenlik çağını geçtiği için narkozun etkisi altındayken de sorumludur.", "Yalnız yaş şartına bakar, bilincin kapalı olduğunu atlar."),
    ("Bilinci bir kez kapandığı için uyandıktan sonra da sorumlu olmaz.", "'Uyanıncaya kadar' ifadesindeki süre sınırını okumaz."),
    ("Ameliyat olmayı kendisi istediği için narkozun etkisi altındayken de sorumludur.", "Ameliyatı seçmekle bilinçsizken yapılanı seçmeyi aynı şey sayar.")]),
  ilke="Sorumluluk engeli geçicidir: Engel sürdükçe sorumluluk yoktur, engel kalkınca yeniden başlar.", veri="Hadiste uyuyan için sınır 'uyanıncaya kadar'dır. Narkoz da kişinin bilincini bir süre kapatır.", sonuc="Dayı uyanıncaya kadar sorumlu değildir; uyanınca sorumluluğu yeniden başlar."),
41: dict(karar="yenile", kurgu="KG7", baglam_alani="sorumluluk karar şeması", neden="12 ile aynı D/Y ağacı",
  kok="Bir öğrenci, insanın bir davranıştan dinî bakımdan sorumlu tutulup tutulmayacağını bulmak için bir karar şeması çizdi. Numaralar çıkışları göstermektedir; yalnız 4 numaralı çıkış “sorumlu” anlamına gelir.\n\nMüslümanların çok az olduğu bir ülkede yaşayan ve yeni Müslüman olan 20 yaşındaki Daniel, ramazan orucunu hiç duymamıştı. Bu yüzden ramazanın ilk günü oruç tutmadı, öğrenince ertesi gün oruca başladı.\n\n**Daniel'in ramazanın ilk günündeki durumu şemada hangi çıkışa ulaştırır?**",
  **sec("B", "2", [("1", "Yeni Müslüman olmayı ergenlik ya da akıl şartının eksikliği sanır."), ("3", "Oruç tutmamasını baskıyla açıklar; metinde onu zorlayan biri yoktur."), ("4", "Yaşına ve aklına bakar, orucu hiç duymadığını hesaba katmaz.")]),
  ilke="Sorumluluğun şartları akıl, ergenlik, irade ve dinî bilgiye ulaşmış olmaktır; bunlardan biri eksikse kişi o davranıştan dolayı sorumlu tutulmaz.", veri="Daniel 20 yaşında ve akıllıdır: ilk soruda 'Evet'. Orucu duymamıştır: ikinci soruda 'Hayır'.", sonuc="Daniel'in ilk günkü durumu 2 numaralı çıkıştadır.",
  uyaran="şema", gorsel_islev="Soruların sırası ve çıkış numaraları yalnız şemadadır.", g=kararsema),
46: dict(karar="yenile", kurgu="KG11", baglam_alani="çalışma planı denemesi", neden="7 ile aynı sütun grafik ve aynı alışkanlık olayı", gorsel=None, uyaran="metin",
  kok="Ömer'in kuzeni, “Ödevin bitip bitmeyeceği zaten bellidir, plan yapmak bir şeyi değiştirmez.” diyor. Ömer, plan yapma kararının tamamladığı ödev sayısını etkileyip etkilemediğini sınamak için iki haftalık bir deneme yapacak.\n\n**Sonucun yalnız plan yapma kararına bağlanabilmesi için Ömer hangi denemeyi yapmalıdır?**",
  **sec("D", "Aynı derslere aynı saatte, ilk hafta plansız, ikinci hafta planlı çalışmalıdır.", [
    ("İlk hafta plansız matematik, ikinci hafta planlı Türkçe çalışmalıdır.", "Planla birlikte dersi de değiştirir; farkın nedeni ders olabilir."),
    ("İlk hafta geceleri plansız, ikinci hafta sabahları planlı çalışmalıdır.", "Planla birlikte çalışma saatini de değiştirir; sonuç saate bağlı olabilir."),
    ("Aynı derslere aynı saatte, iki hafta boyunca planlı çalışmalıdır.", "Karşılaştıracağı plansız hafta kalmaz; kararın etkisini göremez.")]),
  ilke="Bir kararın sonucu etkilediğini görmek için yalnız o karar değiştirilir, öteki koşullar aynı tutulur. İnsan iradesiyle verdiği kararların sonucunu görür.", veri="A'da ders, B'de saat de değişiyor. C'de plan hiç değişmiyor. D'de yalnız plan değişiyor.", sonuc="Ömer D'deki denemeyi yapmalıdır."),
47: dict(karar="yenile", kurgu="KG15", baglam_alani="kardeşin yanlışı için kaygı", neden="ayet metni verilmeden numarasından mesaj soruluyor; 10 ile aynı eşleştirme",
  kok="Rıza, ağabeyinin sınavda kopya çektiğini öğrendi. Ağabeyini uyardı ama “Aynı evde yaşadığımıza göre onun günahı bana da yazılır mı?” diye kaygılandı. Dedesi, dört ayet kartından Rıza'nın sorusuna doğrudan cevap vereni gösterdi.\n\n**Dedesinin gösterdiği kart aşağıdakilerden hangisidir?**",
  **sec("A", "I. kart", [
    ("II. kart", "Çalışma ile karşılığını anlatan ayeti, günahın başkasına geçmesiyle ilgili sanır."),
    ("III. kart", "Seçme özgürlüğünü anlatan ayeti seçer; Rıza'nın sorusu seçimle değil hesapla ilgilidir."),
    ("IV. kart", "Şifa hakkındaki metni okumadan, kaygıyı gidereceğini düşünerek seçer.")]),
  ilke="Herkes kendi iradesiyle yaptığından sorumludur; bir kişinin günahı başkasına yazılmaz.", veri="I. karttaki 'Kimse kimsenin günahını çekmez.' cümlesi Rıza'nın sorusunun karşılığıdır.", sonuc="Dedesi I. kartı göstermiştir.",
  uyaran="belge", gorsel_islev="Ayet ve hadis metinleri yalnız kartlardadır.",
  g=lambda y: svgyaz(y, C.kartlar([("I", AYET.ISRA15), ("II", AYET.NECM39), ("III", AYET.KEHF29), ("IV", AYET.SIFA)]))),
}
T[47]["kok"] = T[47]["kok"].replace("dört ayet kartından", "ayet ve hadislerin yazılı olduğu dört karttan")
O = {
1: on(kurgu="KG1", parts=[
  ("Şemadaki boş kutulara irade türlerinin adlarını yazınız.", "Külli irade ve cüzi irade.", 4, (2, "İki addan yalnız birini doğru kutuya yazan ya da ikisini yer değiştiren cevap 2 puan alır.")),
  ("Bu iki irade türünün kime ait olduğunu ve aralarındaki temel farkı açıklayınız.", "Külli irade Allah'a aittir, sınırsızdır ve her şeyi kapsar. Cüzi irade insana verilmiştir, sınırlıdır; insanın seçme gücüdür.", 8, (4, "Yalnız kime ait olduklarını ya da yalnız sınırlı-sınırsız farkını yazan cevap 4 puan alır."))]),
2: dict(karar="yenile", kurgu="KG15", baglam_alani="fazla verilen para üstü", neden="T21 ile aynı iki otobüs olayı",
  kok="Ayla markette 135 TL'lik alışveriş yaptı ve kasiyere 200 TL verdi. Eve gelince fişe bakarak cüzdanındaki parayı saydı.",
  parts=[
  ("Kasiyerin Ayla'ya kaç TL fazla para verdiğini fişten yararlanarak hesaplayınız.", "Para üstü 200 − 135 = 65 TL olmalıydı; 165 TL verilmiş. 165 − 65 = 100 TL fazladır.", 4, (2, "Doğru para üstünü 65 TL bulup verilen parayla karşılaştırmayan cevap 2 puan alır.")),
  ("Ayla'nın parayı marketteyken aldığı an ile evde fark ettiği andan sonraki sorumluluğunu, bilgi ve irade kavramlarını kullanarak karşılaştırınız.", "Markette yanlışlığı bilmediği için sorumlu değildir. Evde öğrendikten sonra parayı geri verip vermemek kendi iradesindedir; geri vermezse sorumlu olur.", 6, (3, "İki andan yalnız birindeki sorumluluğu gerekçesiyle yazan cevap 3 puan alır.")),
  ("Kardeşi “Para sana geldiyse kaderindeymiş, kısmetindir.” diyor. Ayla'nın vereceği cevabı bir cümleyle yazınız.", "Kader, bilerek yaptığım yanlışın bahanesi olamaz; bu para benim hakkım değil, geri vermeliyim.", 4, (2, "Parayı geri vereceğini yazıp kaderin bahane edilemeyeceğini belirtmeyen cevap 2 puan alır."))],
  uyaran="belge", gorsel_islev="Verilen para üstü yalnız fişte ve cüzdan notundadır.",
  g=lambda y: tb(y, "FİŞ VE CÜZDAN", None, [["Toplam", "135 TL"], ["Alınan para", "200 TL"], ["Ayla'nın cüzdanındaki para üstü", "165 TL"]], [2, 1])),
3: on(kurgu="KG3", parts=[
  ("Ayette insanın hangi özelliğine dikkat çekildiğini, ayetten bir ifade göstererek yazınız.", "Seçme özgürlüğüne (iradesine). \"Dileyen inansın, dileyen inkâr etsin.\" ifadesi bunu gösterir.", 4, (2, "Özelliği yazıp ayetten ifade göstermeyen cevap 2 puan alır.")),
  ("Bu özelliğin insanın sorumluluğu ile ilişkisini açıklayınız.", "İnsan seçme özgürlüğüne sahip olduğu için seçimlerinden sorumludur; zorla yaptırılan bir işten sorumluluk doğmaz.", 6, (3, "\"İnsan sorumludur\" yazıp bunu seçme özgürlüğüne bağlamayan cevap 3 puan alır."))]),
4: on(kurgu="KG14", parts=[
  ("Mina'nın tablosundaki boş hücreleri, her şartı taşımayan birer örnekle doldurunuz.", "Akıl: akıl hastası. Ergenlik: küçük çocuk. İrade: zorla bir iş yaptırılan ya da uyuyan kişi. Bilgi: dinin hükümlerini hiç duymamış kişi.", 8, (4, "Her doğru örnek 2 puandır; iki hücreyi doğru dolduran cevap 4 puan alır.")),
  ("Hayvanların dinî bakımdan sorumlu tutulmamasının nedenini, tablodaki şartlardan ikisini kullanarak açıklayınız.", "Hayvanlarda akıl ve irade yoktur; içgüdüleriyle davrandıkları için sorumlu tutulmazlar.", 4, (2, "Akıl ya da irade şartlarından yalnız birini kullanan cevap 2 puan alır."))]),
5: on(kurgu="KG4", parts=[
  ("Cem'in düşüncesindeki yanlışlığı belirtiniz.", "Allah'ın bilmesini, düşük not almasının sebebi sayıyor. Bilmek, insanı zorlamak ya da sonuca sebep olmak değildir.", 5, (2, "\"Kaderi bahane ediyor\" yazıp bilme ile zorlama farkını belirtmeyen cevap 2 puan alır.")),
  ("Cem'in cümlesini, insanın iradesini ve sorumluluğunu doğru anlatacak biçimde yeniden yazınız.", "Allah benim ne yapacağımı bilir ama beni zorlamaz. Çalışmamayı ben seçtim, düşük notun sorumluluğu bana ait.", 7, (3, "Sorumluluğu üstlenen ama Allah'ın bilmesinin zorlamadığını yazmayan cevap 3 puan alır."))]),
6: dict(karar="yenile", kurgu="KG18", baglam_alani="görme engelli satranç oyuncusu", neden="T29 ile aynı çalışma süresi-puan verisi",
  kok="Yerel gazetenin spor sayfasında, bir satranç turnuvasını kazanan Yavuz ile yapılan röportaj yayımlandı.",
  parts=[
  ("Röportajdan Yavuz'un iradesi dışında olan bir durumu ve iradesiyle yaptığı bir seçimi yazınız.", "İrade dışı: görme yetisini yedi yaşında kaybetmesi. İradesiyle: taşları dokunarak öğrenmesi, her akşam iki saat çalışması ya da kulübe yazılması.", 4, (2, "İki örnekten yalnız birini doğru yazan cevap 2 puan alır.")),
  ("Yavuz'un hangisinden sorumlu tutulacağını, “Allah, hiçbir kimseye gücünün yeteceğinden başkasını yüklemez.” (Bakara suresi, 286. ayet) ifadesinden yararlanarak açıklayınız.", "Görmemesinden sorumlu değildir, çünkü bu gücünün dışındadır. Zamanını ve yeteneğini nasıl kullandığından sorumludur, çünkü bu kendi seçimidir.", 6, (3, "Doğru ayrımı yapıp ayetteki güç ölçüsüyle ilişki kurmayan cevap 3 puan alır.")),
  ("“Kaderim böyleymiş, benim elimden bir şey gelmez.” diyen birine röportajdan bir kanıt kullanarak cevap veriniz.", "Yavuz göremediği hâlde dokunarak öğrenip turnuva kazandı. Demek ki koşullarımızı seçemesek de elimizden geleni yapmayı seçebiliriz.", 4, (2, "Röportajdan kanıt göstermeden yalnız \"çalışmalısın\" diyen cevap 2 puan alır."))],
  uyaran="belge", gorsel_islev="Yavuz'un yaşamıyla ilgili bilgiler yalnız gazete haberindedir.",
  g=lambda y: gazete(y, "KENT HABER · SPOR", "“Taşları görmüyorum, tahtayı biliyorum”", ["Yavuz, geçirdiği hastalık nedeniyle yedi yaşında görme yetisini kaybetti.", "“Taşları dokunarak tanıdım. On yaşında kulübe kendim yazıldım ve her akşam iki saat çalıştım.” diyor.", "Hafta sonu yapılan turnuvada altı maçını da kazandı."])),
7: dict(karar="yenile", kurgu="KG1", baglam_alani="robot süpürge ve çocuk", neden="T27 ile aynı arı-satranç karşılaştırması",
  kok="Bir evde aynı gün iki vazo kırıldı. Evin annesi iki olayı not kâğıdına yazdı.",
  parts=[
  ("İki olaydaki davranışı, davranışın kaynağı bakımından karşılaştırınız.", "Robot programına göre hareket etmiş, seçim yapmamıştır. Yiğit ise uyarıyı bildiği hâlde topu isteyerek salonda oynamıştır.", 6, (3, "Yalnız robotun ya da yalnız Yiğit'in davranışının kaynağını açıklayan cevap 3 puan alır.")),
  ("Hangi olayda dinî ve ahlaki sorumluluktan söz edilebileceğini gerekçesiyle belirleyiniz.", "Yiğit'in olayında. Çünkü sorumluluk akıl ve irade gerektirir; robotun aklı ve iradesi yoktur.", 5, (2, "\"Yiğit\" yazıp akıl ya da irade gerekçesini vermeyen cevap 2 puan alır.")),
  ("Yiğit'in üç yaşındaki kardeşi aynı vazoyu kırsaydı değerlendirmenizin değişip değişmeyeceğini açıklayınız.", "Değişirdi. Üç yaşındaki çocuk ergenlik çağına girmediği ve yaptığının sonucunu ayırt edemediği için sorumlu tutulmaz.", 4, (2, "\"Değişirdi\" deyip yaş ya da ayırt etme gerekçesini yazmayan cevap 2 puan alır."))],
  uyaran="belge", gorsel_islev="İki olayın nasıl olduğu yalnız not kâğıdındadır.",
  g=lambda y: tb(y, "Bugün kırılanlar", ["Olay", "Nasıl oldu?"], [["Mavi vazo", "Robot süpürge, programındaki yoldan giderken sehpaya çarptı."], ["Yeşil vazo", "Yiğit (15), “Salonda top oynama.” uyarımı duyduğu hâlde oynadı; top vazoya çarptı."]], [.6, 2])),
8: dict(karar="yenile", kurgu="KG8", baglam_alani="doğrulanmamış mesajı iletme", neden="T28 ile aynı okul yolu seçimi",
  kok="Eylül, akşam okul grubunda bir mesaj gördü. Mesajı iletip iletmemeye karar verecek.",
  parts=[
  ("Mesajın doğruluğundan kuşkulanmak için ekrandan iki neden yazınız.", "Haberin kaynağı belli değil (\"birinden duydum\"); okulun hesabında duyuru yok; mesaj herkese iletilmesini istiyor.", 4, (2, "Ekrana dayanan nedenlerden yalnız birini yazan cevap 2 puan alır.")),
  ("Eylül'ün vermesi gereken kararı akıl, irade ve sorumluluk kavramlarından en az ikisini kullanarak gerekçelendiriniz.", "Aklını kullanıp haberi araştırmalı ve doğrulamadan iletmemelidir. İletmek ya da iletmemek kendi iradesindedir; yalan haber yayılırsa payından sorumlu olur.", 8, (4, "Doğru kararı yazıp kavramlardan yalnız birini kullanan cevap 4 puan alır."))],
  uyaran="belge", gorsel_islev="Mesajın içeriği ve kaynağı yalnız ekrandadır.",
  g=lambda y: svgyaz(y, C.sohbet([("Bora", "Yarın okul tatilmiş, birinden duydum. Herkese iletin!", "sol"), ("Ceren", "Okulun hesabına baktım, duyuru yok.", "sol"), ("Bora", "Olsun, siz yine de iletin, kimse gitmesin.", "sol")], "8-B Grubu · 21.15"))),
9: on(kurgu="KG14", parts=[
  ("Hadiste sorumlu tutulmayan üç kişiyi, sorumsuzluklarının ne zaman biteceğiyle birlikte yazınız.", "Uyuyan, uyanıncaya kadar; çocuk, ergenliğe erinceye kadar; akıl hastası, iyileşinceye kadar.", 6, (3, "Üç kişiyi yazıp sürelerini yazmayan cevap 3 puan alır.")),
  ("Bu kişilerin sorumlu tutulmamasının ortak nedenini açıklayınız.", "O sırada akıl, ergenlik ya da bilinçli irade şartlarından birini taşımazlar; bu yüzden davranışlarını bilerek seçemezler.", 6, (3, "Yalnız bir kişinin nedenini yazan, ortak nedeni belirtmeyen cevap 3 puan alır."))]),
10: on(kurgu="KG14", parts=[
  ("Panodaki altı durumu “İnsanın sorumlu olduğu” ve “İnsanın sorumlu olmadığı” başlıkları altında sınıflandırınız.", "Sorumlu: selam verip vermemek, kopya çekip çekmemek, harçlığını nasıl harcayacağı. Sorumlu değil: doğacağı yüzyıl, boyunun uzunluğu, ana dili.", 6, (3, "Her doğru yerleştirme 1 puandır; üç durumu doğru yerleştiren cevap 3 puan alır.")),
  ("Sınıflandırmada kullandığınız ölçütü yazıp panoya eklenebilecek yeni bir durumu bu ölçüte göre değerlendiriniz.", "Ölçüt, insanın o durumu iradesiyle seçip seçememesidir. Örneğin arkadaşına lakap takmak insanın seçimidir, bu yüzden sorumludur.", 6, (3, "Yalnız ölçütü ya da yalnız doğru değerlendirilmiş yeni durumu yazan cevap 3 puan alır."))]),
11: dict(karar="yenile", kurgu="KG12", baglam_alani="yelkenli sefer defteri", neden="T33 ile aynı satranç benzetmesi",
  kok="Bir yelkenlinin kaptanı, o günkü yolculuğunu sefer defterine yazdı. Din kültürü öğretmeni, bu sayfayı insanın iradesini anlatmak için kullandı.",
  parts=[
  ("Sefer defterinden kaptanın belirleyemediği bir durumu ve kendi iradesiyle yaptığı bir işi yazınız.", "Belirleyemediği: rüzgârın poyrazdan esmesi ya da fırtına çıkması. İradesiyle: yelkeni çevirmesi ya da limana sığınması.", 4, (2, "İki örnekten yalnız birini doğru yazan cevap 2 puan alır.")),
  ("Bu yolculuğun cüzi iradenin sınırlı oluşunu nasıl anlattığını açıklayınız.", "Kaptan rüzgârı seçemez ama yelkenini ona göre ayarlar. İnsan da her şeyi belirleyemez, önündeki seçenekler arasından seçim yapar.", 6, (3, "Yalnız kaptanın yaptığını anlatıp insanın iradesine bağlamayan cevap 3 puan alır.")),
  ("Kaptan fırtına uyarısını duyduğu hâlde denize açılsaydı doğacak zarardan sorumlu olup olmayacağını gerekçesiyle değerlendiriniz.", "Sorumlu olurdu. Fırtına onun elinde değildir ama uyarıyı bilerek denize açılmak kendi seçimidir.", 4, (2, "\"Sorumlu olurdu\" yazıp bilerek seçme gerekçesini vermeyen cevap 2 puan alır."))],
  uyaran="belge", gorsel_islev="Yolculuktaki olaylar yalnız sefer defterindedir.",
  g=lambda y: defter(y, "Sefer defteri · 14 Mayıs", ["08.00  Rüzgâr poyrazdan esiyor. Yelkeni ona göre çevirdim.", "11.30  Hava raporunda fırtına uyarısı var. En yakın limana yöneldim.", "13.00  Fırtına çıktı. Limanda güvendeyiz."])),
12: dict(karar="yenile", kurgu="KG17", baglam_alani="orman yangını raporu", neden="T32 ile aynı iki yamaç ve sel olayı",
  kok="Orman müdürlüğü, aynı yaz çıkan iki yangınla ilgili kısa bir rapor yayımladı.",
  parts=[
  ("İki yangından hangisinin insan iradesi dışında başladığını belirleyiniz.", "1. yangın; yıldırım düşmesiyle başlamıştır.", 2, None),
  ("2. yangında kimlerin, neden sorumlu olduğunu rapordaki bilgileri kullanarak açıklayınız.", "Yasak levhasını gördükleri hâlde ateş yakan kişiler sorumludur; bu davranışı bilerek ve isteyerek yapmışlardır.", 6, (3, "Ateş yakanları yazıp yasağı bilmelerine ya da isteyerek yapmalarına değinmeyen cevap 3 puan alır.")),
  ("1. yangın insan iradesi dışında başladığı hâlde zararının az olmasının nedenini, insanın sorumluluğuyla ilişkilendirerek açıklayınız.", "Gözetleme kulesi kurulmuş ve ekip hemen müdahale etmiştir. İnsan yıldırımı engelleyemez ama zararı azaltacak önlemi almakla sorumludur.", 6, (3, "Kuleyi ya da ekibi yazıp önlem alma sorumluluğuna bağlamayan cevap 3 puan alır."))],
  uyaran="tablo", gorsel_islev="Yangınların nedeni ve alınan önlemler yalnız rapordadır.",
  g=lambda y: tb(y, "Yangın raporu · Ağustos", ["", "1. yangın", "2. yangın"], [["Başlama nedeni", "Yıldırım düşmesi", "“Ateş yakmak yasaktır” levhasının yanında yakılan mangal"], ["Haber verilmesi", "Gözetleme kulesinden, 4 dakika sonra", "Yoldan geçen biri, 50 dakika sonra"], ["Yanan alan", "0,2 hektar", "35 hektar"]], [.8, 1.2, 1.4])),
13: on(kurgu="KG4", parts=[
  ("Defne'nin notlarından yanlış olan cümlelerin numaralarını belirleyiniz.", "2 ve 4.", 4, (2, "Yanlış cümlelerden yalnız birini bulan cevap 2 puan alır.")),
  ("Yanlış cümleleri doğru hâle getirerek yeniden yazınız.", "2: Külli irade, Allah'ın her şeyi kapsayan iradesidir (ya da: Cüzi irade, insanın sınırlı seçme gücüdür). 4: Allah'ın her şeyi bilmesi insanı zorlamaz.", 8, (4, "İki cümleden yalnız birini doğru düzelten cevap 4 puan alır."))]),
14: on(kurgu="KG3", parts=[
  ("Barış'ın “Top kendi kendine kaydı.” sözünün doğru olup olmadığını gerekçesiyle değerlendiriniz.", "Doğru değildir. Topa kendi isteğiyle sert vurmuştur; sorumluluğu üstlenmeyip topa yüklemektedir.", 4, (2, "\"Doğru değildir\" deyip topa isteyerek vurduğunu belirtmeyen cevap 2 puan alır.")),
  ("Barış'ın sonraki davranışlarından ikisini, sorumluluk bilinci açısından açıklayınız.", "Yaptığını kabul edip özür dilemesi hatasını üstlendiğini, camın parasını ödemeyi teklif etmesi zararı gidermek istediğini gösterir.", 4, (2, "Davranışlardan yalnız birini sorumlulukla ilişkilendiren cevap 2 puan alır.")),
  ("Barış'ın yerinde olsaydınız aynı olayın tekrarlanmaması için alacağınız bir kararı yazınız.", "Topu pencerelerden uzakta, oyun alanında oynarım vb.", 2, None)]),
15: on(kurgu="KG1", parts=[
  ("I. ayete göre insana hangi kabiliyetin verildiğini yazınız.", "İyiliği ve kötülüğü ayırt edip yapabilme kabiliyeti.", 4, (2, "Yalnız iyilik ya da yalnız kötülük kabiliyetini yazan cevap 2 puan alır.")),
  ("II. ayete göre insanın sorumluluğunun sınırını yazınız.", "İnsan, gücünün yettiği kadarından sorumludur.", 4, (2, "\"İnsan yaptığından sorumludur\" yazıp güç sınırını belirtmeyen cevap 2 puan alır.")),
  ("İki ayeti birlikte düşünerek insanın neden sorumlu tutulduğunu bir cümleyle açıklayınız.", "İnsan iyiyi ve kötüyü seçebilecek kabiliyette yaratıldığı ve gücünü aşan bir yük verilmediği için yaptıklarından sorumludur.", 4, (2, "Ayetlerden yalnız birini kullanarak açıklayan cevap 2 puan alır."))]),
}
for k, v in {4: "Ayette 'Dileyen inansın, dileyen inkâr etsin.' buyrulması, inanmanın ve inkâr etmenin insanın tercihine bırakıldığını gösterir.",
 6: "Uyuyanda bilinç, çocukta ergenlik, akıl hastasında akıl şartı eksiktir. Üçü de o sırada davranışını bilerek seçemez.",
 11: "Birinci boşluk iyiyi kötüden ayırt etmeyi, ikinci boşluk seçenekler arasından seçim yapmayı sağlayan özelliği istiyor.",
 13: "Kendi tercihine bağlayanlar %62 ile çoğunluktadır (I doğru). Ayet, yapılan işin sonucunun kişiye döndüğünü bildirir (III doğru); şans anlayışı bununla uyuşmaz (II yanlış).",
 31: "Fideler aynı tür ve aynı gün verilmiştir; tek fark bakımdır. Zeynep düzenli sulamış, Barış unutmuştur.",
 37: "Ayet, yükün kişinin gücüne göre olduğunu ve herkesin yaptığının kendisine döndüğünü bildiriyor; bu yüzden A yargısı ayetle çelişir.",
 39: "Şemada Allah'ın ilmi geçmişi, şimdiyi ve geleceği kuşatan sonsuz ilim olarak yazılmış; insanın ilmi ise öğrenmeyle artan sınırlı bilgidir.",
 48: "1: akıl olmadan sorumluluk yoktur (D). 2: zorla yaptırılan işte irade yoktur (Y). 3: bilgi şartı eksiktir (D). 4: iki irade doğru tanımlanmıştır (D).",
 50: "İlk üç kutuda kişi bilgi ediniyor, seçiyor ve uyguluyor. Bilerek ve isteyerek yapılan işin son adımı sorumluluktur."}.items(): T[k]["veri"] = v
T[45].update(sec("A", "Efe ve Melis, depremle tedbiri doğru ayırmıştır; Sena ise sorumluluğu kadere yüklemiştir.", [
 ("Sena doğru düşünmektedir; çünkü depremin zararını azaltmak insanın elinde değildir.", "Depremi engelleyememekle zararını azaltamamayı aynı şey sayar."),
 ("Efe ve Sena yanılmaktadır; çünkü depremin olup olmaması insanın iradesine bağlıdır.", "Efe'nin 'irademiz dışında' sözünü doğru bulmaz; depremi insanın iradesine bağlar."),
 ("Üçü de aynı görüştedir; çünkü her biri depremde yıkılan binalardan söz etmektedir.", "Aynı konudan söz etmeyi aynı görüşte olmak sanır.")]))
