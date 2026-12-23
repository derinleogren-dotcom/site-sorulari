# Din 8 · 8.1.3 · yama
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
def _ek(y, not_):
    """çizilmiş svg'nin altına not kutusu ekler"""
    import re
    s = open(y, encoding="utf-8").read(); H = float(re.search(r'viewBox="0 0 420 (\d+)"', s).group(1)); n = len(C.sar(not_, 58)); h = n * 16 + 14
    s = s.replace(f'viewBox="0 0 420 {H:.0f}"', f'viewBox="0 0 420 {H + h + 8:.0f}"', 1).replace(f'<rect width="420" height="{H:.0f}"', f'<rect width="420" height="{H + h + 8:.0f}"', 1)
    s = s.replace("</svg>", f'<rect x="6" y="{H + 2:.0f}" width="408" height="{h}" rx="6" fill="#fffdf6" stroke="#b9a77c"/>' + "".join(C.t(16, H + 19 + i * 16, l, 12, "start") for i, l in enumerate(C.sar(not_, 58))) + "</svg>"); svgyaz(y, s)
# ---- soru verisi ----
def fidan(y):
    """üç aşamalı fidan: kırık, desteğe bağlı, yapraklı ve dik"""
    o = ""; yer = 112
    yap = lambda cx, cy, a, r="#6aa84f": f'<ellipse cx="{cx}" cy="{cy}" rx="11" ry="5.5" transform="rotate({a} {cx} {cy})" fill="{r}" stroke="#3b6b2a"/>'
    cub = lambda x: f'<rect x="{x}" y="42" width="6" height="{yer - 38}" fill="#c9a26b" stroke="#6b4420"/>'
    for i in range(3):
        x = 8 + i * 139; m = x + 63
        o += f'<rect x="{x}" y="8" width="126" height="124" fill="#d9ecf7"/><rect x="{x}" y="{yer}" width="126" height="20" fill="#9bcb77"/>'
        if i == 0: o += f'<path d="M{x + 12} 36q12 -8 24 0t24 0M{x + 8} 50q10 -7 20 0t20 0" fill="none" stroke="#7da7c4" stroke-width="2"/><path d="M{m} {yer}V76L{m + 28} 92" fill="none" stroke="#8a5a33" stroke-width="5" stroke-linejoin="round"/>' + yap(m + 34, 97, 35, "#b5b85a") + yap(m + 22, 99, 100, "#b5b85a")
        if i == 1: o += cub(m + 10) + f'<path d="M{m} {yer}V50" stroke="#8a5a33" stroke-width="5"/><path d="M{m - 3} 66H{m + 17}M{m - 3} 90H{m + 17}" stroke="#b4442f" stroke-width="3"/>' + yap(m - 11, 56, 25) + yap(m - 4, 43, -60)
        if i == 2: o += cub(m + 14) + f'<path d="M{m - 5} {yer}L{m - 3} 60H{m + 3}L{m + 5} {yer}z" fill="#8a5a33" stroke="#5b3a1e"/><path d="M{m - 4} 90H{m + 21}" stroke="#b4442f" stroke-width="3"/>' + "".join(f'<circle cx="{m + a}" cy="{b}" r="{r}" fill="#6aa84f" stroke="#3b6b2a"/>' for a, b, r in ((-19, 50, 16), (19, 50, 16), (0, 34, 19), (0, 53, 15)))
        o += f'<rect x="{x}" y="8" width="126" height="124" fill="none" stroke="#8fa5ad"/>' + C.t(m, 150, f"{i + 1}. aşama", 12.5, b=True, c=C.KOYU)
        if i < 2: o += C.ok(x + 127, 70, x + 138, 70)
    svgyaz(y, C.svg(420, 160, o))
