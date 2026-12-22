# Din 8 · 8.1.5 · yama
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
def harita(y):
    o = '<rect x="4" y="4" width="412" height="262" fill="#f3e6c4" stroke="#8a7a50" stroke-width="2"/>'
    o += '<path d="M4 4H416V52Q330 78 250 70Q150 60 90 84Q40 92 4 80Z" fill="#a9d3ea" stroke="#4f8fb0"/>'
    o += '<path d="M176 128L236 266H262L214 128Q196 112 176 128Z" fill="#a9d3ea" stroke="#4f8fb0"/><path d="M262 266L318 132L330 134L292 266Z" fill="#a9d3ea" stroke="#4f8fb0"/>'
    o += '<path d="M96 88Q110 150 88 200T100 266" fill="none" stroke="#4f8fb0" stroke-width="6"/>'
    o += C.t(200, 40, "AKDENİZ", 13, b=True, c="#1f5f80") + C.t(48, 236, "Nil", 12, b=True, c="#1f5f80") + '<path d="M60 232H88" stroke="#1f5f80"/>'
    for cx, cy, ad, ax, ay in ((124, 122, "MISIR", 142, 112), (262, 196, "TUR", 262, 184), (364, 176, "MEDYEN", 364, 164)):
        o += f'<circle cx="{cx}" cy="{cy}" r="6" fill="{C.KIR}" stroke="#fff" stroke-width="2"/>' + C.t(ax, ay, ad, 13, b=True, c=C.KOYU)
    o += C.t(262, 104, "Sina Yarımadası", 11.5) + '<path d="M392 118V86M385 95L392 84L399 95" fill="none" stroke="#1d2a33" stroke-width="2"/>' + C.t(392, 132, "K", 12, b=True)
    svgyaz(y, C.svg(420, 270, o))
def deniz(y):
    o = '<rect x="4" y="30" width="110" height="110" fill="#a9d3ea" stroke="#4f8fb0"/>' + C.t(59, 90, "Deniz", 14, b=True, c="#1f5f80")
    o += '<rect x="114" y="30" width="302" height="110" fill="#f3e6c4" stroke="#8a7a50"/>'
    o += '<rect x="130" y="62" width="112" height="46" rx="8" fill="#fff" stroke="#0e5a5e" stroke-width="2"/>' + C.t(186, 82, "Hz. Musa ve", 12, b=True) + C.t(186, 98, "İsrailoğulları", 12, b=True)
    o += '<rect x="296" y="62" width="112" height="46" rx="8" fill="#fff" stroke="#b2432f" stroke-width="2"/>' + C.t(352, 82, "Firavun'un", 12, b=True) + C.t(352, 98, "ordusu", 12, b=True)
    o += '<path d="M292 85H250M260 78L249 85L260 92" fill="none" stroke="#b2432f" stroke-width="2.5"/>' + C.t(210, 20, "Kaçışın son noktası (yukarıdan çizim)", 13, b=True, c=C.KOYU)
    svgyaz(y, C.svg(420, 146, o))