BT = [2, 27, 30, 36, 49]
BO = []
T = {
1: on(dict(B="Kilitlemeden 'Allah korur' diyen Arda'nın sözünü de tevekkül sayar.", C="Doğru kişiyi bulur, bisikleti koruma olayını nimet kavramıyla karıştırır.", D="Hadisteki güvenme öğüdünü ölüm vaktiyle ilgili sanır."),
  veri="Defne bisikletini kilitleyip içeri girmiş, Arda kilitlemeden Allah'ın koruyacağını söylemiştir. Hadis, önce deveyi bağlamayı sonra güvenmeyi öğütler."),
3: on(dict(A="Hastalığın bazen elimizde olmamasını, beslenmenin de önemsiz olması diye yorumlar.", B="Beslenmenin sağlığa etkisini yok sayar; hemşire nimeti korumaktan söz ediyor.", C="Doğru sofrayı seçer ama tedbiri kesin sağlık güvencesi sanır.")),
5: on(dict(A="Kupaya bakar, ondan önceki basamakları görmezden gelir.", C="Basamakları eşyaların fiyat sıralaması diye yorumlar.", D="Çizimde bulunmayan bir başarısız kişi yargısı ekler.")),
6: on(dict(A="Kaderi çabasızlığa gerekçe yapar; fotoğraflarda destek sonucu değiştirmiştir.", B="Yalnız ilk fotoğrafa bakar, fidanın yeniden doğrulduğunu görmez.", D="Destek çubuğunun yardım almayı simgelediğini fark etmez."),
  kok="Rehber öğretmen, ilk sınavında beklediği sonucu alamayan Murat'a bir fidanın üç aşamadaki fotoğraflarını gösterdi.\n\n**Öğretmenin fotoğraflarla Murat'a vermek istediği mesaj aşağıdakilerden hangisidir?**",
  veri="İlk fotoğrafta fidan eğiliyor, ikincisinde bir çubuğa bağlanıyor, üçüncüsünde yapraklı ve dik duruyor. Çubuk, alınan desteği karşılar.", g=fidan),
7: on(dict(A="Ece'nin 'hiçbir şekilde zarar veremez' sözündeki kesinliği fark etmez.", B="Önlem almayı kadere karşı gelmek sayar; oysa tevekkül önlemle başlar.", D="Biri önlemi reddeden, öteki kesin güvence sayan iki yanlış görüşü birleştirir.")),
8: on(dict(B="Kupayı güvenmenin simgesi sanır; kupa başarıyı gösterir.", C="Metinde ecelin simgesi olduğu yazılan mumu tevekkül sayar.", D="Kırık kalem yerine termometreyi seçer; termometre hastalıkla ilgilidir.")),
10: on(dict(A="I'i bulur, hava tahminine göre şemsiye almanın tevekküldeki tedbir adımı olduğunu görmez.", B="Şemsiyenin yağmuru etkilediğini düşünür; şemsiye yalnız ıslanmayı önler.", D="Tedbir almakla sonucu belirlemeyi aynı şey sayar."),
  ilke="Tedbir almak sonucu belirlemez, insanı sonuca hazırlar; tevekkülün ilk adımıdır.", veri="Zehra tahmine bakıp şemsiyesini aldı: I ve III doğru. Yağmurun yağması şemsiyeye bağlı değildir: II yanlış.",
  istem="An entrance hall of a flat seen from inside. A closed wooden front door on the right. On a small table to the left of the door stands a tablet; its screen shows only a simple grey cloud with rain drops, no writing. A 14-year-old girl in a yellow raincoat takes a blue folded umbrella from a wall hook with one hand and looks at the tablet. A school bag is on her back. No window in the scene, so the weather outside can't be seen. No numbers or letters anywhere."),
12: on(dict(B="Deprem çantasını sağlıkla ilgili sanır; çanta afet için hazırlanır.", C="Çocuk koltuğu ve deprem çantasını hastalık, termometreyi kaza tedbiri sayar.", D="Sebze tabağını kaza, kaskı hastalık sepetine koyarak iki nesneyi değiştirir."),
  veri="Kask, çocuk koltuğu, yangın söndürücü ve deprem çantası kaza ve afetlerin zararını azaltır. Termometre hastalığı fark etmeyi, sebze sağlığı korumayı sağlar."),
13: on(dict(A="2024'te aynı işlerin yapıldığını ama ürünün az olduğunu defterden okumaz.", C="Defterde yalnız kendi tarlası yazdığı için kuraklığı yalnız onun yaşadığını sanır.", D="Hasan Amca'nın üzüldüğünü okumaz, sözünü aldırmazlık diye yorumlar.")),
15: on(dict(A="Rızkı Allah'ın vermesini, insanın paylaşmasına engel sanır.", B="'Bütün canlıların rızkı' ifadesini okumaz, hayvanları dışarıda bırakır.", C="Ayetin kapsamını insanlarla sınırlar.")),
16: on(dict(A="Ömrü ecelle, tevekkülü sonucu insanın belirlemesiyle karıştırır.", B="Tevekkülü doğru bilir, ömrü ölüm anı, rızkı yalnız yiyecek sanır.", C="Ömür ve rızkı doğru bilir, tevekkülü beklemek diye tanımlar."),
  veri="Ömür bir süredir, ecel o sürenin sonudur. Rızık her türlü nimeti kapsar. Tevekkül tedbirle başlar, güvenmekle tamamlanır."),
19: on(dict(A="Ecelin ölüm vakti olduğunu bilmez, doğru tanımı yanlış sanır.", B="Ömrün bir süre olduğunu ecelle karıştırdığı için doğru tanımı seçer.", D="Ankebût suresinin 57. ayetindeki bilgiyi yanlış sayar.")),
21: on(dict(B="20, 35, 50 ve 70 değerlerinin arttığını grafikten okuyamaz.", C="Kemal Bey'in hilesiz satış yaptığı bilgisini atlar.", D="Artışı arılara gösterilen özenle ve dürüstlükle ilişkilendirmez.")),
22: on(kok="Deneme sınavının sonuçları açıklandıktan sonra üç arkadaş, mesajlaşma grubunda başarı ve kader üzerine yazıştı.\n\n**Mesaj ekranındaki görüşlerle ilgili aşağıdaki değerlendirmelerden hangisi doğrudur?**",
  **sec("D", "Melis ve Ozan başarısızlıktan ders çıkarmış, Arda ise sonucu kadere yüklemiştir.", [
    ("Arda ve Ozan aynı görüştedir; çünkü ikisi de düşük not almasını kadere bağlamıştır.", "İkisinin de düşük almasına bakar; Ozan'ın yeni plan yaptığını okumaz."),
    ("Arda doğru düşünmüştür; çünkü insanın başarısı çalışmasından bağımsız olarak belirlenir.", "Kaderi, çalışmayı gereksiz kılan bir inanç sanır."),
    ("Melis yanılmıştır; çünkü başarısızlığın nedenini araştırmak sonucu değiştirmez.", "Melis'in eksikleri çalışma önerisini yararsız görür, sonraki sınavı düşünmez.")])),
23: on(dict(B="Ölüm vaktinden söz eden ikinci ifadeyi tevekkül, deve hadisini ecel sayar.", C="'Rızkı' sözcüğü geçen üçüncü ifadeyi ecel kavramıyla eşler.", D="Deve hadisini hayvan geçtiği için rızıkla, Hûd 6'yı tevekkülle eşler.")),
26: on(dict(B="Ecelin belirlenmiş olmasını tedaviyi gereksiz kılan bir neden sayıp II'ye D der.", C="Başarısızlığı yalnız kötü bir sonuç görüp III'e Y der.", D="Rızkı yiyecekle sınırlayıp I'e Y der.")),
28: on(dict(A="İki yolda yapılanların farklı olduğunu okumaz, sonucu önceden belli sayar.", B="Şifayı Allah'tan bilmeyi ilacı bırakmak olarak anlar.", C="Birinci yolda ilaçla birlikte duanın da yer aldığını görmez, duayı gereksiz sayar."),
  kok="Dedesine şeker hastalığı tanısı konulan Melek, ailesinin konuştuğu iki tutumu bir şemada gösterdi.\n\n**İslam'ın sağlık ve hastalığa bakışına göre şemadaki tutumlarla ilgili aşağıdaki değerlendirmelerden hangisi doğrudur?**",
  veri="Birinci tutumda ilaç, beslenmeye dikkat ve dua birliktedir. İkincisinde yalnız dua edilip tedavi bırakılmaktadır."),
29: on(dict(A="I'i bulur, ömür süresini değerlendirmenin insanın sorumluluğu olduğunu atlar.", C="Ecelin Allah'ın takdir ettiği vakit olmasından insanın da onu bildiği sonucunu çıkarır.", D="I ve II'yi doğrular, ölüm vaktinin insana bildirilmediğini gözden kaçırır."),
  veri="Kartta ömür için 'süre', ecel için 'vakit' denmiştir (I). İnsan bu süreyi nasıl kullandığından sorumludur (II). Vaktin Allah tarafından takdir edilmesi, insanın onu bildiği anlamına gelmez (III)."),
32: on(dict(B="Şifanın yaratılmış olmasını, onu aramaya gerek yok diye yorumlar.", C="'Şifasını da indirmiş' ifadesinin tersini söyler.", D="Hadiste geçmeyen bir ceza düşüncesini metne ekler."),
  veri="Hadis, her hastalıkla birlikte şifasının da var edildiğini bildirir; öyleyse o şifayı arayıp bulmak insana düşer."),
33: on(dict(A="Birinci yolun tutumuyla ikinci yoldaki 'kaderim böyle' sözünü karıştırır.", B="Ücretsiz kaynaklarla çalışıldığını görmez, başarıyı kursa bağlar.", D="Plan yaparak çalışmayı rastgele bir seçim sanır.")),
34: on(dict(B="Ecel düşüncesini korkup vazgeçmek diye yorumlar; sonraki kutuda iyilik yapılıyor.", C="İlk kutudaki 'ecelin geleceği' bilgisiyle çelişen adımı seçer.", D="Ertelemekle 'her günü değerlendirmek' arasındaki çelişkiyi görmez."),
  veri="İlk kutuda ecelin vaktinin bilinmediği, son kutuda her günün iyilikle değerlendirildiği yazıyor. Aradaki adım, zamanı değerli kılan düşüncedir."),
39: on(dict(A="Şemadaki hedef dalını okumaz, bu yargıyı şemada yok sanır.", B="Plan dalındaki 'zamanı iyi kullanmak' açıklamasını atlar.", D="Tevekkülün şemadaki dört unsurdan biri olduğunu görmez."),
  veri="Şemada hedef, plan, emek ve tevekkül var. Dördü de insanın çabasını ve ardından Allah'a güvenmesini gösterir; C bunların hepsiyle çelişir."),
40: on(dict(A="Hastalığı kabullenmeyi tedaviyi reddetmek sanır.", C="Doğru iki adımı bulur ama sabrın tedavi sürecinde gösterildiğini, tedavinin önce geldiğini atlar.", D="Hastalığı ceza sayar; son kutudaki şükürle bağdaşmayan bir adım seçer.")),
41: on(dict(A="Komşuların sözünü doğru kabul edip rızkı beklemeyi seçer.", B="Rızkı şansa bağlar; şans oyunu helal bir çaba değildir.", C="Geçim sağlamayı yeterli görür, borcu ödememenin kul hakkı olduğunu atlar.")),
42: on(dict(A="'Rızkı veren Allah' sözüne bakar, Bora'nın çalışmayı bıraktığını görmez.", C="Tuna'nın 'mutlaka zengin olur' sözündeki kesinliği fark etmez.", D="Çalışmayı reddeden görüşle çalışmayı kesin güvence sayan görüşü birlikte seçer.")),
43: on(dict(A="I'i bulur, akşam ekmek dağıtılmasını rızkın paylaşılması olarak görmez.", B="II'yi bulur, erken kalkıp hamur yoğurmanın emek olduğunu atlar.", D="Kartta ekmeklerin tamamının satılmadığını okumaz, kazancı kesin zenginlik sayar.")),
44: on(dict(A="Çalışıp sonra dua etmenin tevekkül olduğunu fark etmez.", B="Egzersizi sağlığı koruma davranışı saymaz.", C="Helal yoldan iş kurmanın rızık aramak olduğunu göremez.")),
45: on(dict(A="Para biriktirmeyi yeterli görür, paranın emekle kazanılmadığını atlar.", C="Ödevin tamamlanmasına bakar, emeğin başkasına ait olduğunu görmez.", D="Hadisteki 'lokma' sözcüğünden yemekle ilgili bir davranış arar."),
  veri="Hadis, kişinin kendi emeğiyle kazandığını en hayırlı lokma sayıyor. Bahçede çalışıp karşılığını almak emeğe dayanan tek davranıştır."),
48: on(dict(A="Ali'nin 'şansım yaver gitmiyor' düşüncesini öğretmene ait sanır.", B="Hazırlık sorusunu, herkesin eşit süre çalışması gerektiği biçiminde yorumlar.", D="Soruyu bir öneri değil, yarışmaktan vazgeçirme isteği sanır.")),
50: on(dict(A="'Allah güvenenleri sever' ifadesini istenen sonucun güvencesi sayar.", C="'Karar verdin mi' ifadesini atlar, güvenmeyi hazırlığın yerine koyar.", D="Yalnız çalışmayı görür, ayetin 'Allah'a güven' bölümünü yok sayar.")),
4: dict(karar="yenile", kurgu="KG7", baglam_alani="bir öğretmenin yaşam çizgisi", neden="yalnız boy sıralama; ömür kavramını ölçmüyor",
  kok="Bir okula adı verilen öğretmenin yaşamı, okulun girişindeki zaman çizgisinde anlatılıyor.\n\n**Bu öğretmenin ömrünü ve ecelini gösteren bölümler aşağıdakilerin hangisinde doğru verilmiştir?**",
  **sec("A", "Ömür: 1901-1978 arası · Ecel: 1978", [
    ("Ömür: 1901-1978 arası · Ecel: 1971", "Ömrü doğru bulur, eceli ağır hastalığın başladığı yıl sanır."),
    ("Ömür: 1924-1978 arası · Ecel: 1978", "Ömrü, kişinin meslek yaşamıyla sınırlar; ömür doğumla başlar."),
    ("Ömür: 1978 · Ecel: 1901-1978 arası", "İki kavramı yer değiştirir; ecel süre değil, sürenin sona erdiği vakittir.")]),
  ilke="Ömür, doğumdan ölüme kadar geçen süredir. Ecel, Allah'ın takdir ettiği ölüm vaktidir.", veri="Çizgide doğum 1901, vefat 1978'dir. 1924 mesleğe başlama, 1971 hastalanma yılıdır.", sonuc="Ömür 1901-1978 arasındaki süre, ecel 1978'deki ölüm vaktidir.",
  uyaran="zaman çizelgesi", gorsel_islev="Doğum, meslek, hastalık ve vefat yılları yalnız çizgidedir.",
  g=lambda y: zaman(y, "ZEHRA ÖĞRETMEN", [("1901", "Edirne'de doğdu."), ("1924", "Köy okulunda göreve başladı."), ("1971", "Ağır bir hastalık geçirdi, iyileşti."), ("1978", "Vefat etti.")])),
9: dict(karar="yenile", kurgu="KG8", baglam_alani="pazar esnafının kazancı", neden="etiketsiz grafikten toplama işlemi; sağlık bilgisiyle ilgisi zayıf",
  kok="Bir belgeselde, pazarda çalışan dört kişinin bir günlük kazancı ve bu kazancı nasıl elde ettiği tabloda gösterildi. Sunucu, rızkını helal yoldan ve emeğiyle arayan kişiye örnek verecek.\n\n**Sunucunun örnek vermesi gereken kişi aşağıdakilerden hangisidir?**",
  **sec("A", "Kadir", [
    ("Levent", "Çok çalıştığına bakar, müşteriyi yanıltarak kazandığını atlar."),
    ("Metin", "En yüksek kazancı ölçüt alır; kazanç emeğe değil şans oyununa dayanıyor."),
    ("Nuri", "Dürüst satış yapmasını yeterli görür, yanında çalışanın hakkını vermediğini okumaz.")]),
  ilke="Helal rızıkta hem emek hem dürüstlük aranır; kimsenin hakkı yenmez. Kazancın çokluğu ölçüt değildir.", veri="Levent bozuk ürünü gizliyor, Metin'in kazancı bahisten geliyor, Nuri çırağın ücretini vermiyor. Kadir emeğiyle ve kusuru söyleyerek satıyor.", sonuc="İki ölçütü birlikte sağlayan Kadir'dir.",
  uyaran="tablo", gorsel_islev="Kazancın nasıl elde edildiği yalnız tablodadır.",
  g=lambda y: tb(y, "Bir günlük kazanç", ["Kişi", "Kazanç", "Nasıl kazandı?"], [["Kadir", "650 TL", "Kendi yetiştirdiği domatesi sattı, ezik olanları müşteriye söyledi."], ["Levent", "900 TL", "Sabahtan akşama çalıştı, çürük meyveleri kasanın altına gizledi."], ["Metin", "2.400 TL", "Tezgâhı kapatıp maçlara bahis oynadı."], ["Nuri", "1.100 TL", "Taze sebze sattı, çırağının ücretini ödemedi."]], [.7, .8, 2.6])),
11: dict(karar="yenile", kurgu="KG15", baglam_alani="ilaç kullanma çizelgesi", neden="3 ile aynı iyi-kötü beslenme karşılaştırması",
  kok="Boğaz enfeksiyonu geçiren Umut'un ilaç çizelgesi buzdolabının üstünde asılıdır. Umut, 4. gün kendini iyi hissetmeye başladı.\n\n**Çizelgeye ve İslam'ın sağlık anlayışına göre Umut'un 5. gün yapması gereken aşağıdakilerden hangisidir?**",
  **sec("D", "İlacını 7. güne kadar kullanmak ve şifa için dua etmeyi sürdürmek", [
    ("İyileştiğini düşünüp ilacı bırakmak ve yalnız şükretmek", "Doktorun 'iyi hissetseniz de bırakmayınız' notunu okumaz."),
    ("Kalan ilaçların hepsini o gün içmek ve hastalığı unutmak", "Tedavinin günlük dozunu ve süresini gösteren satırları dikkate almaz."),
    ("İlacını 7. güne kadar kullanmak ve dua etmeyi gereksiz görmek", "Tedaviyi doğru sürdürür, şifayı Allah'tan istemenin tedaviyle birlikte olduğunu atlar.")]),
  ilke="Hastalıkta tedaviye uymak tedbirdir; tedaviyle birlikte Allah'tan şifa istenir.", veri="Çizelgede ilaç 7 gün, günde 2 kez yazıyor. Not, iyi hissedilse de ilacın bırakılmamasını istiyor. 5. gün tedavi bitmemiştir.", sonuc="Umut ilacını 7. güne kadar kullanmalı ve dua etmeyi sürdürmelidir.",
  uyaran="belge", gorsel_islev="Tedavinin süresi ve doktorun notu yalnız çizelgededir.",
  g=lambda y: tb(y, "Umut'un ilaç çizelgesi (sabah - akşam)", ["1. gün", "2. gün", "3. gün", "4. gün", "5. gün", "6. gün", "7. gün"], [["içildi", "içildi", "içildi", "içildi", "……", "……", "……"]], [1] * 7, C.KOYU) or _ek(y, "Doktorun notu: Kendinizi iyi hissetseniz de ilacı 7 gün bitmeden bırakmayınız. Günde 2 tableti geçmeyiniz.")),
14: dict(karar="yenile", kurgu="KG3", baglam_alani="Hz. Ömer'in yolculuğu ve salgın", neden="35 ile aynı 'ayet hangi kavramı anlatıyor' işi", gorsel=None, uyaran="metin",
  kok="Hz. Ömer (r.a.) Şam'a giderken bölgede bulaşıcı bir hastalık olduğunu öğrenir ve yanındakilerle geri dönmeye karar verir. Kendisine “Allah'ın kaderinden mi kaçıyorsun?” diye sorulunca şöyle cevap verir: “Evet, Allah'ın kaderinden yine Allah'ın kaderine kaçıyoruz.” (Buhârî, Tıb, 30)\n\n**Hz. Ömer'in bu cevabından çıkarılabilecek sonuç aşağıdakilerden hangisidir?**",
  **sec("A", "Hastalıktan korunmak için tedbir almak da kaderin içindedir.", [
    ("İnsan, yeterince uzağa giderse takdirin dışına çıkabilir.", "'Kaçıyoruz' sözünü kaderden kurtulmak diye anlar; cümlenin devamını okumaz."),
    ("Hastalık takdir edildiyse yolculuğu sürdürmek daha doğrudur.", "Soruyu soranın düşüncesini, Hz. Ömer'in cevabı sanır."),
    ("Bulaşıcı hastalığın olduğu yerden ayrılmak ecelin vaktini erteler.", "Tedbiri ömrü uzatmanın kesin yolu sayar; metinde böyle bir bilgi yoktur.")]),
  ilke="Kadere inanmak tedbiri bırakmak değildir; insanın aldığı tedbir de Allah'ın takdiri içindedir.", veri="Hz. Ömer geri dönerek tedbir alıyor ve bunu 'yine Allah'ın kaderine' diyerek açıklıyor.", sonuc="Tedbir almak kadere karşı gelmek değildir, kaderin içindedir."),
17: dict(karar="yenile", kurgu="KG10", baglam_alani="paraşütle atlama", neden="1, 18 ve 30 ile aynı tevekkül adımları; '?' kutulu şema", gorsel=None, uyaran="metin",
  kok="Can, “Tedbir alan insan, Allah'a güvenmiyor demektir.” diyor. Ablası bu genellemenin yanlış olduğunu bir paraşütçü örneğiyle göstermek istiyor.\n\n**Ablasının vermesi gereken örnek aşağıdakilerden hangisidir?**",
  **sec("C", "Paraşütün iplerini denetleyip dua ederek atlayan paraşütçü", [
    ("Paraşütün iplerini denetlemeden dua ederek atlayan paraşütçü", "Güvenen ama tedbir almayan kişiyi seçer; bu örnek Can'ın sözünü çürütmez."),
    ("İpleri denetleyip “Bana bir şey olmaz.” diyerek atlayan paraşütçü", "Yalnız tedbiri görür; bu kişi Allah'a değil kendine güveniyor."),
    ("Rüzgârın sert olduğunu görüp o gün atlamaktan vazgeçen paraşütçü", "Tedbirli bir davranış seçer, örnekte Allah'a güvenildiğini gösteren bir bilgi yoktur.")]),
  ilke="Tevekkülde tedbir almak ile Allah'a güvenmek birlikte bulunur. Genellemeyi, ikisini birden taşıyan örnek çürütür.", veri="A'da tedbir, B'de Allah'a güven, D'de güveni gösteren bilgi eksiktir. C'de hem denetim hem dua vardır.", sonuc="Can'ın genellemesini çürüten örnek C'dir."),
18: dict(karar="yenile", kurgu="KG9", baglam_alani="kaybedilen maç", neden="17 ile aynı tevekkül adımları sıralaması", gorsel=None, uyaran="metin",
  kok="Okulun hentbol takımı üst üste üç maç kaybetti. Antrenör, oyunculara “Başarısızlık, eksiğimizi görmek için bir fırsattır.” dedi ve sonraki maça kadar yapılacak çalışmaları planlayacak.\n\n**Antrenörün bu planı yapabilmesi için en çok gereken bilgi aşağıdakilerden hangisidir?**",
  **sec("D", "Gollerin hangi oyun hatalarından sonra yendiği", [
    ("Maçları kaç taraftarın salondan izlediği", "Taraftar desteğini düşünür; bu bilgi oyuncuların eksiğini göstermez."),
    ("Rakip takımların geçen yıl kaç maç kazandığı", "Yenilgiyi rakibin gücüyle açıklar, kendi takımının hatalarına bakmaz."),
    ("Takımın hangi renk formayla daha az gol yediği", "Sonucu bir uğura bağlar; formanın rengi çalışılacak bir eksik değildir.")]),
  ilke="Başarı ve başarısızlık insanın çabasıyla ilişkilidir; başarısızlıktan ders çıkarmak için hatanın nedeni bilinmelidir.", veri="Taraftar, rakip ve forma bilgisi hangi konuda çalışılacağını söylemez. Hataları bilmek, onlara yönelik çalışma yapmayı sağlar.", sonuc="Gerekli bilgi, gollerin hangi hatalardan sonra yendiğidir."),
20: dict(karar="yenile", kurgu="KG3", baglam_alani="sarsma tablası deneyi", neden="19 ve 42 ile aynı görüş kartı; cevabı kendiliğinden belli",
  kok="Teknoloji ve tasarım dersinde öğrenciler çubuklardan iki kule yaptı ve kuleleri sarsma tablasında denedi. Sonuçları “Afet ve tedbir” konusunu anlatmak için kullanacaklar.\n\n**Tablodaki sonuçların tümüyle uyumlu olan açıklama aşağıdakilerden hangisidir?**",
  **sec("D", "Sarsıntı engellenemese de alınan tedbir zararı azaltır.", [
    ("Tedbir alınınca sarsıntının şiddeti de azalır.", "İki kulenin aynı şiddette sarsıldığını tablodan okumaz."),
    ("Destek eklenen kule hiçbir sarsıntıda zarar görmez.", "8 şiddetindeki sarsıntıda destekli kulenin de çatladığını atlar."),
    ("Zarar, kulenin yapımına değil sarsıntının şiddetine bağlıdır.", "Aynı şiddette iki kulenin farklı sonuç verdiğini görmez.")]),
  ilke="Tedbir, afeti ortadan kaldırmaz ve kesin güvence vermez; zararı azaltır. Gerisi için Allah'a güvenilir.", veri="6 şiddetinde desteksiz kule yıkılıyor, destekli kule zarar görmüyor. 8 şiddetinde desteksiz yıkılıyor, destekli çatlıyor.", sonuc="Aynı sarsıntıda destekli kule her zaman daha az zarar görmüştür; D bütün satırlarla uyumludur.",
  uyaran="tablo", gorsel_islev="Hangi kulenin hangi sarsıntıda ne olduğu yalnız tablodadır.",
  g=lambda y: tb(y, "Sarsma tablası sonuçları", ["Sarsıntının şiddeti (1-10)", "Desteksiz kule", "Çapraz destekli kule"], [["4", "Çatladı", "Zarar görmedi"], ["6", "Yıkıldı", "Zarar görmedi"], ["8", "Yıkıldı", "Çatladı, ayakta kaldı"]], [1.2, 1, 1.2])),
24: dict(karar="yenile", kurgu="KG18", baglam_alani="ninenin mektubu", neden="19 ve 26 ile aynı doğru-yanlış yargı kartı",
  kok="Halime Nine, şehirde okuyan torununa bir mektup yazdı.\n\n**Mektupta aşağıdakilerden hangisiyle ilgili bir düşünceye yer verilmemiştir?**",
  **sec("D", "Başarısızlıktan ders çıkarmak", [
    ("Rızkı helal yoldan aramak", "Pazarda yumurta satmanın rızık aramak olduğunu fark etmez."),
    ("Tedbir alıp Allah'a güvenmek", "Çatının onarılması ile 'gerisi Allah'a emanet' sözünü birleştirmez."),
    ("Ömrün değerini bilmek", "'Kalan günlerimi boş geçirmek istemem' cümlesini gözden kaçırır.")]),
  ilke="Bir kavram metinde adıyla geçmese de anlattığı davranıştan tanınır.", veri="Yumurta satışı: rızık. Çatı onarımı ve 'Allah'a emanet': tevekkül. Kalan günlerini öğreterek geçirmek: ömrün değeri. Mektupta bir başarısızlık anlatılmıyor.", sonuc="Yer verilmeyen düşünce, başarısızlıktan ders çıkarmaktır.",
  uyaran="belge", gorsel_islev="Halime Nine'nin düşünceleri yalnız mektuptadır.",
  g=lambda y: defter(y, "Canım torunum,", ["Bu hafta pazarda yumurta sattım. Çatlak olanları ayırdım, kimsenin hakkı bana geçmesin.", "Kış gelmeden çatıyı onarttım, gerisi Allah'a emanet.", "Yaşım yetmiş sekiz oldu. Kalan günlerimi boş geçirmek istemem; komşu çocuklarına dikiş öğretiyorum."])),
25: dict(karar="yenile", kurgu="KG1", baglam_alani="iki yaşam öyküsü", neden="16 ve 17 ile aynı tevekkül tanımı; iki şıkkı kendiliğinden eleniyor",
  kok="Bir dergi, “Ömrün değeri” konulu yazısında iki kişinin yaşamını hem süresi hem de geride bıraktıkları bakımından karşılaştırdı.\n\n**Tablodaki bilgilerden çıkarılabilecek sonuç aşağıdakilerden hangisidir?**",
  **sec("C", "Ömrün değeri, süresinden çok nasıl kullanıldığıyla ilgilidir.", [
    ("Uzun yaşayan kişi, ömrünü daha iyi değerlendirmiş sayılır.", "Yalnız yaş satırını karşılaştırır, geride bırakılanları okumaz."),
    ("İyi işler yapan kişinin ömrü, ötekilerden daha uzun olur.", "Tablodaki ilişkinin tersini kurar; çok iş yapan kişi daha kısa yaşamıştır."),
    ("Genç yaşta ölen kişi, sağlığını korumak için tedbir almamıştır.", "Tabloda ölüm nedeni bulunmadığı hâlde kendi tahminini ekler.")]),
  ilke="Ömrün süresini Allah takdir eder; insan o süreyi nasıl değerlendirdiğinden sorumludur.", veri="Birinci kişi 88 yıl yaşamış, zamanını boş geçirdiğini söylemiştir. İkincisi 39 yılda okul yaptırmış, öğrenci yetiştirmiştir.", sonuc="Geride kalanlar süreyle değil, zamanın kullanımıyla ilişkilidir.",
  uyaran="tablo", gorsel_islev="Yaşam süreleri ve yapılan işler yalnız tablodadır.",
  g=lambda y: tb(y, None, ["", "1. kişi", "2. kişi"], [["Yaşam süresi", "88 yıl", "39 yıl"], ["Yaptıkları", "“Zamanımın çoğunu boş işlerle geçirdim.” demiş.", "Köyüne okul yaptırmış, 60 öğrenciye burs vermiş."], ["Bugün", "Adını yalnız akrabaları biliyor.", "Okulunda 200 öğrenci okuyor."]], [.8, 1.3, 1.4])),
31: dict(karar="yenile", kurgu="KG1", baglam_alani="gelişme ödülü", neden="yalnız grafikten çarpma işlemi; kavramla ilgisi yok",
  kok="Bir okulda “İnsan ancak çalıştığına erişir.” (Necm suresi, 39. ayet) ifadesinden yola çıkılarak emeği ödüllendiren bir ödül verilecek. Ödülü, düzenli çalışma günlüğü tutanlar arasından puanını en çok artıran öğrenci alacak.\n\n**Tabloya göre ödülü hangi öğrenci alır?**",
  **sec("D", "Efe", [
    ("Ada", "En yüksek son puana bakar; Ada'nın artışı yalnız 5 puandır."),
    ("Cem", "En çok artışı (28) bulur, günlük tutma koşulunu denetlemez."),
    ("Nil", "Günlük tuttuğunu görür, 18 puanlık artışın Efe'ninkinden az olduğunu hesaplamaz.")]),
  ilke="Emek, yalnız sonuca bakılarak değil kişinin çabası ve gelişmesiyle ölçülür. İki koşul birlikte aranır.", veri="Artışlar: Ada 5, Cem 28, Nil 18, Efe 24. Cem günlük tutmamıştır.", sonuc="Günlük tutanlar arasında en çok artış 24 puanla Efe'nindir.",
  uyaran="tablo", gorsel_islev="Puanlar ve günlük tutma durumu yalnız tablodadır.",
  g=lambda y: tb(y, "Ödül değerlendirme tablosu", ["Öğrenci", "İlk puan", "Son puan", "Çalışma günlüğü"], [["Ada", "85", "90", "Düzenli"], ["Cem", "40", "68", "Yok"], ["Nil", "62", "80", "Düzenli"], ["Efe", "48", "72", "Düzenli"]], [1, 1, 1, 1.3], C.KOYU)),
35: dict(karar="yenile", kurgu="KG18", baglam_alani="deneme yazısı için cümle", neden="14 ile aynı 'ayet neyi anlatıyor' işi; şıkları ilgisiz kavramlar", uyaran="metin",
  kok="Elif, deneme yazısında “Ecelin vaktini bilmememiz, ömrümüzü daha iyi değerlendirmemizi sağlar.” düşüncesini savunuyor.\n\n**Elif'in düşüncesini destekleyen cümle aşağıdakilerden hangisidir?**",
  **sec("C", "Son gününü bilmeyen insan, yapacağı iyiliği yarına bırakmaz.", [
    ("Dünyaya gelen her canlı, bir gün ölümü tadacaktır.", "Ecelle ilgili doğru bir bilgi seçer ama bilgi, vaktin bilinmemesinden söz etmez."),
    ("Bazı insanlar uzun, bazıları ise kısa bir ömür sürer.", "Ömrün süresini anlatan cümleyi, değerlendirilmesinin kanıtı sanır."),
    ("Hastalanan insan, iyileşmek için bir doktora başvurur.", "Sağlıkla ilgili bir tedbiri, ecelin gizli olmasının sonucu sayar.")]),
  ilke="Bir düşünceyi destekleyen cümle, düşüncedeki neden ile sonucu birbirine bağlamalıdır.", veri="Neden: ecelin vaktini bilmemek. Sonuç: ömrü iyi değerlendirmek. C cümlesinde ikisi de vardır: 'son gününü bilmeyen' ve 'yarına bırakmaz'.", sonuc="Destekleyen cümle C'dir."),
37: dict(karar="yenile", kurgu="KG7", baglam_alani="rızık kümeleri", neden="17 ile aynı '?' kutulu şema",
  kok="Rızkın Allah'ın verdiği nimetler olduğunu öğrenen bir sınıf, bu nimetlere ulaşmada insan emeğinin payını iki kümeyle gösterdi. Kesişim bölgesine, hem doğada hazır verilenlerin hem de insan emeğinin birlikte bulunduğu bir nimet yazılacak.\n\n**Kesişim bölgesine aşağıdakilerden hangisi yazılmalıdır?**",
  **sec("C", "Tarladan kaldırılan buğday", [
    ("Dağdan esen temiz rüzgâr", "Rüzgârın oluşmasında insan emeği yoktur; sol kümeye aittir."),
    ("Ezberlenen bir şiir", "Emekle kazanılan bir bilgidir; sağ kümedeki örneklerle aynı türdendir."),
    ("Gökten yağan yağmur", "Buğdayı büyüten yağmuru seçer ama yağmurda insan emeğinin payı yoktur.")]),
  ilke="Rızık Allah'ın nimetidir; bazı nimetlere emeksiz, bazılarına çalışarak ulaşırız.", veri="Buğday toprak, yağmur ve güneşle büyür; insan da sürer, eker ve biçer. İki özelliği birlikte taşır.", sonuc="Kesişim bölgesine tarladan kaldırılan buğday yazılır.",
  uyaran="şema", gorsel_islev="Kümelerin adı ve örnekleri yalnız şemadadır.",
  g=lambda y: venn(y, "Doğada hazır verilen", "Emekle ulaşılan", ["güneş ışığı", "soluduğumuz hava"], ["?"], ["öğrenilen bir dil", "kazanılan meslek becerisi"])),
38: dict(karar="yenile", kurgu="KG11", baglam_alani="ekmek dilimi deneyi", neden="yalnız puan toplama işlemi; kavramı ölçmüyor", tablo=None, uyaran="metin",
  kok="Sağlığı korumanın bir sorumluluk olduğunu öğrenen Ayşe, ellerini yıkamanın mikroplara karşı etkili bir tedbir olup olmadığını ekmek dilimleriyle sınamak istiyor. Dilimleri kapalı poşetlerde bekletip küflenmeyi gözleyecek.\n\n**Sonucun yalnız el yıkamaya bağlanabilmesi için Ayşe nasıl bir deney yapmalıdır?**",
  **sec("B", "Aynı ekmekten iki dilimin birine yıkanmış, ötekine kirli elle dokunup ikisini aynı dolapta bekletmelidir.", [
    ("Taze ekmeğe yıkanmış, bayat ekmeğe kirli elle dokunup ikisini aynı dolapta bekletmelidir.", "Ekmeğin tazeliğini de değiştirir; küflenmenin nedeni bayatlık olabilir."),
    ("Aynı ekmekten iki dilimin ikisine de kirli elle dokunup birini dolapta, ötekini sobanın yanında bekletmelidir.", "El temizliğini değil sıcaklığı değiştirir; el yıkamayla ilgili sonuç alamaz."),
    ("Aynı ekmekten iki dilime de yıkanmış elle dokunup ikisini aynı dolapta bekletmelidir.", "Karşılaştıracağı kirli el örneği kalmaz; tedbirin etkisini göremez.")]),
  ilke="Bir tedbirin etkisi, yalnız o tedbirin farklı olduğu iki durum karşılaştırılarak anlaşılır. Sağlığı korumak insanın sorumluluğudur.", veri="A'da ekmek de, C'de yer değişiyor ve el aynı kalıyor; D'de hiçbir fark yok. B'de tek fark elin temizliğidir.", sonuc="Doğru deney B'dir."),
46: dict(karar="yenile", kurgu="KG3", baglam_alani="robot yarışması", neden="23 ile aynı üç durum-üç kavram eşleştirmesi",
  kok="Bir robot takımının iki yarışma arasında yaşadıkları zaman çizelgesinde gösterilmiştir. Çizelgeyi inceleyen öğrenciler, takımın kasımdaki sonuçtan sonraki tutumunu kader inancı açısından değerlendirdi.\n\n**Takımın şubat ayındaki tutumuna en uygun düşünce aşağıdakilerden hangisidir?**",
  **sec("D", "Allah sebepler yaratmıştır; insan nedeni araştırıp üzerine düşeni yapmalıdır.", [
    ("Sonuç kaderde yazılıdır; bu yüzden robotu değiştirmek bir şeyi etkilemez.", "Kaderi çabasızlığa gerekçe yapar; takım şubatta sorunu gidermek için çalışmıştır."),
    ("Başarı insanın emeğine bağlıdır; Allah'ın takdiriyle bir ilgisi bulunmaz.", "Çabanın önemini görür ama insanın çabasını Allah'ın takdirinin dışında sayar."),
    ("Yarışmalarda sonucu şans belirler; takım yeni bir yarışmayı beklemelidir.", "Kasımdaki sonucu şanssızlığa bağlar; jüri notu nedenin pil yuvası olduğunu gösterir.")]),
  ilke="Kader inancı çalışmaya engel değildir. Allah her sonucu bir sebebe bağlamıştır; insan sebepleri araştırır, elinden geleni yapar, sonucu Allah'tan bekler.", veri="Kasımda durmanın nedeni gevşek pil yuvasıydı. Takım şubatta bu nedeni giderip robotu denedi, mayısta robot durmadan çalıştı.", sonuc="Takımın tutumu, sebebi araştırıp üzerine düşeni yapmaktır.",
  uyaran="zaman çizelgesi", gorsel_islev="Takımın kasımdan sonra ne yaptığı yalnız çizelgededir.",
  g=lambda y: zaman(y, "ROBOT TAKIMININ YILI", [("Kasım", "Robot 3. dakikada durdu. Jüri notu: “Pil yuvası gevşek.”"), ("Şubat", "Takım pil yuvasını sağlamlaştırdı, robotu günlerce denedi."), ("Mayıs", "Robot 10 dakika durmadan çalıştı. Takım üçüncü oldu.")])),
47: dict(karar="yenile", kurgu="KG15", baglam_alani="iki nimet hadisi", neden="31 ile aynı zaman kullanımı grafiği; en uzun sütunu okuma", gorsel=None, uyaran="metin",
  kok="“İki nimet vardır ki insanların çoğu bu konuda aldanmıştır: Sağlık ve boş vakit.” (Buhârî, Rikâk, 1)\n\n**Hadiste sözü edilen iki nimeti birlikte değerlendiren kişi aşağıdakilerden hangisidir?**",
  **sec("A", "Sağlığı yerindeyken boş günlerinde okuma yazma kursu veren emekli Nermin Hanım", [
    ("Tatil boyunca geceleri uyumadan ders çalışıp hastalanan Murat", "Zamanı kullandığını görür, sağlığını koruyamadığını atlar."),
    ("Hastalandıktan sonra dengeli beslenmeye ve spora başlayan Sevda Hanım", "Sağlığın değerini kaybettikten sonra anladığını, boş vakitten söz edilmediğini görmez."),
    ("Her gün düzenli spor yapıp kalan zamanını ekran başında geçiren Kaan", "Sağlığa gösterilen özeni yeterli bulur, boş vaktin boşa gittiğini atlar.")]),
  ilke="Sağlık ve boş vakit, elde varken değeri bilinip yararlı işlerde kullanılması gereken nimetlerdir.", veri="Murat sağlığını, Kaan vaktini, Sevda Hanım ise sağlıklı günlerini değerlendirememiştir. Nermin Hanım ikisini birlikte kullanmaktadır.", sonuc="İki nimeti birlikte değerlendiren Nermin Hanım'dır."),
}
O = {
1: on(kurgu="KG14", parts=[
  ("Şemadaki tanımların üstündeki boş kutulara uygun kavramları yazınız.", "Soldan sağa: ömür, ecel, rızık.", 6, (4, "Her doğru kavram 2 puandır; ömür ile eceli yer değiştirip rızkı doğru yazan cevap 2, iki kavramı doğru yazan cevap 4 puan alır.")),
  ("Ömür ile ecel arasındaki farkı, 1950'de doğup 2020'de vefat eden bir kişi üzerinden açıklayınız.", "Kişinin 1950'den 2020'ye kadar geçen 70 yılı ömrü, 2020'deki ölüm vakti ise ecelidir.", 4, (2, "Farkı tanımla yazıp örnekteki yıllara uygulamayan ya da yalnız birini gösteren cevap 2 puan alır."))]),
2: dict(karar="yenile", kurgu="KG15", baglam_alani="dalış öncesi kontrol", neden="T1 ile aynı kilitli-kilitsiz bisiklet olayı",
  kok="Dalgıç Sevgi Hanım, her dalıştan önce kontrol listesini doldurur ve “Allah'ım, sana güvendim.” diyerek suya girer.",
  parts=[
  ("Sevgi Hanım'ın davranışında tevekkülün iki yönünü gösteren birer örnek yazınız.", "Tedbir: tüpteki havayı ölçmesi, eş dalıcıyla dalması gibi. Güven: \"Allah'ım, sana güvendim.\" demesi.", 4, (2, "Yalnız tedbire ya da yalnız güvene örnek yazan cevap 2 puan alır.")),
  ("Listede yapılmayan işi belirleyip bu iş tamamlanmadan dalmanın tevekküle uygun olup olmadığını “Deveni bağla, sonra tevekkül et.” (Tirmizî, Kıyâmet, 60) hadisiyle açıklayınız.", "Maskenin denetlenmesi yapılmamış. Bu iş bitmeden dalmak uygun değildir; hadis önce tedbiri tamamlamayı, sonra güvenmeyi öğütler.", 6, (3, "Eksik işi bulup hadisteki sırayla açıklamayan ya da işi belirtmeden hadisi doğru yorumlayan cevap 3 puan alır."))],
  uyaran="belge", gorsel_islev="Yapılan ve yapılmayan işler yalnız listededir.",
  g=lambda y: tb(y, "Dalış öncesi kontrol listesi", ["İş", "Durum"], [["Tüpteki havayı ölçmek", "Yapıldı"], ["Hava ve akıntı raporuna bakmak", "Yapıldı"], ["Maskeyi denetlemek", "Yapılmadı"], ["Eş dalıcıyla buluşmak", "Yapıldı"]], [2, 1])),
3: on(kurgu="KG3", parts=[
  ("Ayetin anlattığı kavramı yazınız.", "Rızık.", 3, None),
  ("Ayetteki “bütün canlılar” ifadesinden yararlanarak insanın rızık konusundaki iki sorumluluğunu yazınız.", "Hayvanların yiyeceğini ve suyunu gözetmek, nimetleri israf etmeden paylaşmak; rızkını helal yoldan aramak vb.", 6, (3, "Yalnız bir sorumluluk yazan cevap 3 puan alır."))]),
4: on(kurgu="KG14", parts=[
  ("Aslı'nın yazdığı sekiz nimeti maddi rızık ve manevi rızık olarak iki gruba ayırınız.", "Maddi: ekmek, ev, giysi, sağlık. Manevi: bilgi, aile sevgisi, iman, huzur. (Sağlık manevi grupta da kabul edilir.)", 8, (4, "Her doğru yerleştirme 1 puandır; dört nimeti doğru yerleştiren cevap 4 puan alır.")),
  ("“Param olmadığına göre rızkım da yok.” diyen birine Aslı'nın listesinden iki örnekle cevap veriniz.", "Rızık yalnız para değildir. Sağlığın ve ailenin sevgisi de Allah'ın verdiği rızıktır.", 4, (2, "Rızkın paradan ibaret olmadığını yazıp listeden örnek vermeyen ya da bir örnek veren cevap 2 puan alır."))]),
5: on(kurgu="KG15", parts=[
  ("Tablodaki her kavram için uygun bir davranış örneği yazınız.", "Tevekkül: sınava çalışıp sonra dua etmek. Sağlığı koruma: düzenli uyumak. Ömrü değerlendirme: zamanını yararlı işlerle geçirmek. Rızık arama: helal yoldan çalışmak.", 8, (4, "Her uygun örnek 2 puandır; iki hücreyi doğru dolduran cevap 4 puan alır.")),
  ("Yazdığınız örneklerden birini, kavrama uymayan bir davranışa dönüştürüp neden uymadığını açıklayınız.", "Örneğin sınava çalışmadan yalnız dua etmek tevekkül değildir, çünkü tedbir ve çaba eksiktir.", 4, (2, "Uymayan davranışı yazıp nedenini belirtmeyen cevap 2 puan alır."))]),
6: dict(karar="yenile", kurgu="KG4", baglam_alani="dolandırıcı kazanç mesajı", neden="T27 ile birebir aynı kasksız bisiklet olayı",
  kok="Cem, telefonuna gelen mesajı annesine gösterip “Rızkım ayağıma geldi, bunu geri çevirmek nankörlük olur.” dedi.",
  parts=[
  ("Mesajdaki kazanç yolunun helal rızık aramaya uymadığını gösteren iki neden yazınız.", "Emek ve üretim yok; kazanç başka insanların parasına dayanıyor; kısa sürede kesin kazanç sözü verilerek insanlar aldatılıyor.", 4, (2, "Mesaja dayanan nedenlerden yalnız birini yazan cevap 2 puan alır.")),
  ("Cem'in rızık anlayışındaki yanlışlığı belirtip cümlesini düzelterek yeniden yazınız.", "Rızkı, nereden geldiğine bakmadan önüne çıkan her kazanç sanıyor. Doğrusu: \"Rızkı veren Allah'tır; ben onu helal yoldan ve emeğimle ararım.\"", 6, (3, "Yalnız yanlışlığı belirten ya da yalnız doğru cümleyi yazan cevap 3 puan alır."))],
  uyaran="belge", gorsel_islev="Kazanç vaadinin koşulları yalnız mesajdadır.",
  g=lambda y: svgyaz(y, C.sohbet([("Bilinmeyen numara", "Çalışmadan kazan! 500 TL gönder, iki arkadaşını da üye yap, bir haftada 5.000 TL al. Kazanç kesin!", "sol"), ("Bilinmeyen numara", "Üye yaptığın herkesin parasından pay alırsın.", "sol")], "Yeni mesaj"))),
7: on(kurgu="KG3", parts=[
  ("Hadisin verdiği temel mesajı bir cümleyle yazınız.", "Her hastalığın bir şifası vardır; bu yüzden umut kesilmemeli, tedavi aranmalıdır.", 3, (1, "Yalnız \"hastalık ve şifa\" yazıp tedavi aramaya değinmeyen cevap 1 puan alır.")),
  ("“Şifa Allah'tandır, doktora gitmeme gerek yok.” diyen bir hastaya, hadisi kullanarak yapacağınız iki öneriyi gerekçesiyle yazınız.", "Doktora başvurmalı, çünkü hadis hastalığın şifasının var edildiğini söyler ve onu aramak gerekir. Tedavi sürerken sabredip dua etmeli, çünkü şifayı veren Allah'tır.", 8, (4, "Gerekçesiyle bir öneri ya da gerekçesiz iki öneri yazan cevap 4 puan alır."))]),
8: dict(karar="yenile", kurgu="KG3", baglam_alani="deneme sınavı hata çözümlemesi", neden="T6 ile aynı üç aşamalı fidan görseli",
  kok="Derya, deneme sınavından düşük puan alınca “Şansım yoktu.” dedi. Öğretmeni, yanlışlarını nedenleriyle birlikte tabloya yazmasını istedi.",
  parts=[
  ("Derya'nın yanlışlarının en çok hangi nedenden kaynaklandığını sayısıyla yazınız.", "Konuyu tekrar etmemesinden; 9 yanlış.", 3, (1, "Nedeni yazıp yanlış sayısını belirtmeyen cevap 1 puan alır.")),
  ("“Şansım yoktu.” sözünün doğru olup olmadığını tablodaki verilerle değerlendiriniz.", "Doğru değildir. 20 yanlışın hepsinin çalışma, süre ve dikkatle ilgili bir nedeni var; bunlar Derya'nın çabasıyla değişebilir.", 5, (2, "\"Doğru değildir\" yazıp tablodan veri kullanmayan cevap 2 puan alır.")),
  ("Derya'nın bir sonraki deneme için yapabileceği iki işi, tablodaki nedenlere bağlayarak yazınız.", "Eksik konuları tekrar etmek (9 yanlış) ve süre tutarak soru çözmek (6 yanlış).", 4, (2, "Nedene bağlı bir iş ya da nedene bağlanmamış iki iş yazan cevap 2 puan alır."))],
  uyaran="tablo", gorsel_islev="Yanlışların sayısı ve nedeni yalnız tablodadır.",
  g=lambda y: tb(y, "Derya'nın yanlışları (toplam 20)", ["Neden", "Yanlış sayısı"], [["Konuyu tekrar etmedim.", "9"], ["Süre yetmedi.", "6"], ["Soruyu sonuna kadar okumadım.", "5"]], [2, 1])),
9: dict(karar="yenile", kurgu="KG15", baglam_alani="yemekhanede ekmek israfı", neden="T36 ile aynı uyku-hastalık grafiği",
  kok="Bir okulun yemekhanesinde beş gün boyunca çöpe atılan ekmek dilimleri sayıldı ve sonuçlar grafikle duyuruldu.",
  parts=[
  ("En çok ve en az ekmeğin atıldığı günleri belirleyip aralarındaki farkı hesaplayınız.", "En çok pazartesi (64), en az perşembe (22); fark 64 − 22 = 42 dilim.", 4, (2, "Günleri doğru bulup farkı yanlış hesaplayan ya da yazmayan cevap 2 puan alır.")),
  ("Ekmeğin çöpe atılmasını rızık kavramıyla ilişkilendirerek değerlendiriniz.", "Ekmek, Allah'ın verdiği ve birçok kişinin emeğiyle ulaşan bir rızıktır. Onu çöpe atmak nimeti ve emeği boşa harcamaktır.", 5, (2, "Yalnız \"israftır\" yazıp rızık ya da nimet kavramıyla ilişki kurmayan cevap 2 puan alır.")),
  ("Perşembe günkü duruma öteki günlerde de ulaşmak için uygulanabilir bir öneri yazınız.", "Ekmekleri yarım dilim hâlinde sunmak, isteyenin yeniden alması; artanları hayvanlar için toplamak vb.", 3, None)],
  uyaran="grafik", gorsel_islev="Günlere göre atılan ekmek sayısı yalnız grafiktedir.",
  g=lambda y: yatay(y, "Çöpe atılan ekmek (dilim)", [("Pazartesi", 64), ("Salı", 51), ("Çarşamba", 47), ("Perşembe", 22), ("Cuma", 38)])),
10: dict(karar="yenile", kurgu="KG4", baglam_alani="çığ uyarısı", neden="T41 ile birebir aynı işsiz kalan aile olayı",
  kok="Kayak merkezinde levhayı okuyan Onur, kapalı piste yönelip arkadaşına şöyle dedi: “Ecelim gelmediyse çığ düşse de bana bir şey olmaz.”",
  parts=[
  ("Onur'un düşüncesinin doğru olup olmadığını ecel ve tedbir kavramlarını kullanarak değerlendiriniz.", "Doğru değildir. Ecelin vaktini Allah bilir, insan bilmez. Bilmediği bir vakte dayanarak uyarıya uymamak tedbirsizliktir; insan canını korumakla sorumludur.", 6, (3, "Yalnız uyarıya uyması gerektiğini yazan ya da yalnız ecelin bilinmediğini belirten cevap 3 puan alır.")),
  ("Onur'un levhadaki bilgilere uygun, tevekkül anlayışını gösteren davranışını iki cümleyle yazınız.", "Kapalı piste girmez, görevlilerin gösterdiği açık pistte kayar. Tedbirini aldıktan sonra Allah'a güvenir.", 4, (2, "Yalnız açık pisti seçtiğini ya da yalnız Allah'a güvendiğini yazan cevap 2 puan alır."))],
  uyaran="belge", gorsel_islev="Tehlikenin düzeyi ve açık pist yalnız levhalardadır.",
  g=lambda y: levha(y, [("DİKKAT · ÇIĞ TEHLİKESİ", "Tehlike düzeyi 5 üzerinden 4. Kuzey pisti bugün kapalıdır."), ("AÇIK PİST", "Güney pisti 09.00-16.00 arasında görevli eşliğinde açıktır.")])),
11: on(kurgu="KG4", parts=[
  ("Batu'nun notlarından yanlış olanların numaralarını belirleyiniz.", "1 ve 3.", 4, (2, "Yanlış notlardan yalnız birini bulan cevap 2 puan alır.")),
  ("Yanlış notları doğru biçimde yeniden yazınız.", "1: Tevekkül, gerekli tedbirleri aldıktan sonra sonucu Allah'a bırakmaktır. 3: Tedavi olmak kadere karşı gelmek değildir; hasta tedavi olur, sabreder ve dua eder.", 8, (4, "İki nottan yalnız birini doğru düzelten cevap 4 puan alır."))]),
12: on(kurgu="KG12", parts=[
  ("Mumun erimiş kısmının, kalan kısmının ve sönmesinin ömürle ilgili neye benzetilebileceğini yazınız.", "Erimiş kısım ömrün geçen bölümü, kalan kısım ömrün geri kalanı, mumun sönmesi eceldir.", 6, (4, "Her doğru karşılık 2 puandır; iki karşılığı yazan cevap 4 puan alır.")),
  ("Bu benzetmenin bir yönden eksik kaldığını, “kalan kısım” üzerinden açıklayınız.", "Mumun kalan boyu görülüp ölçülebilir; insan ise ömrünün ne kadar kaldığını bilemez.", 4, (2, "\"İnsan mum değildir\" gibi, kalan sürenin bilinmemesine değinmeyen bir fark yazan cevap 1 değil 2 puan alır; fark hiç yoksa puan verilmez.")),
  ("İnsanın kalan ömrünü bilmemesinin davranışlarına nasıl yansıması gerektiğini bir örnekle açıklayınız.", "İyiliği ertelememelidir. Örneğin kırdığı arkadaşından özür dilemeyi başka bir güne bırakmaz.", 4, (2, "Zamanını değerlendirmesi gerektiğini yazıp örnek vermeyen cevap 2 puan alır."))]),
13: on(kurgu="KG1", parts=[
  ("Her ayetin hangi kavramla ilgili olduğunu, ayetten bir ifadeyle göstererek yazınız.", "I: ecel (\"belli bir vakte bağlanmıştır\"). II: tevekkül (\"Karar verdin mi Allah'a güven\").", 6, (3, "Kavramlardan yalnız birini ifadesiyle ya da ikisini ifade göstermeden yazan cevap 3 puan alır.")),
  ("Ecelin Allah tarafından belirlenmiş olmasının insanın karar verip çalışmasına engel olmadığını II. ayetten yararlanarak açıklayınız.", "II. ayet önce karar vermeyi, sonra Allah'a güvenmeyi ister. İnsan elinden geleni yapar; yaşam ve ölümün takdiri Allah'a aittir.", 6, (3, "\"Engel değildir\" yazıp II. ayetteki karar verme ifadesini kullanmayan cevap 3 puan alır."))]),
14: dict(karar="yenile", kurgu="KG8", baglam_alani="ertelenen işler listesi", neden="T13 ile birebir aynı iki yıllık tarla olayı",
  kok="Murat, telefonundaki yapılacaklar listesini açınca bazı işleri haftalardır ertelediğini gördü.",
  parts=[
  ("Listede en uzun süredir ertelenen işi yazınız.", "Dedesini aramak; 6 haftadır ertelenmiş.", 2, None),
  ("Murat'ın bu işi ertelemesini, ecelin vaktinin bilinmemesiyle ilişkilendirerek değerlendiriniz.", "Doğru değildir. Kimse kendisinin ya da yakınının ne kadar yaşayacağını bilmez; ertelediği aramayı yapma fırsatı bir daha bulunmayabilir.", 6, (3, "Ertelemenin yanlış olduğunu yazıp ecelin bilinmemesine bağlamayan cevap 3 puan alır.")),
  ("Listedeki işlerden bugün yapılması gereken ikisini seçip seçiminizin nedenini yazınız.", "Dedesini aramak ve Eren'den özür dilemek; ikisi de insanları ilgilendirir ve gecikince telafisi zorlaşır. (Gerekçeli başka seçimler kabul edilir.)", 4, (2, "İki iş seçip neden yazmayan cevap 2 puan alır."))],
  uyaran="belge", gorsel_islev="İşler ve erteleme süreleri yalnız listededir.",
  g=lambda y: tb(y, "Yapılacaklar", ["İş", "Kaç haftadır erteleniyor?"], [["Oyunun yeni sürümünü indirmek", "1"], ["Kırdığım için Eren'den özür dilemek", "4"], ["Dedemi arayıp hâlini sormak", "6"], ["Odamdaki rafı düzenlemek", "2"]], [2, 1.2])),
15: on(kurgu="KG4", parts=[
  ("Kaderle ilgili toplumda görülen iki farklı yanlış anlayışı, birer sözle örnekleyiniz.", "\"Başaramadım, kaderim böyleymiş.\" (çabayı bırakma); \"Ne olacaksa olur, kemer takmam.\" (tedbiri bırakma) vb.", 6, (3, "Bir örnek yazan ya da aynı yanlışı iki kez örnekleyen cevap 3 puan alır.")),
  ("Yazdığınız sözlerden birini doğru kader anlayışına göre düzelterek nedenini açıklayınız.", "\"Bu kez başaramadım; eksiğimi çalışıp yeniden deneyeceğim, sonucu Allah'a bırakacağım.\" Çünkü insan çabasından sorumludur, kader çabasızlığın bahanesi değildir.", 6, (3, "Sözü düzeltip nedenini yazmayan cevap 3 puan alır."))]),
}
O[12]["parts"][1] = (O[12]["parts"][1][0], O[12]["parts"][1][1], 4, (2, "Benzetmenin eksik olduğunu yazıp kalan sürenin bilinmemesine değinmeyen, başka bir gerçek fark gösteren cevap 2 puan alır."))
BT = [2, 27, 30, 36]
T[49] = on(**sec("C", "Şansım yoktu.", [
    ("Sorular çok zordu.", "Sınavla ilgili bir değerlendirmeyi kader anlayışı sanır."),
    ("Konulara çalışmadım.", "Kendi sorumluluğunu kabul eden yanıtı seçer; bu söz kadere sığınmak değildir."),
    ("Sürem yetmedi.", "Süreyi iyi kullanamamak düzeltilebilir bir eksiktir, kaderle ilgili bir yanılgı değildir.")]),
  kok="Bir sınıfta, sınavdan düşük not alan öğrencilere başarısızlıklarının nedeni soruldu ve yanıtlar sınıf panosundaki grafikte gösterildi.\n\n**Grafikteki yanıtlardan hangisi, kaderle ilgili yanlış bir anlayışı yansıtmaktadır?**",
  ilke="Başarı ve başarısızlık insanın çabasıyla ilişkilidir; sonucu şansa bağlamak sorumluluktan kaçmaktır.", veri="Zorluk, çalışmamak ve süre, üzerinde düşünülüp çözülebilecek nedenlerdir. 'Şansım yoktu' yanıtı çabayla ilgili bir neden göstermez.", sonuc="Yanlış anlayışı yansıtan yanıt 'Şansım yoktu.' olur.",
  g=lambda y: yatay(y, "Düşük notun nedeni (öğrenci sayısı)", [("Konulara çalışmadım.", 11), ("Sürem yetmedi.", 5), ("Şansım yoktu.", 4), ("Sorular çok zordu.", 3)]))
for k, v in {
 3: "Birinci sofrada sebze, meyve ve su; ikincisinde cips, gazlı içecek ve dondurma vardır. Hemşire nimeti korumayı sorumluluk saymıştır.",
 5: "Kitap, defter ve saat alt basamaklarda, kupa en üsttedir. Kupaya ancak okuyup not tutarak ve zamanı kullanarak çıkılır.",
 15: "Ayet yalnız insanlardan değil 'bütün canlılardan' söz eder. Nisa da bu yüzden sokak hayvanlarını beslemeye çağırır; insan rızkın ulaşmasına aracı olur.",
 19: "Üçüncü kart, ecel belli olduğu için tedbiri gereksiz sayıyor. Öteki kartlar ecel ve ömrü doğru tanımlıyor.",
 21: "Kemal Bey arılara özen göstermiş, balı hilesiz satmıştır. Satışlar dört ayda 20'den 70 kavanoza çıkmıştır.",
 33: "Birinci yolda Selin eksiklerini belirleyip ücretsiz kaynaklarla planlı biçimde çalışıyor. İkinci yolda ise kaderini bahane edip bırakıyor.",
 43: "Yusuf Usta erkenden kalkıp hamur yoğuruyor, akşam kalan ekmekleri dağıtıyor. Kartta zengin olacağına ilişkin bir bilgi yoktur.",
 44: "İlk üç satırda örnek, kavramın gereğini gösteriyor. Dördüncü satırda ömrü değerlendirmenin karşısına zamanı boşa geçirmek yazılmıştır.",
 48: "Ali sonucu şansa bağlıyor. Öğretmen ise hazırlığını soruyor; yani sonucun, gösterilen çabayla ilişkili olduğunu düşünüyor.",
}.items(): T[k]["veri"] = v