BT = [2, 9, 15, 44, 45]
BO = []
T = {
1: on(dict(A="Ayetteki 'sana döndüreceğiz' sözünü okumaz, annesinin onu bir daha görmediğini sanır.", C="Sepeti Firavun'un ailesinin bulmasını, annesinin amacı sanır.", D="'Peygamber yapacağız' sözündeki gelecek zamanı fark etmez."),
  veri="Ayette anneye, korktuğunda çocuğu suya bırakması bildiriliyor ve onun kendisine döndürüleceği haber veriliyor. Amaç, bebeği Firavun'un zulmünden korumaktır."),
3: on(dict(B="Tur'daki görevlendirmeyi, sarayda geçen çocukluktan önceye yerleştirir.", C="Medyen'e gidişi, Mısır'da büyümesinden önceye alır.", D="Medyen ile Tur Dağı'nda yaşananların sırasını birbiriyle değiştirir."),
  veri="Şemada I Mısır sarayı, II Medyen kuyusu, III Tur Dağı'dır. Hz. Musa sarayda büyümüş, Medyen'de iki kıza yardım etmiş, Tur'da peygamberlikle görevlendirilmiştir."),
4: on(**sec("B", "Yaşlı komşusunun torbalarını, ondan bir karşılık beklemeden evine taşıyan Can", [
    ("Otobüste ayakta kalan yaşlı yolcuyu görüp başka birinin yer vermesini bekleyen Ece", "İhtiyacı fark etmesini yeterli görür; Ece yardımı başkasına bırakıyor."),
    ("Arkadaşının ödevine yardım edip bunun karşılığında ondan harçlık isteyen Murat", "Yardım edilmesine bakar, karşılık istendiğini gözden kaçırır."),
    ("Sınıfı topladıktan sonra öğretmeninin herkesin önünde kendisini övmesini bekleyen Selin", "İyi davranışı görür, övgü beklentisinin de bir karşılık olduğunu atlar.")]),
  veri="Hz. Musa çobanlar çekilmeden bekleyen iki kızın hayvanlarını sulamış, onlardan bir şey istememiş ve gölgeye çekilip yalnız Allah'a dua etmiştir."),
5: on(dict(A="Hz. Nuh'un gemisinin oturduğu dağı, Hz. Musa'nın görevlendirildiği yer sanır.", B="İlk vahyin Hz. Muhammed'e geldiği dağı seçer; karttaki yer Sina'dadır.", C="Müslümanların Medine yakınında savaştığı dağı, bu kıssayla karıştırır."),
  veri="Kartta yer Sina Yarımadası'ndadır; Hz. Musa orada uzakta bir ateş görmüş, Allah ona seslenmiş ve onu peygamberlikle görevlendirmiştir."),
7: on(dict(A="İki kitabı doğru bulur ama N'yi başa, L'yi sona yazar.", B="Zaman şeridinin ilk sırasındaki K kitabını L sanır.", D="N yerine üçüncü sıradaki M kitabını seçer."),
  veri="Şeritte K Hz. Musa'ya, L Hz. Davud'a, M Hz. İsa'ya, N Hz. Muhammed'e verilmiştir. Mezmurlar diye bilinen L Zebur, son kitap N Kur'an-ı Kerim'dir."),
8: on(dict(A="Hz. Musa'dan hemen sonrakini değil, şeridin sonundaki peygamberi seçer.", B="Hemen önceki yerine iki sıra önceki 'gemi ve tufan' ipucunu alır.", D="Önceki ile sonraki peygamberin yerini karıştırır."),
  veri="3. noktadaki 'Kâbe'yi oğluyla inşa etti' ipucu Hz. İbrahim'i, 5. noktadaki 'kendisine İncil verildi' ipucu Hz. İsa'yı gösterir. Hz. Musa bu ikisinin arasındadır."),
10: on(dict(A="Yardımı bulur, ücret karşılığı çobanlığın geçim emeği olduğunu atlar.", B="Çobanlığı bulur, kuyu başındaki yardımı ihtiyaç sahibine destek saymaz.", D="Tur Dağı'nda gerçekleşen vahyi, Medyen'deki kuyuya yerleştirir."),
  veri="Şeritte iki kızın hayvanlarını sulaması (I) ve ücret karşılığı çobanlık yapması (II) yazıyor. Medyen'de kitap verildiğine ilişkin bir bilgi yoktur (III)."),
11: on(**sec("A", "Allah'ın mesajını Firavun'a anlaşılır biçimde iletmeye", [
    ("Medyen'de kızların babasının sürüsüne bakmaya", "Hayatındaki daha önceki bir işi seçer; dua konuşmayla ilgilidir."),
    ("İsrailoğullarını denizden karşı kıyıya geçirmeye", "Daha sonra yaşanan bir olayı seçer; duada anlaşılmak isteniyor."),
    ("Tur Dağı'nda kendisine verilen levhaları okumaya", "Görevle ilgili başka bir olaya gider, 'sözümü iyi anlasınlar' ifadesini atlar.")]),
  veri="Dua, Firavun'a gitme görevinden sonra edilmiştir. 'Dilimin düğümünü çöz ki sözümü iyi anlasınlar' sözü, anlatma işine hazırlandığını gösterir."),
12: on(**sec("D", "Doğruya çağrı, karşıdaki kişi azgın olsa bile yumuşak bir dille yapılmalıdır.", [
    ("Firavun'a gitme görevi yalnız Hz. Musa'ya verilmiş, Hz. Harun Mısır'da kalmıştır.", "Kökte iki kardeşin birlikte gönderildiğini gözden kaçırır."),
    ("Azgın bir kişinin öğüt dinlemesi beklenmediği için onunla konuşulmamalıdır.", "'Belki öğüt dinler' ifadesindeki umudu okumaz."),
    ("Güçlü bir yöneticiye karşı sert bir dil kullanmak, sözün etkisini artırır.", "Firavun'un azgınlığını sertliğe gerekçe yapar; ayet yumuşak söz istiyor.")]),
  veri="Ayette hem Firavun'un azdığı hem de ona yumuşak söz söylenmesi gerektiği bildiriliyor. Demek ki karşıdakinin tutumu, kullanılacak dili sertleştirmez."),
13: on(dict(A="Son peygamber olan Hz. Muhammed'in unvanını seçer.", B="Allah'ın dostu anlamındaki, Hz. İbrahim'e ait lakabı yazar.", C="İnsanlığın atası sayılan Hz. Âdem'in unvanını seçer."),
  veri="Soruda lakabın nedeni verilmiştir: Allah onunla aracısız konuşmuştur. Kelîm 'kendisiyle konuşulan', Kelîmullah 'Allah'ın kendisiyle konuştuğu kişi' demektir."),
14: on(**sec("C", "Annesi onu bir sandıkla suya bırakır, sandığı Firavun'un ailesi bulur.", [
    ("Hz. Musa Tur Dağı'na gider, Allah onu peygamberlikle görevlendirir.", "Yetişkinlikte yaşanan bir olayı, bebeklik olaylarının arasına koyar."),
    ("Hz. Musa Medyen'e gider, iki kızın sürüsünü suladıktan sonra çobanlık yapar.", "Saraydan ayrıldıktan sonraki dönemi, sarayda büyümeden önceye alır."),
    ("Hz. Musa İsrailoğullarını Mısır'dan çıkarır, Firavun peşlerine düşer.", "Kıssanın sonundaki çıkışı, başındaki boş kutuya yazar.")]),
  veri="İlk kutuda erkek çocukların öldürüldüğü, son kutuda Hz. Musa'nın sarayda büyüdüğü yazıyor. Aradaki olay, bebeğin saraya nasıl ulaştığını açıklamalıdır."),
17: on(**sec("B", "Arda ve Zeynep'in sözleri kıssaya uygundur; Kaan'ın görüşü ise bu örnekle çelişmektedir.", [
    ("Kaan'ın görüşü kıssaya uygundur; Hz. Musa bu yüzden görevini kardeşine bırakmıştır.", "Yardımcı istemeyi görevi bırakmak sanır."),
    ("Zeynep'in sözü kıssaya uymaz; Hz. Musa görevini tek başına yürütmüştür.", "Hz. Harun'un yardımcı olarak istendiğini gözden kaçırır."),
    ("Üç öğrencinin sözü de aynı düşünceyi, zorluğun görevi engellediğini anlatır.", "Kaan'ın görüşünü bütün gruba geneller, ilk iki mesajı okumaz.")]),
  kok="Hz. Musa konulu proje hazırlayan üç öğrenci, akşam proje grubunda zorluklarla başa çıkma üzerine yazıştı.\n\n**Proje grubundaki yazışmayla ilgili aşağıdaki değerlendirmelerden hangisi doğrudur?**",
  veri="Arda, Hz. Musa'nın görevden vazgeçmediğini; Zeynep, Allah'tan yardım dileyip kardeşini yardımcı istediğini söylüyor. Kaan ise zorluğu olanın görev almaması gerektiğini savunuyor."),
18: on(dict(A="Hz. Musa'nın Hz. İsa'dan önce geldiğini bilmez, III'e D der.", C="Hz. Harun'un yardımcı olduğunu bilmez, II'ye Y der.", D="Tevrat'ın Hz. Musa'ya verildiğini yanlış sayar, I'e Y der."),
  veri="I doğru, II doğru, III yanlıştır; Hz. Musa Hz. İsa'dan önce gönderilmiştir. Ağaçta D-D-Y yolu izlenince 2 numaralı çıkışa ulaşılır."),
21: on(**sec("C", "Onunla sakin bir yerde konuşup davranışlarının sınıfı nasıl etkilediğini anlatmak", [
    ("Üzülmesin diye davranışlarını görmezden gelip konuşmayı sonraki aya bırakmak", "Yumuşak olmayı uyarmaktan vazgeçmek sanır; emir 'söyleyin' diyor."),
    ("Bütün sınıfın önünde hatalarını sıralayıp ondan hemen özür dilemesini istemek", "Uyarmayı yeterli görür, kişiyi utandıran biçimi yumuşak söz sayar."),
    ("Kendisine nasıl davranıyorsa ona da öyle davranıp hatasını anlamasını beklemek", "Kabalığa kabalıkla karşılık verir; emirde ise yumuşaklık isteniyor.")]),
  veri="Emirde iki yön var: söylemek ve yumuşak söylemek. Görmezden gelmek birinciyi, sınıf önünde azarlamak ve kabalık ise ikinciyi yok sayar."),
25: on(**sec("D", "“Sonra” yerine “önce”, “İncil” yerine “Tevrat” yazılmalıdır.", [
    ("Yalnız “İncil” yerine “Zebur” yazılmalıdır.", "Zebur'un Hz. Davud'a verildiğini bilmez, sıralama hatasını da görmez."),
    ("Yalnız “İncil” yerine “Tevrat” yazılmalıdır.", "Kitap hatasını düzeltir, Hz. Musa'nın daha önce geldiğini atlar."),
    ("Yalnız “sonra” yerine “önce” yazılmalı, “İncil” kalmalıdır.", "Sıralama hatasını düzeltir, İncil'in Hz. İsa'ya verildiğini atlar.")]),
  veri="Hz. Muhammed son peygamberdir, Hz. Musa ondan önce gönderilmiştir. İncil Hz. İsa'ya, Tevrat Hz. Musa'ya verilmiştir. Cümlede iki hata vardır."),
26: on(dict(B="Ailesi için ateş getirmek istediğini görür, Allah'ın ona seslendiğini atlar.", C="Ateşe yaklaşmasının nedenini okumaz; o yalnız ateş ve yol bilgisi arıyordu.", D="I ve II'yi doğrular, III'ü destekleyen bir bilgi bulunmadığını fark etmez."),
  veri="Hz. Musa ailesine ateş getirmek ve yol sormak için gitmiştir (I). Allah ona orada seslenmiştir (II). Söylediği sözler, olacakları önceden bilmediğini gösterir (III)."),
27: on(dict(B="Medyen'de anlaşmanın en kısa süresi olan 8 yılı alır.", C="Yalnız Tur'daki geceleri toplar, Medyen yıllarını eklemez.", D="8 yılı alır, Tur'daki süreye eklenen 10 geceyi unutur."),
  veri="Medyen'de en uzun süre 10 yıldır. Tur'da 30 geceye 10 gece eklenmiş, toplam 40 gece olmuştur. 10 + 40 = 50."),
28: on(**sec("B", "Sihri iyi bilen kişiler, gördüklerinin sihir olmadığını ayırt edebilmiştir.", [
    ("Sihirbazlar, Firavun'un gücünden korktukları için inanmış gibi görünmüştür.", "Tehdidin iman etmeleri yüzünden yapıldığını gözden kaçırır."),
    ("Hz. Musa, sihri onlardan daha iyi bildiği için karşılaşmayı kazanmıştır.", "Mucizeyi daha üstün bir sihir sanır."),
    ("Sihirbazlar, Firavun'un vereceği ödülü almak için Hz. Musa'ya inanmıştır.", "Ödül sözünü iman etmelerinin nedeni sayar; Firavun onları tehdit etmiştir.")]),
  kok="Firavun, Hz. Musa'ya karşı ülkenin en usta sihirbazlarını toplamıştı. Ancak sihirbazlar, Hz. Musa'nın gösterdiğinin sihir olmadığını anlayınca Firavun'un tehditlerine rağmen iman ettiler. Tarih öğretmeni bu olayı anlatırken “Gerçeği, o alanı iyi bilenler fark eder.” dedi.\n\n**Öğretmenin bu sözünü destekleyen açıklama aşağıdakilerden hangisidir?**",
  veri="Karşılaşmaya gelenler ülkenin en usta sihirbazlarıdır. Kendi işlerini iyi bildikleri için gördüklerinin sihir olmadığını ilk onlar anlamış ve tehdide rağmen iman etmiştir."),
29: on(dict(A="Efe'nin Tevrat'ı Hz. Muhammed'e indirilen son kitap saymasını doğru bulur.", B="Işıl'ı bulur, Tevrat'ın ilahi kitaplardan olduğunu söyleyen Burak'ı atlar.", D="Efe'nin sözündeki iki yanlışı görmez, üçünü birden onaylar."),
  veri="Işıl levhaları Tevrat'la ilişkilendiriyor, Burak Tevrat'ın ilahi kitap olduğunu söylüyor. Efe ise onu Hz. Muhammed'e indirilen son kitap sanıyor; son kitap Kur'an'dır."),
30: on(**sec("B", "Hz. Musa İsrailoğullarını Mısır'dan çıkarır, Firavun peşlerine düşer.", [
    ("Hz. Musa Medyen'e gider, orada yıllarca çobanlık yapar.", "Peygamberlikten önceki bir dönemi, tebliğden sonraya yerleştirir."),
    ("Annesi Hz. Musa'yı suya bırakır, onu Firavun'un ailesi bulur.", "Bebeklik olayını, Firavun'la yaşanan mücadelenin arasına koyar."),
    ("Firavun Hz. Musa'nın davetini kabul eder, zulmüne son verir.", "Önceki kutudaki 'inanmaz' ve sonraki 'boğulur' bilgileriyle çelişen adımı seçer.")]),
  veri="Boş adımdan önce Firavun zulmü artırıyor, sonra ordusuyla denizde boğuluyor. Denize ulaşması için İsrailoğullarının çıkışı ve Firavun'un takibi gerekir."),
31: on(**sec("D", "Birinci tutum; peygamberler insanları tevhide çağırmakla görevlidir.", [
    ("Birinci tutum; Hz. Musa halkını cezalandırmak için fırsat arıyordu.", "Doğru tutumu bulur, uyarmanın amacını ceza vermek sanır."),
    ("İkinci tutum; peygamberler yalnız kendi davranışlarından sorumludur.", "Peygamberlerin tebliğ görevini hesaba katmaz."),
    ("İkinci tutum; olay Hz. Musa orada yokken yaşanmıştır.", "Olay sırasında bulunmamayı, uyarma görevini kaldıran bir neden sayar.")]),
  veri="Birinci tutumda Hz. Musa halkını yeniden tek Allah'a inanmaya çağırıyor, ikincisinde ilgilenmiyor. Tebliğ görevi birincisini gerektirir."),
32: on(**sec("A", "İyiliğinin karşılığını insanlardan değil Allah'tan beklemesi", [
    ("Yaptığı işin ücretini kızların babasından istemesi", "'Hayır' sözcüğünü ücret sanır; dua Allah'a yöneliktir."),
    ("Yardım ettiği için kendisini öteki çobanlardan üstün görmesi", "'Muhtacım' sözündeki alçakgönüllülüğü okumaz."),
    ("Medyen'den ayrılıp Mısır'daki saraya dönmek istemesi", "Duaya, içinde bulunmayan bir dönüş isteği ekler.")]),
  veri="Hz. Musa hayvanları suladıktan sonra kızlardan bir şey istemiyor, gölgeye çekiliyor ve 'bana indireceğin hayra muhtacım' diyerek yalnız Allah'a yöneliyor."),
34: on(**sec("A", "Mecliste konuşacak olan Elif'in, hazırlanıp Allah'tan kolaylık dileyerek görevini yapması", [
    ("Heyecanlanan Ahmet'in, dua edip konuşma görevini arkadaşına devretmesi", "Dua edilmesine bakar, görevin bırakıldığını atlar."),
    ("Temsilci seçilen Ozan'ın, kimseden görüş ve yardım almadan bütün işleri yapması", "Görevi üstlenmesini yeterli görür; Hz. Musa ise yardım istemiştir."),
    ("Sunumu olan Merve'nin, hazırlık yapmayıp yalnız dua ederek sahneye çıkması", "Duayı hazırlığın yerine koyar; Hz. Musa görevi için çaba da göstermiştir.")]),
  veri="Hz. Musa görevi bırakmıyor, onu daha iyi yapabilmek için Allah'tan yardım istiyor. Elif de hem hazırlanıyor hem dua ediyor hem görevini yapıyor."),
36: on(**sec("C", "Hz. Musa, görevinden önce farklı ortamlarda emek ve zorlukla olgunlaşmıştır.", [
    ("Hz. Musa, Medyen'de çobanlık yaparken peygamberlikle görevlendirilmiştir.", "İkinci durakla üçüncü durağın bilgisini birleştirir."),
    ("Hz. Musa, saraydan ayrıldıktan sonra da geçimini saraydan sağlamıştır.", "Medyen'de ücretle çobanlık yaptığını okumaz."),
    ("Hz. Musa, İsrailoğullarına yapılan zulmü ilk kez Tur Dağı'nda öğrenmiştir.", "Birinci durakta zulmü gördüğünün yazdığını atlar.")]),
  veri="Kartta sarayda zulmü gördüğü, Medyen'de yıllarca alın teriyle geçindiği, sonra Tur'da görevlendirildiği yazıyor. Görevden önce iki farklı yaşam deneyimi vardır."),
38: on(dict(A="Kuyu başındaki yardımın karşılıksız olduğunu gözden kaçırır.", B="Yumuşak sözün nazik dille ilgisini kuramaz.", C="Yardımcı istemenin iş birliği olduğunu görmez."),
  veri="Dördüncü satırda Hz. Musa zulüm gören İsrailoğullarının yanındadır. Karşısındaki 'güçlünün tarafını tutmak' dersi bu davranışın tersidir."),
39: on(dict(A="Hz. İsa'yı Hz. Musa'dan önce sayar, ilk insan Hz. Âdem'i sonraya yazar.", B="Kâbe'yi inşa eden Hz. İbrahim'in daha önce yaşadığını bilmez.", D="Tufan dönemindeki Hz. Nuh'u sonraya, Hz. İsa'yı önceye alır."),
  veri="Notlardan sıra şöyle kurulur: Hz. Âdem, Hz. Nuh, Hz. İbrahim, Hz. Musa, Hz. İsa, Hz. Muhammed. Hz. Musa'dan önce üç, sonra iki peygamber vardır."),
42: on(dict(A="Peygamberlerin yalnız kendi dönemlerine örnek olduğunu sanır.", C="Yiğit'i bulur, Ada'nın 'yalnızca kendi dönemindeki' sınırlamasını fark etmez.", D="Ada'nın görüşünün öteki iki görüşle çeliştiğini görmez."),
  veri="Mina haksızlığa karşı susmamayı, Yiğit iş birliğini öğreniyor. Ada ise kıssanın bugünkü insanlar için örnek olmadığını söylüyor; oysa ilk iki öğrenci bugün için ders çıkarmıştır."),
46: on(dict(A="Annesinin onu suya bıraktığı bilgisini yanlış sayar.", B="Medyen'deki çobanlık dönemini bilmez, cümleyi yanlış sanır.", D="Hz. Harun'un görevde ona yardımcı olduğunu bilmez."),
  veri="IV. cümle Tevrat'ın Medyen'deki kuyunun başında indirildiğini söylüyor. Kuyu, iki kıza yardım ettiği yerdir; Tevrat ona Tur'da verilmiştir."),
48: on(**sec("D", "Yardımcı istemek, görevi daha iyi yapmayı amaçlayan bir tutumdur.", [
    ("Yardımcı istemek, görevin sorumluluğunu başkasına bırakmaktır.", "Hz. Musa'nın görevi sürdürdüğünü gözden kaçırır."),
    ("Yardımcı olarak seçilen kişi, görevi verenden daha üstündür.", "İyi konuşmayı üstünlük sayar; metinde böyle bir karşılaştırma yok."),
    ("Eksiğini gören kişi, onu giderene kadar görev almamalıdır.", "Hz. Musa'nın görevi ertelemeyip destek istediğini görmez.")]),
  kok="Firavun'a gitmekle görevlendirilen Hz. Musa, sözünü daha iyi anlatabilmek için kardeşi Hz. Harun'un kendisine yardımcı verilmesini Allah'tan istemiştir. Bir öğrenci bu olaydan “Kendi eksiğini bilmek zayıflık değil, olgunluktur.” sonucunu çıkarmıştır.\n\n**Öğrencinin bu sonuca ulaşırken dayandığı düşünce aşağıdakilerden hangisidir?**",
  veri="Hz. Musa görevi bırakmak için değil, sözünü daha iyi anlatmak için yardımcı istiyor. Eksiğini bilmesi, göreve uygun bir çözüm bulmasını sağlamıştır."),
49: on(**sec("C", "Tevekkül", [("Kısmet", "Olacakları talihe bağlayan bir anlayışı, Allah'ın sözüne güvenmekle karıştırır."), ("Ecel", "Çocuğun tehlikede olmasından ölüm vaktini düşünür."), ("Rızık", "'Emzir' sözcüğüne bakıp beslenmeyle ilgili kavramı seçer.")]),
  veri="Anneden, gerekeni yaptıktan sonra korkmaması ve üzülmemesi isteniyor; çocuğun geri döndürüleceği bildiriliyor. Elinden geleni yapıp Allah'a güvenmek tevekküldür."),
50: on(dict(A="Tanımdaki 'büyük zorluklar' ifadesini okumaz.", C="Zorlukları görür, tanımın 'kararlılık' bölümünü atlar.", D="Bu niteliği taşıyan son peygamberin Hz. Muhammed olduğunu bilmez."),
  veri="Tanıma göre bu peygamberler büyük zorluklarla karşılaşmış, sabır ve kararlılık göstermiştir. Hz. Musa da bunlardan biri olduğuna göre aynı nitelikleri taşır."),
6: dict(karar="yenile", kurgu="KG1", baglam_alani="iki peygamberin hayat tablosu", neden="35 ve 43 ile aynı kitap-peygamber eşleştirmesi",
  kok="Yaren, Hz. Musa ile Hz. Muhammed'in (sas) hayatlarını bir tabloda yan yana getirdi ve iki peygamberin ortak yönünü arıyor.\n\n**Tabloya göre iki peygamberin ortak yönü aşağıdakilerden hangisidir?**",
  **sec("A", "Yaşadıkları yerden ayrılıp başka bir yere gitmeleri", [
    ("Peygamberlik görevini aynı dağda almaları", "Tur ile Hira'nın farklı yerler olduğunu tabloda ayırt etmez."),
    ("Gençliklerinde geçimlerini ticaretle sağlamaları", "Hz. Muhammed'in işini iki peygambere birden yükler; ortak iş çobanlıktır."),
    ("Çağrılarına ilk olarak bir hükümdarın karşı çıkması", "Firavun'la ilgili bilgiyi Mekke için de geçerli sayar.")]),
  ilke="Ortak yön, iki sütunda da bulunan bilgidir. Peygamberler farklı yer ve zamanlarda benzer zorluklar yaşamıştır.", veri="Hz. Musa Mısır'dan Medyen'e, Hz. Muhammed Mekke'den Medine'ye gitmiştir. Görev yerleri ve karşı çıkanlar farklıdır.", sonuc="Ortak yön, yaşadıkları yerden ayrılmalarıdır.",
  uyaran="tablo", gorsel_islev="Karşılaştırılacak bilgiler yalnız tablodadır.",
  g=lambda y: tb(y, None, ["", "Hz. Musa", "Hz. Muhammed (sas)"], [["Gençliğindeki işi", "Çobanlık", "Çobanlık ve ticaret"], ["Görevin verildiği yer", "Tur Dağı", "Hira Mağarası"], ["Karşı çıkanlar", "Firavun ve adamları", "Mekke'nin ileri gelenleri"], ["Ayrıldığı ve gittiği yer", "Mısır'dan Medyen'e", "Mekke'den Medine'ye"]], [1.1, 1.1, 1.2])),
16: dict(karar="yenile", kurgu="KG16", baglam_alani="Hz. Musa'nın yolculuk haritası", neden="3, 36 ve 47 ile aynı üç durak sıralaması", tablo=None,
  kok="Hz. Musa, Medyen'de geçirdiği yıllardan sonra ailesiyle Mısır'a dönerken Tur'da ateş görmüştür. Yusuf, bu olayın geçtiği yerleri şematik bir haritada inceledi.\n\n**Haritaya göre Hz. Musa'nın dönüş yolunda Tur'a uğramasını açıklayan bilgi aşağıdakilerden hangisidir?**",
  **sec("A", "Tur, Medyen ile Mısır'ın arasında kalan bölgededir.", [
    ("Medyen, Mısır ile Tur'un arasında kalan bölgededir.", "Medyen ile Tur'un haritadaki yerlerini karıştırır; Medyen en doğudadır."),
    ("Tur, Mısır'ın batısında Nil'in kıyısındadır.", "Haritada batı ile doğuyu karıştırır; Tur, Mısır'ın doğusundadır."),
    ("Medyen, Mısır'ın kuzeyinde Akdeniz'in kıyısındadır.", "Kuzey okuna bakmadan Medyen'i denize yakın sanır.")]),
  ilke="Bir yolculukta uğranan yer, başlangıç ile varış noktası arasındaki konuma bakılarak açıklanır.", veri="Haritada Mısır batıda, Medyen doğudadır; Tur, ikisinin arasındaki Sina Yarımadası'ndadır.", sonuc="Medyen'den Mısır'a giden biri Tur bölgesinden geçer.",
  uyaran="harita", gorsel_islev="Yerlerin birbirine göre konumu yalnız haritadadır.", g=harita),
19: dict(karar="yenile", kurgu="KG8", baglam_alani="kulüp sözcüsüne yardımcı seçme", neden="grafikten toplama işlemi; Hz. Musa'nın hayatıyla ilgisi yok",
  kok="Hz. Musa, sözünü daha iyi anlatabilmek için kendisinden daha düzgün konuşan kardeşi Hz. Harun'u yardımcı istemiştir. Çevre kulübünün başkanı Tarık da yazmada iyi, konuşmada zorlanan biridir; belediyedeki sunum için aynı düşünceyle bir yardımcı seçecek.\n\n**Tabloya göre Tarık'ın seçmesi gereken kişi aşağıdakilerden hangisidir?**",
  **sec("A", "Defne", [
    ("Emir", "Tarık'ın zaten iyi olduğu yazma becerisini ölçüt alır."),
    ("Gizem", "Güzel konuşmasını yeterli görür, sözünü tutmadığını atlar."),
    ("Hakan", "Güvenilir olmasına bakar; Tarık gibi onun da konuşurken zorlandığını okumaz.")]),
  ilke="Hz. Musa yardımcıyı, eksik kaldığı yönü tamamlaması ve güvenilir olması için istemiştir. İş birliği eksiği gidermelidir.", veri="Tarık konuşmada zorlanıyor. Defne açık konuşuyor ve görevini aksatmıyor. Gizem güvenilir değil, Emir ve Hakan konuşmada zayıftır.", sonuc="Uygun yardımcı Defne'dir.",
  uyaran="tablo", gorsel_islev="Adayların özellikleri yalnız tablodadır.",
  g=lambda y: tb(y, "Kulüp üyeleri", ["Üye", "Konuşması", "Yazması", "Görev alışkanlığı"], [["Defne", "Açık ve düzgün", "Orta", "Görevini aksatmaz."], ["Emir", "Çekingen", "Çok iyi", "Görevini aksatmaz."], ["Gizem", "Açık ve düzgün", "İyi", "Son iki toplantıya gelmedi."], ["Hakan", "Zorlanıyor", "İyi", "Görevini aksatmaz."]], [.7, 1.1, .8, 1.5])),
20: dict(karar="yenile", kurgu="KG10", baglam_alani="sarayda büyümek üzerine bir genelleme", neden="24, 37 ve 40 ile aynı bilgi kartı denetimi", gorsel=None, uyaran="metin",
  kok="Münazarada bir öğrenci, “Zenginlik ve rahatlık içinde büyüyen biri, başkalarının uğradığı haksızlığa karşı çıkmaz.” dedi. Karşı takım, bu genellemeyi peygamber kıssalarından bir örnekle çürütecek.\n\n**Karşı takımın vermesi gereken örnek aşağıdakilerden hangisidir?**",
  **sec("C", "Hz. Musa, sarayda büyüdüğü hâlde İsrailoğullarına yapılan zulme karşı çıkmıştır.", [
    ("Hz. Musa, Medyen'de yıllarca çobanlık yaparak geçimini kendi emeğiyle sağlamıştır.", "Emek örneği seçer; bu bilgi haksızlığa karşı çıkmayı göstermez."),
    ("Firavun, ülkenin yöneticisi olduğu hâlde İsrailoğullarına yıllarca zulmetmiştir.", "Genellemeyi çürüten değil, ona uyan bir örnek seçer."),
    ("Hz. Harun, kardeşi Hz. Musa'nın yanında Firavun'u doğru yola çağırmıştır.", "Haksızlığa karşı çıkan birini bulur ama onun rahatlık içinde büyüdüğü belirtilmiyor.")]),
  ilke="Bir genellemeyi, koşulu taşıyan ama sonuca uymayan örnek çürütür. Hz. Musa çıkarını değil adaleti gözetmiştir.", veri="Koşul rahatlık içinde büyümek, sonuç haksızlığa karşı çıkmamaktır. Hz. Musa sarayda büyümüş ama zulme karşı çıkmıştır.", sonuc="Genellemeyi çürüten örnek C'dir."),
22: dict(karar="yenile", kurgu="KG1", baglam_alani="aynı dönemde üç kişi", neden="4, 10 ve 32 ile aynı Medyen'deki yardım olayı",
  kok="Kıssa defteri tutan Nil, Hz. Musa'nın döneminde yaşayan üç kişinin imkânlarını ve seçimlerini bir tabloda karşılaştırdı.\n\n**Tablodaki üç kişi birlikte değerlendirildiğinde aşağıdaki sonuçlardan hangisine ulaşılabilir?**",
  **sec("A", "Benzer imkânlara sahip insanlar farklı seçimler yapabilir.", [
    ("Zenginlik ve güç, insanı mutlaka haksızlığa yöneltir.", "Firavun ve Karun'a bakar, Asiye'nin farklı davrandığını görmez."),
    ("Sarayda yaşayan kişiler, sarayın kararlarını onaylamıştır.", "Asiye'nin sarayda yaşayıp zulmü reddettiğini gözden kaçırır."),
    ("İnanan kişiler, dünyada zenginlikten uzak bir hayat sürmüştür.", "Asiye'nin hem inandığını hem de rahat bir hayatı olduğunu okumaz.")]),
  ilke="İnsan iradesiyle seçer; sahip olduğu imkân onu tek bir davranışa zorlamaz.", veri="Üçünün de gücü ya da zenginliği vardır. Firavun zulmetmiş, Karun böbürlenmiş, Asiye ise iman edip zulmü reddetmiştir.", sonuc="Aynı türden imkânlar farklı seçimlerle sonuçlanmıştır.",
  uyaran="tablo", gorsel_islev="Kişilerin imkân ve seçimleri yalnız tablodadır.",
  g=lambda y: tb(y, None, ["Kişi", "İmkânı", "Seçimi"], [["Firavun", "Mısır'ın yöneticisiydi.", "Halkın bir bölümüne zulmetti."], ["Asiye (Firavun'un eşi)", "Sarayda rahat bir hayatı vardı.", "Allah'a iman etti, zulmü reddetti."], ["Karun", "Çok büyük bir hazinesi vardı.", "Malıyla böbürlendi, kimseyle paylaşmadı."]], [1, 1.3, 1.5])),
23: dict(karar="yenile", kurgu="KG14", baglam_alani="kararlılık ölçütü", neden="şemada olmayan bilgiyi bulma; doğru şık kendiliğinden ayrılıyor", gorsel=None, uyaran="metin",
  kok="Bir öğretmen, kararlılık için şu ölçütü verdi: “Kişi görevini bilir, engelle karşılaşır ve buna rağmen görevini sürdürür.” Öğrencilerinden, Hz. Musa'nın hayatından bu ölçütü karşılayan bir olay bulmalarını istedi.\n\n**Öğrencilerin seçmesi gereken olay aşağıdakilerden hangisidir?**",
  **sec("D", "Firavun'un tehditlerine rağmen insanları tevhide çağırmayı bırakmaması", [
    ("Annesinin onu bir sandık içinde suya bırakması ve sarayda büyümesi", "Annesinin davranışını seçer; Hz. Musa o sırada bir bebektir."),
    ("Medyen'de kızların babasıyla anlaşıp yıllarca çobanlık yapması", "Uzun süre çalışmasına bakar, bir engelle karşılaştığının belirtilmediğini atlar."),
    ("Dönüş yolunda uzakta bir ateş görüp ailesi için oraya gitmesi", "Sorumlu bir davranış seçer; o sırada henüz bir görev ve engel yoktur.")]),
  ilke="Bir olay, ölçütteki bütün koşulları karşılıyorsa örnek olarak seçilir. Ülü'l-azm peygamberler zorluklara rağmen görevini sürdürmüştür.", veri="Görev: insanları tevhide çağırmak. Engel: Firavun'un tehditleri. Sürdürme: çağrıyı bırakmaması. Üç koşul yalnız D'de birliktedir.", sonuc="Ölçütü karşılayan olay D'dir."),
24: dict(karar="yenile", kurgu="KG18", baglam_alani="Medyen'de iş önerisi", neden="18, 20 ve 40 ile aynı doğru-yanlış yargı kartı",
  kok="Kasas suresinde anlatıldığına göre Medyen'deki iki kızdan biri babasına, Hz. Musa'yı ücretle tutmasını önermiş ve onun güçlü ve güvenilir biri olduğunu söylemiştir. Asya, kızın bu iki özelliği hangi gözlemlerden çıkarmış olabileceğini düşünüyor.\n\n**Olay notlarındaki hangi iki gözlem, sırasıyla “güçlü” ve “güvenilir” özelliklerini en iyi destekler?**",
  **sec("B", "2 ve 3", [
    ("1 ve 2", "Yabancı olmasını güçlülüğe kanıt sayar; bu bilgi bir özelliği göstermez."),
    ("3 ve 2", "Doğru iki gözlemi bulur, 'sırasıyla' ifadesine dikkat etmez."),
    ("2 ve 4", "Güçlü oluşunu doğru bulur, yorgunluğunu güvenilirliğin kanıtı sanır.")]),
  ilke="Bir özelliği, o özelliği gerektiren davranış kanıtlar. Güven, karşılık beklemeden ve saygıyla davranınca oluşur.", veri="2. notta kalabalık arasında büyük bir sürüyü tek başına suluyor: güç. 3. notta karşılık istemiyor, saygıyla kenara çekiliyor: güven.", sonuc="Gözlemler sırasıyla 2 ve 3'tür.",
  uyaran="belge", gorsel_islev="Gözlemler yalnız olay notlarındadır.",
  g=lambda y: defter(y, "Olay notları: kuyu başı", ["1. Medyen'e yeni gelmişti, onu kimse tanımıyordu.", "2. Kalabalığın arasında sürüyü tek başına suladı.", "3. Karşılık istemedi, saygıyla kenara çekildi.", "4. Uzun yoldan gelmişti, çok yorgundu."])),
33: dict(karar="yenile", kurgu="KG3", baglam_alani="Kur'an'da adı geçen peygamberler", neden="yalnız yüzde hesabı; kıssayla ilgisi yok",
  kok="Derya, Kur'an'da bazı peygamberlerin adının kaç kez geçtiğini araştırıp sonuçları bir grafikle gösterdi.\n\n**Grafikten aşağıdaki sonuçlardan hangisine ulaşılabilir?**",
  **sec("B", "Bu peygamberler içinde Kur'an'da adı en çok geçen Hz. Musa'dır.", [
    ("Adı daha çok geçen peygamber, ötekilerden daha önce yaşamıştır.", "Sayıyı yaşama sırası sanır; Hz. Nuh, Hz. Musa'dan önce yaşamıştır."),
    ("Kur'an'da Hz. İsa'nın adı, Hz. Nuh'un adından daha çok geçer.", "25 ile 43 sayılarını ters karşılaştırır."),
    ("Adı daha az geçen peygamberlerin görevi daha az önemlidir.", "Sayıdan bir değer yargısı çıkarır; grafikte görevle ilgili bilgi yok.")]),
  ilke="Grafikten yalnız gösterilen sayılarla ilgili sonuç çıkarılır; Müslümanlar peygamberlerin hepsine inanır.", veri="Grafikte Hz. Musa 136, Hz. İbrahim 69, Hz. Nuh 43, Hz. İsa 25'tir. En uzun sütun Hz. Musa'ya aittir.", sonuc="Ulaşılabilecek sonuç, adı en çok geçenin Hz. Musa olduğudur.",
  uyaran="grafik", gorsel_islev="Peygamber adlarının geçme sayıları yalnız grafiktedir.",
  g=lambda y: yatay(y, "Adının Kur'an'da geçme sayısı", [("Hz. Musa", 136), ("Hz. İbrahim", 69), ("Hz. Nuh", 43), ("Hz. İsa", 25)])),
35: dict(karar="yenile", kurgu="KG17", baglam_alani="Firavun'un çevresine söyledikleri", neden="6, 7 ve 43 ile aynı kitap-peygamber eşleştirmesi", gorsel=None, uyaran="metin",
  kok="Hz. Musa, Firavun'u bir olan Allah'a inanmaya çağırdı ve İsrailoğullarını serbest bırakmasını istedi. Firavun ise bu çağrıya cevap vermek yerine çevresindeki ileri gelenlere, Hz. Musa'nın onları yurtlarından çıkarmak isteyen bir sihirbaz olduğunu söyledi.\n\n**Firavun'un bu sözleri söylemesinin amacı aşağıdakilerden hangisidir?**",
  **sec("D", "Çevresindekileri korkutup çağrıya kulak vermelerini engellemek", [
    ("Çevresindekileri gerçek bir tehlikeye karşı uyarıp korumak", "Firavun'un sözünü gerçek bir uyarı sanır; Hz. Musa böyle bir istekte bulunmamıştır."),
    ("Hz. Musa'nın isteklerini çevresindekilere olduğu gibi duyurmak", "Metindeki iki istek ile Firavun'un anlattıklarını karşılaştırmaz."),
    ("Hz. Musa'nın bilgisinden yararlanarak ülkesini güçlendirmek", "'Sihirbaz' sözünü övgü sanır, sözün suçlama için söylendiğini görmez.")]),
  ilke="Haksız olduğunu kabul etmek istemeyen kişi, söylenene cevap vermek yerine söyleyeni kötüleyebilir. Bir haber araştırılmadan kabul edilmemelidir.", veri="Hz. Musa'nın istekleri tevhit ve özgürlüktür. Firavun bunların yerine yurttan çıkarma ve sihirbazlık suçlaması yapıyor.", sonuc="Amacı, çevresindekileri korkutup çağrıyı etkisiz kılmaktır."),
37: dict(karar="yenile", kurgu="KG9", baglam_alani="kitabın içindekiler bölümü", neden="20 ve 40 ile aynı bilgi kartı denetimi",
  kok="Selin, “Hz. Musa haksızlığa karşı nasıl mücadele etti ve bu görevde kim ona yardım etti?” sorusuna cevap arıyor. Kütüphanede bulduğu kitabın içindekiler sayfasına baktı, yalnız bir bölümü okuyacak zamanı var.\n\n**Selin'in okuması gereken bölüm aşağıdakilerden hangisidir?**",
  **sec("D", "4. bölüm", [
    ("1. bölüm", "Zulmün anlatıldığı yeri düşünür; Hz. Musa o bölümde bir bebektir."),
    ("2. bölüm", "Kuyudaki yardımı mücadeleyle karıştırır; soruda ona yardım eden kişi aranıyor."),
    ("3. bölüm", "Görevin verildiği yeri seçer, mücadelenin daha sonra yaşandığını atlar.")]),
  ilke="Bir sorunun cevabı, sorudaki bütün ögeleri içeren kaynakta aranır.", veri="Soruda iki öge var: haksızlığa karşı mücadele ve yardımcı. 4. bölümde iki kardeş Firavun'un karşısına çıkıyor ve İsrailoğullarının serbest bırakılmasını istiyor.", sonuc="Selin 4. bölümü okumalıdır.",
  uyaran="belge", gorsel_islev="Bölümlerin konuları yalnız içindekiler sayfasındadır.",
  g=lambda y: tb(y, "İçindekiler", ["Bölüm", "Başlık", "Sayfa"], [["1", "Nil'e bırakılan sandık", "9"], ["2", "Medyen'deki kuyu ve çobanlık yılları", "27"], ["3", "Dönüş yolunda görülen ateş", "44"], ["4", "İki kardeş Firavun'un karşısında: “Onları serbest bırak!”", "61"]], [.6, 3, .6], C.KOYU)),
40: dict(karar="yenile", kurgu="KG1", baglam_alani="deniz kıyısındaki an", neden="18, 20 ve 24 ile aynı doğru-yanlış yargı kartı",
  kok="Mısır'dan çıkan İsrailoğulları deniz kıyısına vardığında Firavun'un ordusu onlara yetişti. Halk, yakalandıklarını düşünüp korkuya kapıldı. Hz. Musa ise Rabb'inin kendisiyle birlikte olduğunu ve ona yol göstereceğini söyledi.\n\n**Aynı durum karşısındaki iki farklı tutumu en iyi açıklayan ifade aşağıdakilerden hangisidir?**",
  **sec("A", "Halk görünen tehlikeye, Hz. Musa Allah'ın yardımına bakmıştır.", [
    ("Halk Firavun'a güvenmiş, Hz. Musa ona karşı çıkmıştır.", "Halkın korkusunu Firavun'a güvenmek sanır."),
    ("Halk tehlikeyi görmüş, Hz. Musa ise fark etmemiştir.", "Hz. Musa'nın sakinliğini, durumdan habersiz olmasına bağlar."),
    ("Halk savaşmak, Hz. Musa ise geri dönmek istemiştir.", "Metinde bulunmayan iki isteği olaya ekler.")]),
  ilke="Allah'a güvenmek, tehlikeyi görmemek değil, tehlike karşısında umudu ve görevi bırakmamaktır.", veri="Çizimde önde deniz, arkada ordu vardır. İki taraf da aynı durumdadır; halk 'yakalandık' derken Hz. Musa Allah'ın yol göstereceğini söylüyor.", sonuc="Farkı oluşturan, neye dayanarak düşündükleridir.",
  uyaran="şema", gorsel_islev="Topluluğun deniz ile ordu arasında kaldığı çizimde görülür.", g=deniz),
41: dict(karar="yenile", kurgu="KG3", baglam_alani="suya bırakılan bebeğin izlenmesi", neden="4 ile aynı 'karşılıksız yardımı örnek al' işi", gorsel=None, uyaran="metin",
  kok="Hz. Musa'nın annesi, Allah'ın bildirmesiyle bebeğini bir sandıkla suya bıraktı. Ardından kızından, sandığı uzaktan izlemesini istedi. Kızı, saray halkına bebeği emzirebilecek birini tanıdığını söyledi; böylece bebek annesine kavuştu.\n\n**Annenin davranışları birlikte değerlendirildiğinde hangi sonuca ulaşılır?**",
  **sec("A", "Allah'a güvenmiş, elinden gelen tedbiri de almıştır.", [
    ("Allah'a güvendiği için tedbir almayı gereksiz görmüştür.", "Kızından sandığı izlemesini istediğini okumaz."),
    ("Tedbirini alınca Allah'a güvenmesine gerek kalmamıştır.", "Bebeği, Allah'ın bildirmesine güvenerek suya bıraktığını atlar."),
    ("Bebeğin saraya ulaşmasını kendisi planlayıp sağlamıştır.", "Sandığın nereye varacağını annenin bildiğini varsayar.")]),
  ilke="Tevekkül, insanın üzerine düşeni yapması ve sonucu Allah'a bırakmasıdır.", veri="Suya bırakması Allah'ın sözüne güvendiğini, kızına izletmesi ise üzerine düşeni yaptığını gösterir.", sonuc="Annenin davranışında güven ile tedbir birliktedir."),
43: dict(karar="yenile", kurgu="KG15", baglam_alani="Firavun'un uygulamaları ve Hz. Musa'nın çağrısı", neden="6, 7 ve 35 ile aynı kitap-peygamber eşleştirmesi",
  kok="Bir müze, Hz. Musa'nın dönemini anlatan panoda Firavun'un yaptıkları ile Hz. Musa'nın çağrısını karşılıklı yazdı.\n\nI. Firavun, yönetim gücünü haksızlık yapmak için kullanmıştır.\nII. Hz. Musa'nın çağrısı yalnız ibadetlerin nasıl yapılacağıyla ilgilidir.\nIII. Hz. Musa hem inançla hem de insanların özgürlüğüyle ilgili istekte bulunmuştur.\n\n**Panodaki bilgilere göre bu yargılardan hangilerine ulaşılabilir?**",
  **sec("B", "I ve III", [
    ("Yalnız I", "Firavun sütununu okur, çağrı sütunundaki iki ayrı isteği atlar."),
    ("I ve II", "Hz. Musa'nın serbest bırakma isteğini ibadetle ilgili sanır."),
    ("II ve III", "II ile III'ün birbiriyle çeliştiğini fark etmez.")]),
  ilke="Peygamberler insanları tevhide çağırır, haksızlığa da karşı çıkar.", veri="Zorla çalıştırma ve çocukları öldürtme I'i gösterir. Çağrıda hem tek Allah'a inanma hem İsrailoğullarının serbest bırakılması vardır: III doğru, II yanlıştır.", sonuc="I ve III'e ulaşılabilir.",
  uyaran="tablo", gorsel_islev="Firavun'un yaptıkları ve çağrının içeriği yalnız panodadır.",
  g=lambda y: tb(y, None, ["Firavun'un yaptıkları", "Hz. Musa'nın çağrısı"], [["Kendisini halkın rabbi ilan etti.", "Allah'tan başka ilah olmadığını söyledi."], ["İsrailoğullarını zorla çalıştırdı.", "İsrailoğullarının serbest bırakılmasını istedi."], ["Erkek çocuklarını öldürttü.", "Zulmün son bulmasını istedi."]], [1, 1.1], C.KOYU, 12.5)),
47: dict(karar="yenile", kurgu="KG18", baglam_alani="kuyu başındaki yardımın zamanı", neden="3, 14 ve 30 ile aynı olay sıralaması",
  kok="Bir öğrenci, “Hz. Musa kuyu başında iki kıza peygamber olduğu için yardım etti.” diyor. Arkadaşı ise bu yardımın, onun peygamberlikten önce de iyiliksever biri olduğunu gösterdiğini düşünüyor.\n\n**Zaman çizelgesindeki bilgilerden hangisi arkadaşının düşüncesini kanıtlar?**",
  **sec("D", "Peygamberliğin, Medyen'den dönerken Tur'da verilmesi", [
    ("Hz. Musa'nın Mısır'da, Firavun'un sarayında büyümesi", "Çocukluğun geçtiği yeri seçer; bu bilgi görevin ne zaman verildiğini göstermez."),
    ("Kuyudaki yardımdan sonra kızların babasıyla tanışması", "Yardımın sonucuna bakar, peygamberlikle zaman ilişkisini kurmaz."),
    ("Firavun'a kardeşi Hz. Harun ile birlikte gitmesi", "Görevin nasıl yürütüldüğünü seçer, yardımla arasındaki sırayı göstermez.")]),
  ilke="İki olaydan hangisinin önce olduğu, neden-sonuç ilişkisini sınamaya yarar.", veri="Çizelgede kuyudaki yardım ikinci, peygamberliğin verilmesi dördüncü sıradadır. Yardım sırasında bu görev henüz verilmemişti.", sonuc="Yardımın peygamberlikten önce olduğunu D kanıtlar.",
  uyaran="zaman çizelgesi", gorsel_islev="Olayların sırası yalnız çizelgededir.",
  g=lambda y: zaman(y, "HZ. MUSA'NIN HAYATINDAN", [("1", "Sarayda büyüdü."), ("2", "Medyen'de iki kıza yardım etti."), ("3", "Yıllarca çobanlık yaptı."), ("4", "Tur'da peygamber oldu."), ("5", "Firavun'a gitti.")])),
}
O = {
1: on(kurgu="KG14", parts=[
  ("Şemadaki boş kutuları doldurunuz.", "Kitabı: Tevrat; yardımcısı: kardeşi Hz. Harun; lakabı: Kelîmullah.", 6, (4, "Her doğru bilgi 2 puandır; iki kutuyu doğru dolduran cevap 4, bir kutuyu doğru dolduran cevap 2 puan alır.")),
  ("Hz. Musa'ya “Kelîmullah” denmesinin nedenini, bunu olağan bir konuşmadan ayıran yönüyle açıklayınız.", "Allah onunla, arada bir vahiy meleği olmadan konuşmuştur; Kelîmullah \"Allah'ın kendisiyle konuştuğu kişi\" demektir.", 4, (2, "\"Allah'la konuştu\" yazıp aracısız olduğunu belirtmeyen cevap 2 puan alır."))]),
2: dict(karar="yenile", kurgu="KG1", baglam_alani="bebeği koruyan üç kadın", neden="T3 ile aynı üç durağın adını yazma",
  kok="Hz. Musa'nın bebekliğini araştıran Arda, onun korunmasında payı olan üç kişinin yaptıklarını tabloya yazdı.",
  parts=[
  ("Tablodaki üç kişiden ikisinin davranışındaki değeri yazınız.", "Anne: Allah'a güvenme, evladını koruma. Abla: sorumluluk, dikkatli davranma. Firavun'un eşi: merhamet, zulme uymama.", 6, (3, "Yalnız bir kişinin davranışındaki değeri doğru belirleyen cevap 3 puan alır.")),
  ("Ablanın sandığı izlemesinin, bebeğin annesine yeniden kavuşmasına nasıl katkı sağladığını açıklayınız.", "Abla sandığı izlediği için bebeğin saraya alındığını öğrenmiş, sütanne olarak annesini önermiştir. Böylece bebek annesine geri dönmüştür.", 6, (3, "Ablanın sandığı izlediğini yazıp bunun kavuşmaya etkisini açıklamayan cevap 3 puan alır."))],
  uyaran="tablo", gorsel_islev="Üç kişinin yaptıkları yalnız tablodadır.",
  g=lambda y: tb(y, None, ["Kişi", "Yaptığı"], [["Annesi", "Allah'ın bildirmesiyle bebeği sandıkla suya bıraktı."], ["Ablası", "Sandığı uzaktan izledi, saraya bir sütanne önerdi."], ["Firavun'un eşi", "Bebeğin öldürülmesini istemedi, onu yanına aldı."]], [1, 2.4])),
3: on(kurgu="KG3", parts=[
  ("Ayette Hz. Musa'nın annesine verilen iki müjdeyi yazınız.", "Çocuğunun kendisine geri döndürüleceği ve ileride peygamber yapılacağı.", 4, (2, "İki müjdeden yalnız birini yazan cevap 2 puan alır.")),
  ("Ayetteki “korkma, üzülme” sözünün, annenin çocuğunu suya bırakmasını nasıl kolaylaştırdığını tevekkül kavramıyla açıklayınız.", "Anne, sonucun Allah'ın elinde olduğunu ve çocuğunun korunacağını öğrenmiştir. Üzerine düşeni yapıp sonucu Allah'a bırakarak tevekkül etmiştir.", 6, (3, "Annenin Allah'a güvendiğini yazıp üzerine düşeni yaptığını belirtmeyen ya da kavramı yalnız tanımlayan cevap 3 puan alır."))]),
4: dict(karar="yenile", kurgu="KG7", baglam_alani="jüri önünde sunum hazırlığı", neden="yalnız kitap-peygamber eşleştirmesi; ezber",
  kok="Bilim şenliğinde jüriye proje anlatacak olan Defne, Hz. Musa'nın Firavun'a gitmeden önce ettiği duayı hazırlık defterinin başına yazdı:\n\n“Rabbim! Göğsümü genişlet, işimi kolaylaştır, dilimin düğümünü çöz ki sözümü iyi anlasınlar.” (Tâhâ suresi, 25-28. ayetler)",
  parts=[
  ("Duadaki “göğsümü genişlet” ve “dilimin düğümünü çöz” isteklerinin Defne'nin hangi ihtiyaçlarını karşıladığını yazınız.", "Göğsümü genişlet: heyecanını yenmek, rahatlamak. Dilimin düğümünü çöz: açık ve anlaşılır konuşmak.", 4, (2, "İki istekten yalnız birinin karşıladığı ihtiyacı doğru yazan cevap 2 puan alır.")),
  ("Defne'nin yalnız bu duayı okuyup sunuma çalışmamasının Hz. Musa'nın tutumuna uyup uymadığını açıklayınız.", "Uymaz. Hz. Musa dua etmiş, ayrıca kardeşini yardımcı istemiş ve görevine gitmiştir; dua çabayla birlikte olur.", 6, (3, "\"Uymaz\" deyip çalışması gerektiğini yazan ama Hz. Musa'nın yaptıklarıyla ilişki kurmayan cevap 3 puan alır."))]),
5: on(kurgu="KG16", parts=[
  ("Olayları oluş sırasına göre yazınız.", "L – M – K – N", 4, (2, "Yalnız iki olayın yerini değiştiren cevap 2 puan alır.")),
  ("Medyen'deki çobanlık yıllarının, daha sonra bir topluma önderlik etmesine nasıl katkı sağlamış olabileceğini açıklayınız.", "Sürüyü gözetirken sabretmeyi, zayıf olanı korumayı ve sorumluluk almayı öğrenmiştir; bunlar İsrailoğullarına önderlik ederken gereklidir.", 6, (3, "Sabır ya da sorumluluk gibi bir kazanım yazıp önderlikle ilişkilendirmeyen cevap 3 puan alır."))]),
6: on(kurgu="KG3", parts=[
  ("Hz. Musa'nın bu olaydaki iki güzel davranışını yazınız.", "Karşılık beklemeden yardım etmesi; ihtiyacını insanlardan değil Allah'tan istemesi.", 6, (3, "İki davranıştan yalnız birini yazan cevap 3 puan alır.")),
  ("Öteki çobanların davranışını, iki kızın beklemek zorunda kalması açısından değerlendiriniz.", "Güçlerini kullanıp sırayı kendilerine almışlardır. Zayıf olanın hakkını gözetmek yerine onu bekletmek adil değildir.", 5, (2, "Davranışın yanlış olduğunu yazıp kızların hakkıyla ilişkilendirmeyen cevap 2 puan alır."))]),
7: on(kurgu="KG3", parts=[
  ("Ayette yumuşak sözün hangi amaçla istendiğini yazınız.", "Firavun'un öğüt dinlemesi ya da Allah'tan korkması umulduğu için.", 4, (2, "Yalnız \"nazik olmak için\" yazıp öğüt alma umudunu belirtmeyen cevap 2 puan alır.")),
  ("Ozan'ın tartışmadaki “Saçmalıyorsun, hiçbir şey bilmiyorsun!” sözünü, itirazını koruyarak bu ayete uygun biçimde yeniden yazınız ve değişikliğin nedenini açıklayınız.", "\"Sana katılmıyorum, bence şu bilgi eksik; birlikte bakalım mı?\" Kırıcı söz karşıdakini inada iter, yumuşak söz dinlemesini sağlar.", 7, (3, "Sözü yumuşatıp nedenini açıklamayan ya da yalnız nedeni yazan cevap 3 puan alır."))]),
8: dict(karar="yenile", kurgu="KG2", baglam_alani="sihirbazların değişen tutumu", neden="grafikten sayı okuma ve kitap sırası; kıssayı ölçmüyor",
  kok="Firavun'un topladığı sihirbazların Hz. Musa ile karşılaşmadan önceki ve sonraki tutumları tabloda verilmiştir.",
  parts=[
  ("Sihirbazların tutumunda değişen iki şeyi tablodan bularak yazınız.", "Beklentileri (ödülden Allah'ın bağışlamasına) ve bağlılıkları (Firavun'dan Allah'a).", 4, (2, "Değişen yönlerden yalnız birini önceki ve sonraki hâliyle yazan cevap 2 puan alır.")),
  ("Bu değişimin nedenini açıklayınız.", "Sihri iyi bildikleri için gördüklerinin sihir değil, Allah'ın verdiği bir mucize olduğunu anlamışlardır.", 4, (2, "\"Mucizeyi gördüler\" yazıp bunu sihirden nasıl ayırt ettiklerini belirtmeyen cevap 2 puan alır.")),
  ("Sihirbazların tehdit karşısındaki tutumunu bir değerle ilişkilendirerek değerlendiriniz.", "Doğru bildiklerinden çıkar ya da korku yüzünden vazgeçmemişlerdir; bu, cesaret ve kararlılıktır.", 4, (2, "Bir değer adı yazıp tehditle ilişkisini kurmayan cevap 2 puan alır."))],
  uyaran="tablo", gorsel_islev="Önceki ve sonraki tutumlar yalnız tablodadır.",
  g=lambda y: tb(y, "Sihirbazların tutumu", ["", "Karşılaşmadan önce", "Karşılaşmadan sonra"], [["Beklentileri", "Firavun'dan ödül almak", "Allah'ın kendilerini bağışlaması"], ["Bağlılıkları", "Firavun'un yanındaydılar.", "Allah'a iman ettiler."], ["Firavun'un tavrı", "Onlara makam sözü verdi.", "Onları ağır cezayla tehdit etti."]], [.9, 1.2, 1.3])),
9: on(kurgu="KG4", parts=[
  ("Kaan'ın yaptığı iki hatayı doğrularıyla birlikte yazınız.", "Hira Mağarası yerine Tur; Zebur yerine Tevrat yazmalıydı.", 6, (3, "Hatalardan yalnız birini doğrusuyla yazan ya da ikisini doğrularını yazmadan gösteren cevap 3 puan alır.")),
  ("Kaan'ın hangi peygamberlerle ilgili bilgileri karıştırdığını belirtip bir daha karıştırmaması için bir yol öneriniz.", "Hira Hz. Muhammed'le, Zebur Hz. Davud'la ilgilidir. Peygamber, vahiy yeri ve kitabı yan yana yazdığı bir tablo hazırlayabilir.", 6, (4, "İki peygamberi doğru yazıp öneri vermeyen cevap 4, yalnız bir peygamberi doğru yazan cevap 2 puan alır."))]),
10: on(kurgu="KG8", parts=[
  ("Hz. Musa'nın sarayda büyümesine rağmen zulme karşı durmasını, vazgeçtiği şeyleri de belirterek değerlendiriniz.", "Saraydaki rahatlığı ve güvenliği göze alarak zulüm görenlerin yanında olmuştur; çıkarını değil adaleti gözetmiştir.", 6, (3, "Adil davrandığını yazıp neyi göze aldığını belirtmeyen cevap 3 puan alır.")),
  ("Yakın arkadaşınız, sınıfa yeni gelen birine haksızlık ederse bu tutumu örnek alarak ne yapacağınızı gerekçesiyle yazınız.", "Arkadaşım olsa da yaptığının yanlış olduğunu ona söylerim, yeni gelenin yanında olurum; çünkü adalet yakınlığa göre değişmez.", 5, (2, "Ne yapacağını yazıp adaletle gerekçelendirmeyen cevap 2 puan alır."))]),
11: on(kurgu="KG4", parts=[
  ("Sinan'ın notlarından yanlış olanların numaralarını belirleyiniz.", "3 ve 4.", 4, (2, "Yanlış notlardan yalnız birini bulan cevap 2 puan alır.")),
  ("Yanlış notları doğru biçimde yeniden yazınız.", "3: Sihirbazlar, Hz. Musa'nın gösterdiğinin sihir olmadığını anlayıp iman etmiştir. 4: Hz. Musa, Hz. İsa'dan önce gönderilmiştir.", 8, (4, "İki nottan yalnız birini doğru düzelten cevap 4 puan alır."))]),
12: on(kurgu="KG15", parts=[
  ("İki ayetin konuşmayla ilgili hangi iki farklı özelliği öne çıkardığını yazınız.", "I: sözün anlaşılır olması. II: sözün yumuşak olması.", 4, (2, "Yalnız bir ayetin öne çıkardığı özelliği doğru yazan cevap 2 puan alır.")),
  ("Melis'in arkadaşına söyleyeceği, bu iki özelliği de taşıyan iki cümle yazıp her özelliğin nerede olduğunu gösteriniz.", "\"Dün sözümü kestiğinde üzüldüm.\" (ne olduğunu açıkça söylüyor) \"Seninle küs kalmak istemiyorum, konuşalım mı?\" (yumuşak)", 8, (4, "Özelliklerden yalnız birini taşıyan cümleler yazan ya da özelliklerin yerini göstermeyen cevap 4 puan alır."))]),
13: dict(karar="yenile", kurgu="KG1", baglam_alani="Hz. İbrahim ve Hz. Musa", neden="T39 ile aynı altı peygamberi sıralama",
  kok="Peygamberler köşesini hazırlayan Ege, Hz. İbrahim ile Hz. Musa'nın karşılaştıkları hükümdarlarla ilgili bilgileri bir tabloya yazdı.",
  parts=[
  ("İki peygamberin yaşadıklarındaki iki benzerliği tablodan yararlanarak yazınız.", "İkisi de güçlü bir hükümdarı tevhide çağırmıştır; ikisi de tehdit edilmiş ama Allah onları kurtarmıştır.", 6, (3, "Tabloya dayanan yalnız bir benzerlik yazan cevap 3 puan alır.")),
  ("Hükümdarların tevhit çağrısına karşı çıkmasının olası nedenini açıklayınız.", "Kendilerini en üstün güç olarak görüyorlardı. Tek ilahın Allah olduğunun kabul edilmesi, halk üzerindeki bu iddialarını ortadan kaldırırdı.", 6, (3, "\"İnanmadıkları için\" gibi, güç ve üstünlük iddiasına değinmeyen genel bir neden yazan cevap 3 puan alır."))],
  uyaran="tablo", gorsel_islev="İki peygamberin yaşadıkları yalnız tablodadır.",
  g=lambda y: tb(y, None, ["", "Hz. İbrahim", "Hz. Musa"], [["Hükümdar", "Nemrut", "Firavun"], ["Çağrısı", "Allah'tan başka ilah yoktur.", "Allah'tan başka ilah yoktur."], ["Tehlike", "Ateşe atıldı.", "Ordu peşine düştü."], ["Sonuç", "Ateş onu yakmadı.", "Deniz yarıldı, kurtuldu."]], [.8, 1.3, 1.3], C.KOYU)),
14: on(kurgu="KG17", parts=[
  ("Hz. Musa'nın bu durumda nasıl davrandığını yazınız.", "Halkını uyarmış, onları yeniden tek olan Allah'a inanmaya çağırmıştır.", 4, (2, "Yalnız \"kızdı\" ya da \"üzüldü\" yazıp uyarısını belirtmeyen cevap 2 puan alır.")),
  ("Halkın, denizden kurtulduktan kısa süre sonra böyle davranmasından insanlar için çıkarılabilecek bir dersi gerekçesiyle yazınız.", "Allah'ın yardımını görmek tek başına yetmez; inancı korumak için onu düşünmek ve öğrendiklerini yaşamak gerekir. İnsan nimeti çabuk unutabilir.", 7, (3, "Bir ders yazıp olayla ilişkisini göstermeyen cevap 3 puan alır."))]),
15: dict(karar="yenile", kurgu="KG7", baglam_alani="okul koridoru için değer panosu", neden="dört kitabın adını sıralama; T7 ile aynı",
  kok="Okulun değerler ekibi, Hz. Musa'nın hayatından dört olayla bir koridor panosu hazırlıyor. Değer sütunu henüz boştur.",
  parts=[
  ("Tablodaki her olayın karşısına uygun bir değer yazınız.", "1: yardımseverlik; 2: cesaret (adalet); 3: iş birliği (alçakgönüllülük); 4: çalışkanlık (emek).", 8, (4, "Her uygun değer 2 puandır; iki olaya uygun değer yazan cevap 4 puan alır.")),
  ("Bu değerlerden birini seçip okulunuzda bir hafta uygulanabilecek bir etkinliği kim, ne, ne zaman sorularını karşılayacak biçimde yazınız.", "Örneğin yardımseverlik: 8. sınıflar bu hafta her öğle arasında, alt sınıflardan bir öğrencinin ödevine 15 dakika yardım eder.", 5, (2, "Etkinliği yazıp kim, ne, ne zaman bilgilerinden birini eksik bırakan cevap 2 puan alır."))],
  uyaran="tablo", gorsel_islev="Panoda kullanılacak olaylar yalnız tablodadır.",
  g=lambda y: tb(y, "Değerler panosu", ["", "Olay", "Değer"], [["1", "Kuyu başında bekleyen iki kızın hayvanlarını suladı.", "…………"], ["2", "Firavun'dan zulme son vermesini istedi.", "…………"], ["3", "Kardeşinin kendisine yardımcı verilmesini istedi.", "…………"], ["4", "Medyen'de yıllarca çobanlık yaptı.", "…………"]], [.4, 2.6, 1])),
}
