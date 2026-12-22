# Din 8 · 8.1.4 · yama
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
BT = [1, 7, 30, 32, 46]
BO = []
T = {
4: on(dict(B="Kırık aynayı fal sanır; ayna uğursuzluk inancıyla ilgilidir.", C="Hayvanla ilgili notu ararken merdiven notunu seçer.", D="Doğru iki notu bulur, soruda istenen sırayı ters çevirir."),
  veri="Dördüncü notta kahve falıyla geleceği öğrenmek, birinci notta kara kedinin uğursuz sayılması yazıyor. İkinci ve üçüncü notlar merdiven ve kırık aynayla ilgilidir."),
5: on(dict(A="Tuba'nın iki fotoğrafı da talihe bağladığını, oysa ikincisinde çalışma araçları olduğunu görmez.", B="Esra'yı bulur, Onur'un kitap ve saatten çıkardığı planlı çalışma sonucunu atlar.", D="Onur ile Tuba'nın ikinci fotoğrafa zıt anlamlar verdiğini fark etmez."),
  veri="Zar sonucu insanın elinde olmayan bir oyundur; Esra bunu şansla ilişkilendirir. Kitap, defter ve saat emek ve planı gösterir; Tuba'nın yorumu buna uymaz."),
9: on(dict(A="Ayetteki 'Allah'tan başka bilen yoktur' ifadesini fal bakanlar için geçersiz sayar.", C="Plan yapmayı, olacakları önceden bilmekle karıştırır.", D="Geleceğin bilinmemesinden hazırlık yapmamak gerektiği sonucunu çıkarır; ikinci kart çalışma planıdır.")),
10: on(dict(A="Grafikte %70'e ulaşılan yılı bir önceki yıl sanır ve onun kaza sayısını alır.", B="Son yılın kaza sayısını kullanır, 'ilk kez' ifadesini atlar.", C="%70'in aşıldığı sonraki yılın kaza sayısını kullanır."),
  veri="Baret kullanımı %70'e ilk kez 2021'de ulaşmıştır. O yıl 30, 2018'de 60 kaza yaşanmıştır; 30/60 sadeleşince 1/2 olur."),
11: on(dict(A="Musibeti şanssızlığa bağlar; ayet insanın kendi yaptıklarından söz ediyor.", B="Kaderi, önlem almayı gereksiz kılan bir yazgı sanır.", D="Ayetin amacını, eğitmenin verdiği eğitimin tersine çevirir."),
  veri="Ayet, musibetlerde insanın 'elleriyle işlediklerinin' payı olduğunu söyler. Eğitmen de kazaların çoğunu kurallara uyulmamasına bağlamıştır."),
12: on(dict(B="Önce tedbir alıp sonra güvenmeyi, hiçbir şey yapmamakla karıştırır.", C="Fırsat çıkmayacağı inancını seçer; kahvedekiler bütün yaşamın değişmezliğinden söz ediyor.", D="Sürekli kötü şans inancını seçer; konuşmada iyi ya da kötü şans geçmiyor."),
  veri="Kahvedekiler, yaşanacakların doğmadan önce değişmez biçimde yazıldığını ve insanın yaptıklarının bir şey değiştirmeyeceğini düşünüyor. Bu, iradeyi yok sayar."),
13: on(dict(A="Aslı'nın soru sorarak bu inancı sorguladığını fark etmez.", C="Kerem'in yazışmanın sonunda erken yatıp tekrar etmeye karar verdiğini okumaz.", D="Yazışmanın sonunda varılan kararın tersini söyler."),
  kok="Sabah okula giderken bir merdivenin altından geçen Kerem, o gün girdiği sınavın kötü geçmesini buna bağladı. Akşam bu konuyu arkadaşı Aslı ile mesajlaştı.\n\n**Mesaj ekranındaki yazışmayla ilgili aşağıdaki değerlendirmelerden hangisi doğrudur?**"),
14: on(**sec("C", "Sonuçların önceden belirlenmiş bir talihe bağlı olduğu ve çabayla değişmeyeceği", [
    ("Başvurduğu işlerin kendisine uygun olmadığı ve daha iyi bir işin çıkacağı", "Yasin'in işlerin niteliğinden değil bahtından yakındığını okumaz."),
    ("Yeni bir iş için başvurmadan önce eksiklerini tamamlaması gerektiği", "Yasin'in yapması gerekeni, yaptığı davranışın nedeni sanır."),
    ("İşe alınmamasının işverenlerin haksız davranmasından kaynaklandığı", "Yasin'in suçladığı şeyi karıştırır; işverenlerden söz etmiyor.")]),
  veri="Yasin üç olumsuz sonucu 'bahtım kara' diye açıklıyor ve yeni başvuru yapmayı bırakıyor. Demek ki çabasının sonucu değiştirmeyeceğini düşünüyor."),
15: on(dict(A="'Kısmetimde yoksa' sözünü tevekkül, kemer takmayı yanlış anlayış sayar.", C="Elinden geleni yapıp sonucu Allah'a bırakmayı çabasızlık sanır.", D="Kara kediyle ilgili uğursuzluk sözünü doğru anlayış kabul eder."),
  veri="1 çaba ve güveni, 3 tedbiri anlatır. 2 bir hayvanı uğursuz sayar, 4 kısmeti çalışmamanın gerekçesi yapar."),
16: on(dict(A="Tedbir alıp Allah'a güvenmeyi, fırsat çıkmayacağına inanmakla karıştırır.", C="Zarara karşı alınan önlemi bir yanlış anlayış sanır.", D="Ölüm vaktini anlatan kavramı, fırsatlarla ilgili açıklamaya yerleştirir."),
  veri="Şemadaki boş kutunun altında fırsatların kişiye hiç gelmeyeceği inancı açıklanıyor. Öteki iki kutuda alın yazısı ve kara talih vardır."),
17: on(dict(A="Sürücünün suçu kadere attığını okumaz, hatasını kabul edeceğini düşünür.", B="Olması gereken davranışı, bu tutumun sonucu sanır.", C="Ders çıkarmayı seçer; kaderi bahane eden kişi hatasını görmemektedir."),
  veri="Şemada sürücü ehliyetsiz araç kullanıyor, kaza yapıyor ve bunu kaderine bağlıyor. Kendi hatasını görmeyen kişi davranışını değiştirmez."),
20: on(dict(A="Şemadaki iki yolun farklı sonuçlara çıktığını görmez, seçimin etkisiz olduğunu düşünür.", B="Denetimli bina seçmenin bir tedbir olduğunu şemadan çıkaramaz.", D="Denetimsiz binanın ucuz olmasına bakar, altındaki zarar sonucunu okumaz."),
  veri="Şemada denetimli binada riskin azaldığı yazıyor; riskin tümüyle kalktığı yazmıyor. C'deki 'kesinlikle hiç' sözü bu bilgiyi aşar."),
21: on(dict(B="Nedenleri okumaz; kablo, soba ve ocak birer ihmaldir, talihsizlik değildir.", C="Sütunları karşılaştırmaz; en uzun sütun soba değil elektrik kablosudur.", D="Nedeni bilinmeyen 5 yangını bütün yangınlara geneller."),
  veri="Grafikteki 100 yangının 95'i kablo, soba, ocak gibi önlenebilir nedenlerden çıkmıştır. Yalnız 5'inin nedeni bilinmiyor."),
22: on(dict(B="Boncuğu tedbir yerine koyar; frenler hâlâ zayıftır.", C="Alın yazısı düşüncesiyle hem freni hem kaskı ihmal eder.", D="Onarılabilecek bir arızayı uğursuzluk işareti sayar."),
  kok="Okula bisikletle gitmek üzere olan Ece, yola çıkmadan önce büyüğünden bir öneri aldı. Ece'nin durumu bir kartta özetlenmiştir.\n\n**Kader ve tedbir konusundaki doğru anlayışa göre Ece'nin vermesi gereken karar aşağıdakilerden hangisidir?**",
  veri="Kartta frenlerin zayıfladığı, önerinin ise nazar boncuğu takmak olduğu yazıyor. Boncuk freni onarmaz; tehlikeyi azaltan işler tamir ve kasktır."),
24: on(**sec("A", "“…kazalarda önlem almayanların ya da kurallara uymayanların sorumluluğu vardır.” biçiminde", [
    ("“…kazalarda sorumluluk, önlem almakla yükümlü olanlara değil işçilere aittir.” biçiminde", "Sorumluluğu, önlem almakla yükümlü olanlardan bütünüyle kaldırır."),
    ("“…kazaların nedeni işçilerin o gün talihsiz olmasıdır.” biçiminde", "Bir yanlış anlayışın yerine başka bir yanlış olan talihsizliği koyar."),
    ("“…kazalar önlenemez, yalnız yaralılara yardım edilebilir.” biçiminde", "Yardımı doğru bulur ama kazaların önlemle azaltılabileceğini yok sayar.")]),
  kok="İş güvenliği konulu ödevleri okuyan öğretmen, Burak'ın şu cümlesini düzeltilmesi için işaretledi:\n\n“İş kazalarında hayatını kaybeden işçilerin başına gelenler kaderlerinde yazılı olduğundan, bu kazalarda hiç kimsenin sorumluluğu yoktur.”\n\n**Bu cümle, doğru kader anlayışına göre nasıl düzeltilmelidir?**",
  veri="Burak kaderden yola çıkarak kimsenin sorumlu olmadığını söylüyor. Oysa önlem almak ve kurallara uymak insanın iradesiyle yaptığı işlerdir."),
25: on(dict(A="Sorunu ücrete bağlar; ayet gaybı kimin bildiğini anlatıyor.", C="Falı plan yapmayla bir tutar; plan gaybı bilme iddiası taşımaz.", D="Tecrübeyi gaybı bilmek sanır; ayet bu bilgiyi yalnız Allah'a ayırır."),
  veri="Uygulama, geleceği bildirme iddiası taşıyor. Ayet, gaybı göklerde ve yerde Allah'tan başka bilen olmadığını söylüyor."),
26: on(dict(A="Kötü şans inancını kader inancıyla uyumlu sayıp I'e D der.", B="Falın gayb inancıyla çeliştiğini fark etmez, III'e Y der.", C="Sağlam bina yapmayı tedbir saymaz, II'ye Y der."),
  veri="I yanlış, II doğru, III doğrudur. Y-D-D yolu izlendiğinde ağaçta 5 numaralı çıkışa ulaşılır."),
27: on(dict(A="Formdaki korkuluk, ağ ve kaskın düşme riskini azalttığını atlar.", B="'Kader, ne yapalım.' sözünün eksik önlemleri gizlediğini fark etmez.", C="Önlem almanın şantiye sorumlusunun görevi olduğunu gözden kaçırır.")),
28: on(dict(A="En küçük kaza sayısının olduğu yılı seçer; azalma yalnız 6'dır.", B="16 ile 26 arasındaki farkı bulur, 2022'deki daha büyük farkı hesaplamaz.", D="Yılı doğru bulur, azalma yerine o yılki kaza sayısını yazar."),
  veri="Azalmalar: 2022'de 40 − 26 = 14, 2023'te 26 − 16 = 10, 2024'te 16 − 10 = 6. En büyük azalma 14'tür."),
33: on(dict(A="Sonucu merak etmeyi falla aynı sayar; birinci seçenekte çalışma sürüyor.", C="Sonucun aynı kalmasına bakar, iki tutumun dayandığı düşünceyi ayırt etmez.", D="Fal sitesinin iddiasını gerçek bir bilgi kaynağı sanır."),
  veri="Birinci seçenekte Emre sonucu bekleyip çalışmayı sürdürüyor. İkincisinde kararını, geleceği bildiğini ileri süren bir siteye bırakıyor."),
34: on(dict(A="Gaybı yalnız Allah'ın bildiğini söyleyen kutuyu falla ilişkilendirmez.", B="Sorumluluk kutusunun ihmali kadere yüklemeyi düzelttiğini görmez.", C="Kask takmamanın tedbir kutusuyla ilgili olduğunu atlar."),
  veri="Şemada sorumluluk, tedbir ve gayb unsurları var. A gaybla, B sorumlulukla, C tedbirle düzelir; D'deki inanış bu üç unsurun dışındadır."),
35: on(dict(A="Hadisteki öğüdü değil, balıkçılığın tehlikesini öne çıkarır.", B="Bağlanmayan tekneyi görmez, zararı kara talihe bağlar.", C="Hadisi, sonucun değişmeyeceği anlamında yorumlar."),
  veri="Uyarı yapıldığı hâlde Rıza Bey tekneyi bağlamamış. Hadis 'önce bağla' diyerek tedbiri öne alır, güvenmeyi ondan sonra ister."),
36: on(**sec("A", "Öyküsü elenen Selim'in, jüri yorumlarını okuyup öyküsünü geliştirerek yarışmaya yeniden katılması", [
    ("Bileti boş çıkan Halil'in, şansının döneceğini umarak her hafta yeni bir piyango bileti alması", "Tekrar denemeyi çalışmak sanır; piyangoda sonuç emeğe bağlı değildir."),
    ("Yarışı kaybeden Nur'un, uğurlu saydığı ayakkabıyı giyerek bir sonraki yarışa katılması", "Yeniden katılmasına bakar, eksiğini gidermek yerine nesneye güvendiğini görmez."),
    ("İş arayan Cengiz'in, bahtının açılacağı günü sabırla bekleyip başvurularını ertelemesi", "Sabretmeyi emek sayar; Cengiz işe ulaşmak için bir şey yapmıyor.")]),
  veri="Selim yorumlardan yararlanıp öyküsünü geliştiriyor. Halil şansa, Nur nesneye, Cengiz bahtına güveniyor; üçü de sonuca götürecek emeği göstermiyor."),
37: on(dict(A="Kaya'yı bulur, Irmak'ın sonucu şansa bağladığını fark etmez.", B="Yamaçtaki evlerin konumunu değil şansını neden sayar.", D="Berk'in doğa yasaları, Irmak'ın şans dediğini ayırt etmez."),
  veri="Ekranda iki bölgeye aynı yağış düştüğü, dere yatağında 4, yamaçta 0 sel yaşandığı görülüyor. Farkı şans değil evlerin konumu oluşturmuştur."),
38: on(**sec("C", "3", [("1", "Eksiklerini görüp yeniden çalışmanın kara talih inancının karşılığı olduğunu görmez."), ("2", "Gaybı Allah'ın bildiği inancının falı düzelttiğini atlar."), ("4", "Güvenlik önlemi almanın ihmali kadere yüklemeyi düzelttiğini fark etmez.")]),
  tablo={"baslik": ["", "Yanlış anlayış", "Doğru anlayış"], "satirlar": [["1", "Başarısızlığı kara talihe bağlamak", "Eksiklerini görüp yeniden çalışmak"], ["2", "Geleceği falla öğrenmeye çalışmak", "Gaybı yalnızca Allah'ın bildiğine inanmak"], ["3", "Kırık aynayı uğursuzluk saymak", "Kırık aynanın yerine uğurlu bir ayna asmak"], ["4", "İş kazasını kadere yüklemek", "Güvenlik önlemlerini eksiksiz almak"]]},
  veri="Üçüncü satırda uğursuzluk inancının yerine 'uğurlu ayna' konmuştur. Bir nesneden uğur beklemek de aynı türden bir batıl inançtır.", sonuc="Hatalı satır 3'tür."),
39: on(dict(A="'Alnıma yazılmış' sözüyle 'hep kötü şey' sözünün yerini karıştırır.", C="Fırsat çıkmayacağı inancını, her şeyin yazılı olduğu inancıyla karıştırır.", D="Sürekli kötü olay beklemeyi, fırsat bulamamakla eşler."),
  veri="Birinci sözde kişi başına hep kötü şeyler geldiğini, ikincisinde yaşayacaklarının alnına yazıldığını, üçüncüsünde fırsatların ona gelmediğini söylüyor."),
41: on(dict(A="Kazayı önceden kaçınılmaz sayar, uyarma görevini bırakır.", B="Bugüne kadar kaza olmamasını güvende olmanın kanıtı sanır.", D="Duayı bakımın yerine koyar; tedbir alınmadan güvenmek tevekkül değildir."),
  veri="Makinelerin bakımı üç ay gecikmiş, müdür 'ne olacaksa o olur' diyor. Zehra Hanım'ın görevi tehlikeyi bildirmek ve önlem alınmasını sağlamaktır."),
42: on(dict(A="Üç kartı da doğru sayar; Ozan'ın kaderi çabasızlığa gerekçe yaptığını okumaz.", B="Kader inancını hareketsiz beklemek olarak anlar.", C="Defne'yi bulur, Ozan ile Defne'nin çeliştiğini görmez."),
  veri="Ozan, kader varsa çalışmaya gerek olmadığını savunuyor. Defne ve Sena ise insanın çabasını ve sorumluluğunu kader inancıyla birlikte ele alıyor."),
44: on(dict(A="Nazar boncuğunu kazayı önleyen bir tedbir, sabitlemeyi batıl inanç sayar.", C="Tesisat kontrolünün yangın riskini azaltan bir önlem olduğunu atlar.", D="Emniyet kemerini batıl inanç, uğurlu kalemi tedbir sayar."),
  veri="Kemer, tesisat kontrolü ve sabitleme zararı gerçekten azaltır. Boncuk ile uğurlu kalemin kazayı ya da sınav sonucunu etkilediğine ilişkin bir dayanak yoktur."),
48: on(dict(A="Tedbir almanın kader inancına uygun olduğunu bilmez.", B="Yazarın aktardığı yaygın bir davranışı, yazarın görüşü sanır.", D="IV. cümleyi düzelten doğru bilgiyi yanlış kabul eder."),
  veri="III. cümle bazı insanların davranışını aktarıyor. IV. cümle ise bu davranışı doğru buluyor ve günlerin şanssızlık getirdiğini söylüyor; V. cümle bunu düzeltiyor."),
49: on(dict(A="Önlem ve eğitimden sonra kazaların azaldığını gösteren son kutuyu okumaz.", C="Kazayı yerin uğursuzluğuna bağlar; şemada nedenler araştırılmıştır.", D="Araştırma basamağının önlem almayı sağladığını görmez."),
  veri="Şemada kaza, nedenlerin araştırılması, önlem alınması ve kazaların azalması sırayla verilmiştir. Azalma, alınan derse ve önleme bağlıdır."),
50: on(dict(A="Ayetteki 'ellerinizle işledikleriniz' ifadesini şanssızlık diye yorumlar.", B="Ayetin söylediğinin tersini seçer, insanın payını yok sayar.", D="Ayetin 'çoğunu affeder' bölümünü okumaz."),
  veri="Ayet, musibeti insanın elleriyle işlediklerine bağlıyor ve Allah'ın çoğunu affettiğini bildiriyor. Trafikteki kural ihlalleri de buna örnektir."),
2: dict(karar="yenile", kurgu="KG18", baglam_alani="oteldeki 13 numaralı oda", neden="1, 27 ve 45 ile aynı tedbirli-tedbirsiz yapı karşılaştırması",
  kok="Bir otelin görevlisi, “13 numaralı oda uğursuzdur, orada hep bir şey bozulur.” diyor. Otel müdürü bu sözü sınamak için odaların bir yıllık arıza kayıtlarını çıkardı.\n\n**Kayıtlara göre görevlinin sözüyle ilgili aşağıdakilerden hangisi söylenebilir?**",
  **sec("A", "Doğru değildir; 13 numaralı odanın arıza sayısı öteki odalara yakındır.", [
    ("Doğrudur; 13 numaralı odada yıl boyunca en az bir arıza yaşanmıştır.", "Yalnız 13'ün satırına bakar, bütün odalarda arıza olduğunu görmez."),
    ("Doğrudur; 13 numaralı oda, 12 numaralı odadan daha çok arızalanmıştır.", "İstediği karşılaştırmayı seçer; 11 ve 14 numaralı odalarda arıza daha fazladır."),
    ("Doğru değildir; 13 numaralı odada yıl boyunca arıza yaşanmamıştır.", "Doğru yargıya varır, tablodaki 4 arızayı okumadan yanlış gerekçe seçer.")]),
  ilke="Sayılara, günlere ya da nesnelere uğursuzluk yüklemek batıl bir inançtır; gerçek veriyle desteklenmez.", veri="Arıza sayıları 11'de 5, 12'de 3, 13'te 4, 14'te 6'dır. 13 en çok arızalanan oda değildir, öteki odalardan ayrılmaz.", sonuc="Görevlinin sözü kayıtlarla uyuşmaz.",
  uyaran="tablo", gorsel_islev="Odaların arıza sayıları yalnız tablodadır.",
  g=lambda y: tb(y, "Bir yıllık arıza kayıtları", ["Oda", "Arıza sayısı", "En sık arıza"], [["11", "5", "Musluk"], ["12", "3", "Lamba"], ["13", "4", "Musluk"], ["14", "6", "Klima"]], [.7, 1, 1.2])),
3: dict(karar="yenile", kurgu="KG4", baglam_alani="asansör bakımı", neden="37 ile aynı dere yatağı-yamaç karşılaştırması",
  kok="Bakımı yapılmayan asansörü kullanan bir kişi yaralandı. Bina yöneticisi, kendisinin sorumlu olmadığını dört adımda anlatmaya çalıştı.\n\n**Yöneticinin düşünce zincirindeki ilk hatalı adım hangisidir?**",
  **sec("D", "4", [
    ("1", "Allah'ın her şeyi bilmesinin iman esaslarından olduğunu bilmez."),
    ("2", "Kazanın da Allah'ın bilgisi içinde olduğunu yanlış sanır."),
    ("3", "Bakımı erteleme kararını yöneticinin kendi isteğiyle verdiğini görmez.")]),
  ilke="Allah'ın olacakları bilmesi, insanın seçimini ve bu seçimden doğan sorumluluğunu ortadan kaldırmaz.", veri="İlk iki adım Allah'ın bilgisini, üçüncü adım yöneticinin kendi seçimini doğru anlatır. Dördüncü adım, bu seçime rağmen sorumluluğu reddeder.", sonuc="İlk hata 4. adımdadır.",
  uyaran="belge", gorsel_islev="Yöneticinin düşünce adımları yalnız görseldedir.",
  g=lambda y: tb(y, "Yöneticinin açıklaması", ["Adım", "Düşünce"], [["1", "Allah olmuş ve olacak her şeyi bilir."], ["2", "Asansör kazası da Allah'ın bilgisi içindedir."], ["3", "Bakımı erteleme kararını, para harcamamak için ben verdim."], ["4", "Allah kazayı bildiğine göre bu kazada benim sorumluluğum yoktur."]], [.5, 3], C.KOYU)),
6: dict(karar="yenile", kurgu="KG3", baglam_alani="trafik kazası tutanağı", neden="30 ile aynı iki köy ve heyelan olayı",
  kok="Yağmurlu bir günde virajda yoldan çıkan sürücü, “Kaderimde varmış, elimden bir şey gelmezdi.” dedi. Polis, olay yerinde bir kaza tutanağı düzenledi.\n\nI. Sürücü, kazadan önce hız kuralını çiğnemiştir.\nII. Lastiklerin durumu, kaza riskini artırmıştır.\nIII. Yağmur yağmasaydı bu kazanın olmayacağı kesindir.\n\n**Tutanağa göre bu yargılardan hangilerine ulaşılabilir?**",
  **sec("B", "I ve II", [
    ("Yalnız I", "Hız ihlalini bulur, lastik dişinin sınırın altında kaldığını karşılaştırmaz."),
    ("I ve III", "Yağmuru kazanın tek nedeni sayar; hız ve lastik kuru yolda da risklidir."),
    ("II ve III", "Hız satırındaki iki sayıyı karşılaştırmaz, yağmurla ilgili kesin yargıyı doğru sanır.")]),
  ilke="İnsan kendi ihmalinden doğan zararı kadere yükleyemez; hangi önlemlerin alınmadığına bakılır.", veri="Sınır 50 iken hız 82 km/sa'tir (I). Diş derinliği en az 1,6 mm olmalıyken 0,9 mm'dir (II). Tutanak, kuru havada kazanın olmayacağını göstermez (III).", sonuc="I ve II'ye ulaşılabilir.",
  uyaran="belge", gorsel_islev="Hız ve lastik ölçümleri yalnız tutanaktadır.",
  g=lambda y: tb(y, "Kaza tespit tutanağı", ["Ölçülen", "Sonuç", "Kural"], [["Aracın hızı", "82 km/sa", "En çok 50 km/sa"], ["Lastik diş derinliği", "0,9 mm", "En az 1,6 mm"], ["Hava", "Yağmurlu", "-"], ["Emniyet kemeri", "Takılı", "Zorunlu"]], [1.3, 1, 1.2])),
8: dict(karar="yenile", kurgu="KG10", baglam_alani="emniyet kemeri ve kaza", neden="31 ile aynı iki mutfak karşılaştırması; görselde işaretler bozuk", gorsel=None, uyaran="metin",
  kok="Trafik dersinde Tolga, “Kurallara uyan sürücü asla zarar görmez, bu yüzden Allah'a güvenmesine de gerek kalmaz.” dedi.\n\n**Tolga'nın bu genellemesini çürüten örnek aşağıdakilerden hangisidir?**",
  **sec("C", "Hızına uyup kemerini takan sürücü, başka bir aracın çarpmasıyla hafif yaralandı.", [
    ("Kemerini takmayan ve hız yapan sürücü, o gün hiçbir kaza yaşamadan evine döndü.", "Kurala uymayan bir sürücü seçer; genelleme kurala uyanlarla ilgilidir."),
    ("Kemerini takmayan ve hız yapan sürücü, ani frende başını cama çarparak yaralandı.", "Kuralın gerekliliğini gösteren örneği, genellemeyi çürüten örnek sanır."),
    ("Hızına uyup kemerini takan sürücü, yoldaki çukuru zamanında görerek durabildi.", "Kurala uyan sürücüyü seçer ama bu örnek genellemeyi destekler.")]),
  ilke="Tedbir zararı azaltır ama sonucu kesinleştirmez; bu yüzden insan tedbir alır ve Allah'a güvenir. Genellemeyi, koşula uyup sonuca uymayan örnek çürütür.", veri="Genelleme 'kurala uyan zarar görmez' diyor. C'deki sürücü kurala uymuş ama yaralanmıştır.", sonuc="Çürüten örnek C'dir."),
18: dict(karar="yenile", kurgu="KG14", baglam_alani="uğurlu taş taşıyan yüzücü", neden="40 ve 49 ile aynı kaza sonrası adım sıralaması",
  kok="Öğretmen, davranışları iki soruya göre numaralandıran bir çizelge hazırladı. Yüzücü Buse her gün antrenman yapıyor; yarıştan önce de çantasına bir taş koyup “Bana kazandıran bu taş olacak.” diyor.\n\n**Çizelgeye göre Buse'nin tutumu kaç numaralı bölüme yazılmalıdır?**",
  **sec("B", "2", [
    ("1", "Antrenman yapmasına bakar, sonucu taşa bağladığını atlar."),
    ("3", "Çalıştığını okumaz; ayrıca sonucu Allah'a bıraktığını sanır."),
    ("4", "Taşa güvendiğini görür, her gün antrenman yaptığını gözden kaçırır.")]),
  ilke="Doğru tutum, elinden geleni yapıp sonucu Allah'a bırakmaktır. Bir nesneden uğur beklemek batıl inançtır.", veri="Buse her gün antrenman yapıyor: birinci satır. Sonucu taşın sağlayacağını düşünüyor: ikinci sütun. İkisinin kesişiminde 2 vardır.", sonuc="Buse'nin tutumu 2 numaralı bölüme yazılır.",
  uyaran="tablo", gorsel_islev="Bölüm numaraları ve ölçütler yalnız çizelgededir.",
  g=lambda y: tb(y, None, ["", "Sonucu Allah'a bırakıyor", "Sonucu şansa ya da bir nesneye bağlıyor"], [["Elinden geleni yapıyor", "1", "2"], ["Elinden geleni yapmıyor", "3", "4"]], [1.1, 1, 1.3], C.KOYU, 13)),
19: dict(karar="yenile", kurgu="KG15", baglam_alani="apartman toplantısı tutanağı", neden="23 ve 47 ile aynı doğru-yanlış yargı kartı",
  kok="Bir sitenin bahçesindeki salıncağın zinciri koptu, bir çocuk düşüp hafif yaralandı. Site sakinleri toplandı ve konuşulanlar tutanağa yazıldı.\n\n**Tutanağa göre hangi sakin, bir ihmalin sonucunu kadere yüklemektedir?**",
  **sec("B", "Barış", [
    ("Aylin", "'Allah korudu' sözünü ihmale bahane sanır; Aylin yalnız şükrediyor."),
    ("Ceyda", "Onarımın geciktiğini söylemesine bakar; Ceyda sorumluluğu üstleniyor."),
    ("Deniz", "'Allah'a emanet' sözünü yanlış anlar; Deniz önce onarım istiyor.")]),
  ilke="Allah'ı anmak ya da O'na güvenmek yanlış değildir; yanlış olan, bilinen bir ihmali kaderle örtmektir.", veri="Barış zincirin paslandığını bir ay önce görmüş, haber vermemiş ve düşmeyi 'olacağı varmış' diye açıklamıştır.", sonuc="İhmalini kadere yükleyen Barış'tır.",
  uyaran="belge", gorsel_islev="Sakinlerin sözleri yalnız tutanaktadır.",
  g=lambda y: tb(y, "Site toplantısı tutanağı", ["Sakin", "Sözü"], [["Aylin", "“Çok şükür Allah korudu, çocuk hafif atlattı.”"], ["Barış", "“Zincirin paslandığını bir ay önce gördüm ama söylemedim. Demek ki olacağı varmış.”"], ["Ceyda", "“Para toplamayı ben geciktirdim, onarım bu yüzden yapılamadı.”"], ["Deniz", "“Salıncağı onartalım, çocuklar Allah'a emanet oynasın.”"]], [.6, 3])),
23: dict(karar="yenile", kurgu="KG6", baglam_alani="radyo programı", neden="19 ve 47 ile aynı doğru-yanlış yargı kartı",
  kok="Bir radyo programında sunucu, mesaj gönderen dinleyiciye cevap verdi. Programı sonradan açan Rüya, dinleyicinin mesajını duyamadı ama sunucunun cevabını not aldı.\n\n**Sunucunun cevabına göre dinleyicinin mesajı aşağıdakilerden hangisi olabilir?**",
  **sec("C", "“Kısmetimde varsa iş beni bulur, aramama gerek yok.”", [
    ("“Altı aydır başvuru yapıyorum, sonuçları bekliyorum.”", "Sunucunun 'ilk adımı bugün at' dediğini okumaz; bu dinleyici zaten çabalıyor."),
    ("“İş buldum ama evime uzak, kabul etmeli miyim?”", "Sunucunun kayıt ve özgeçmiş önerilerinin iş arayana yönelik olduğunu görmez."),
    ("“İşe salı günü başlayacağım, uğursuz olur mu?”", "Bir batıl inanç seçer ama cevapta günlerin uğursuzluğundan söz edilmiyor.")]),
  ilke="Kısmet, çabayı bırakmanın gerekçesi değildir; insan rızkını aramakla sorumludur.", veri="Sunucu kısmetin 'oturarak beklemek' olmadığını söylüyor, iş kurumuna kayıt ve özgeçmiş öneriyor. Demek ki dinleyici aramadan bekliyor.", sonuc="Cevaba uyan mesaj C'dir.",
  uyaran="belge", gorsel_islev="Sunucunun cevabı yalnız Rüya'nın notundadır.",
  g=lambda y: defter(y, "Rüya'nın notu: Sunucunun cevabı", ["“Kısmet, oturup kapının çalınmasını beklemek değildir.”", "“İlk adımı bugün at: İş kurumuna kaydol, özgeçmişini yaz.”", "“Elinden geleni yap, sonra Allah'a güven.”"])),
29: dict(karar="yenile", kurgu="KG18", baglam_alani="aynı fal yorumunu gönderen uygulama", neden="21 ve 33 ile aynı grafikten yüzde hesabı; gayb inancıyla ilgisi zayıf", gorsel=None, uyaran="metin",
  kok="Bilişim kulübü, fincan fotoğrafı yükleyenlere “geleceğini” yazan bir uygulamayı inceledi. Kulüp, uygulamanın fincana göre yorum yapmadığını kanıtlamak istiyor.\n\n**Bu iddiayı en güçlü biçimde kanıtlayan gözlem aşağıdakilerden hangisidir?**",
  **sec("D", "Boş bir duvar ve üç ayrı fincan fotoğrafına aynı yorumun gelmesi", [
    ("Yorumların fotoğraf yüklendikten bir dakika sonra gelmesi", "Hızı kanıt sayar; sürenin kısa olması yorumun neye dayandığını göstermez."),
    ("Uygulamayı kullananların çoğunun yorumları eğlenceli bulması", "Beğeniyi kanıt sanır; beğenilmesi yorumun kaynağıyla ilgili değildir."),
    ("Gelen yorumlarda gelecekle ilgili olumlu sözlerin bulunması", "Yorumun içeriğine bakar, fotoğrafla ilişkisini sınamaz.")]),
  ilke="Gaybı yalnız Allah bilir; fal, gerçek bir bilgiye dayanmaz. Bir iddiayı, onunla doğrudan ilgili gözlem kanıtlar.", veri="Yorum fincana dayansaydı farklı fincanlara farklı yorum gelirdi, duvar fotoğrafına ise yorum yapılamazdı.", sonuc="En güçlü kanıt, farklı fotoğraflara aynı yorumun gelmesidir."),
31: dict(karar="yenile", kurgu="KG17", baglam_alani="kayısı bahçesinde don", neden="8 ile aynı iki mutfak karşılaştırması",
  kok="Kayısı yetiştiren Sabri Bey, bir akşam telefonuna gelen uyarıyı okudu ama bahçeye gitmedi. Sabah çiçeklerin çoğunun donduğunu görünce “Bahtım kara, ne yapsam boş.” dedi.\n\n**Uyarı mesajı ve anlatılanlara göre yapılabilecek en doğru değerlendirme aşağıdakilerden hangisidir?**",
  **sec("D", "Don doğa olayıdır; Sabri Bey'in önlem almaması zararın büyümesinde etkilidir.", [
    ("Don doğa olayıdır; bu nedenle zararda Sabri Bey'in hiçbir payı yoktur.", "Mesajdaki önlemlerin zararı azaltabileceğini görmez."),
    ("Sabri Bey önlem alsaydı o gece hava sıcaklığı sıfırın altına inmezdi.", "Önlemin zararı değil, doğa olayını değiştireceğini sanır."),
    ("Sabri Bey önlem alsaydı çiçeklerin hiçbirinin donmayacağı kesindi.", "Mesajdaki 'azaltır' ifadesini kesin koruma diye okur.")]),
  ilke="Doğa olayları Allah'ın koyduğu yasalara göre gerçekleşir; insan bunlara karşı tedbir almakla sorumludur, ihmalini bahtına yükleyemez.", veri="Mesaj sıcaklığın −4 dereceye düşeceğini bildiriyor ve zararı azaltan iki önlem öneriyor. Sabri Bey ikisini de yapmamıştır.", sonuc="Don önlenemez ama zararı azaltmak Sabri Bey'in elindeydi.",
  uyaran="belge", gorsel_islev="Uyarının saati, sıcaklık ve önlemler yalnız mesajdadır.",
  g=lambda y: svgyaz(y, C.sohbet([("Tarım Müdürlüğü · 17.40", "Bu gece sıcaklık −4 dereceye düşecektir. Çiçekteki ağaçlar için don riski vardır.", "sol"), ("Tarım Müdürlüğü · 17.42", "Rüzgâr pervanesini çalıştırmak ve fidanları örtmek zararı azaltır.", "sol")], "Don uyarısı"))),
40: dict(karar="yenile", kurgu="KG8", baglam_alani="aile bütçesiyle tedbir seçme", neden="ezbere sıralama; 18 ile aynı iş",
  kok="Deprem riski yüksek bir ilçede yaşayan Aydın ailesi, bu ay bir tedbir almak istiyor. Tedbirin deprem zararını azaltması, 3.000 TL'yi aşmaması ve bir hafta içinde bitmesi gerekiyor.\n\n**Tabloya göre ailenin seçmesi gereken iş aşağıdakilerden hangisidir?**",
  **sec("A", "Dolapları duvara sabitlemek", [
    ("Kapıya hırsız alarmı taktırmak", "Ucuz ve kısa süreli bir tedbir seçer, deprem ölçütünü karşılamadığını atlar."),
    ("Binanın kolonlarını güçlendirmek", "Depreme karşı en etkili işi seçer, bütçeyi ve süreyi aşar."),
    ("Kapıya at nalı asmak", "Bütçeye ve süreye bakar, uğur beklentisini gerçek bir tedbir sanır.")]),
  ilke="Tedbir, zararı gerçekten azaltan davranıştır; uğur getirdiğine inanılan nesneler tedbir değildir.", veri="Alarm hırsızlığa karşı bir tedbirdir. Güçlendirme 180.000 TL ve 3 aydır. At nalı bir inanıştır. Dolapları sabitlemek 2.500 TL ve 1 gündür.", sonuc="Üç ölçütü birlikte karşılayan iş dolapları sabitlemektir.",
  uyaran="tablo", gorsel_islev="Maliyet, süre ve etki bilgileri yalnız tablodadır.",
  g=lambda y: tb(y, "Aydın ailesinin seçenekleri", ["İş", "Maliyet", "Süre", "Ne işe yarar?"], [["Dolapları duvara sabitlemek", "2.500 TL", "1 gün", "Sarsıntıda devrilmeyi önler."], ["Kapıya hırsız alarmı taktırmak", "1.900 TL", "2 gün", "Kapı zorlanınca ses çıkarır."], ["Kolonları güçlendirmek", "180.000 TL", "3 ay", "Binanın yıkılma riskini azaltır."], ["Kapıya at nalı asmak", "400 TL", "1 gün", "Uğur getirdiği söylenir."]], [1.4, 1, .7, 1.4], C.ANA, 11.5)),
43: dict(karar="yenile", kurgu="KG11", baglam_alani="uğurlu bileklik deneyi", neden="9 ile aynı fal-plan karşılaştırması", gorsel=None, uyaran="metin",
  kok="Basketbolcu Eren, uğurlu saydığı bileklik kolundayken daha çok basket attığını söylüyor. Arkadaşları bu inancın bir dayanağı olup olmadığını atış denemesiyle sınayacak.\n\n**Sonucun yalnız bilekliğe bağlanabilmesi için hangi deneme yapılmalıdır?**",
  **sec("A", "Eren aynı çizgiden bileklikli ve bilekliksiz 50'şer atış yapar.", [
    ("Eren bileklikli yakından, bilekliksiz uzaktan 50'şer atış yapar.", "Uzaklığı da değiştirir; fark atış mesafesinden kaynaklanabilir."),
    ("Eren bileklikli, takım kaptanı bilekliksiz aynı çizgiden 50'şer atış yapar.", "Atış yapan kişiyi değiştirir; fark oyuncuların becerisinden kaynaklanabilir."),
    ("Eren aynı çizgiden yalnız bileklikli olarak iki kez 50'şer atış yapar.", "Bilekliksiz atış olmadığından karşılaştırma yapamaz.")]),
  ilke="Nesnelere uğur yüklemek batıl bir inançtır; böyle bir iddia, tek koşulun değiştiği adil bir denemeyle sınanabilir.", veri="B'de uzaklık, C'de oyuncu da değişiyor; D'de bilekliksiz durum yok. A'da kişi, çizgi ve atış sayısı aynı, yalnız bileklik farklıdır.", sonuc="Uygun deneme A'dır."),
45: dict(karar="yenile", kurgu="KG18", baglam_alani="asma köprü haberi", neden="1 ile aynı iki bina raporu",
  kok="Bir mesire yerinde asma köprü koptu. İşletmeci, gazeteye “Böyle olacağı varmış, bizim yapabileceğimiz bir şey yoktu.” dedi.\n\n**Haberdeki bilgilerden hangisi işletmecinin bu sözünü çürütmektedir?**",
  **sec("A", "Köprüye, levhadaki sınırdan fazla kişinin alınması", [
    ("Köprünün on iki yıl önce ahşap ve çelikten yapılması", "Köprünün yaşını ihmal sanır; haberde bu yaşın sakıncalı olduğu yazmıyor."),
    ("Olayın kalabalık bir bayram gününde yaşanması", "Günü neden sayar; kalabalığı köprüye almamak işletmecinin elindeydi."),
    ("Yaralanan altı kişinin aynı gün taburcu edilmesi", "Olayın sonucuna bakar; bu bilgi öncesinde ne yapılabileceğini göstermez.")]),
  ilke="Önlenebilecek bir zararı kadere yüklemek yanlıştır. 'Yapabileceğimiz yoktu' sözünü, yapılmayan bir önlem çürütür.", veri="Levhada en çok 40 kişi yazıyor, olay anında köprüde 75 kişi var. Sayıyı sınırlamak işletmecinin göreviydi.", sonuc="Sözü çürüten bilgi, sınırın üstünde kişi alınmasıdır.",
  uyaran="belge", gorsel_islev="Köprüdeki kişi sayısı ve levhadaki sınır yalnız haberdedir.",
  g=lambda y: gazete(y, "VADİ HABER", "Asma köprü koptu", ["Bayramın ikinci günü mesire yerindeki asma köprünün halatı koptu. Yaralanan altı kişi aynı gün taburcu edildi.", "On iki yıl önce ahşap ve çelikten yapılan köprünün girişindeki levhada “En çok 40 kişi” yazıyor. Görüntülere göre halat koptuğunda köprüde 75 kişi vardı."])),
47: dict(karar="yenile", kurgu="KG7", baglam_alani="atasözleri", neden="19 ve 23 ile aynı doğru-yanlış yargı kartı", gorsel=None, uyaran="metin",
  kok="Bir öğrenci, “İnsan tedbir almalı ve yaptıklarının sonucunu üstlenmelidir.” düşüncesini anlatacak atasözleri arıyor.\n\nI. Eşeğini sağlam bağla, sonra Allah'a ısmarla.\nII. Ne ekersen onu biçersin.\nIII. Sakınan göze çöp batar.\nIV. Kısmetinde ne varsa kaşığında o çıkar.\n\n**Bu öğrencinin seçmesi gereken atasözleri aşağıdakilerin hangisinde verilmiştir?**",
  **sec("A", "I ve II", [
    ("I ve III", "'Sakınan' sözcüğüne bakar; III, sakınmanın işe yaramadığını anlatır."),
    ("II ve IV", "IV'ün sonucu kısmete bağladığını, davranıştan söz etmediğini görmez."),
    ("III ve IV", "Öğrencinin düşüncesine ters düşen iki sözü bir araya getirir.")]),
  ilke="İnsan önce tedbir alır, sonra Allah'a güvenir; davranışlarının sonucundan da sorumludur.", veri="I tedbir ve güveni, II davranış-sonuç ilişkisini anlatır. III sakınmayı boş gösterir, IV sonucu yalnız kısmete bağlar.", sonuc="Uygun atasözleri I ve II'dir."),
}
O = {
1: on(kurgu="KG14", parts=[
  ("Şemadaki boş kutulara yanlış anlayışların adlarını yazınız.", "Soldan sağa: alın yazısı, kara talih (kara baht), kısmetsizlik.", 6, (4, "Her doğru ad 2 puandır; iki kutuyu doğru dolduran cevap 4, bir kutuyu doğru dolduran cevap 2 puan alır.")),
  ("Bu üç anlayışın insanı hangi davranıştan uzaklaştırdığını bir örnekle açıklayınız.", "Çaba göstermekten uzaklaştırır. Örneğin \"Kısmetim yok.\" diyen kişi iş başvurusu yapmayı bırakır.", 4, (2, "Çabayı ya da sorumluluğu yazıp örnek vermeyen cevap 2 puan alır."))]),
2: dict(karar="yenile", kurgu="KG15", baglam_alani="siste araç kullanan sürücüler", neden="T1 ile aynı iki bina olayı",
  kok="Sisli bir sabah aynı yoldan geçen üç sürücünün bilgileri trafik ekiplerince kaydedildi. Kaza yapan Vedat, “Sis çıktı, kaderimiz buymuş.” dedi.",
  parts=[
  ("Vedat'ı öteki iki sürücüden ayıran iki davranışı tablodan bularak yazınız.", "Daha hızlı gitmesi (95 km/sa) ve öndeki araca daha yakın olması (10 m).", 4, (2, "İki davranıştan yalnız birini tablodaki değeriyle yazan cevap 2 puan alır.")),
  ("Vedat'ın sözünü, sisin üç sürücü için de aynı olduğunu dikkate alarak değerlendiriniz.", "Doğru değildir. Sis herkes için aynıydı; hızını azaltıp mesafe bırakanlar kaza yapmadı. Vedat kendi ihmalinin sonucunu kadere yüklüyor.", 6, (3, "\"Doğru değildir\" deyip sürücüleri karşılaştırmayan ya da yalnız karşılaştırıp yargıya varmayan cevap 3 puan alır."))],
  uyaran="tablo", gorsel_islev="Hız ve mesafe değerleri yalnız tablodadır.",
  g=lambda y: tb(y, "Görüş uzaklığı: 60 m", ["Sürücü", "Hız", "Öndeki araca uzaklık", "Sonuç"], [["Nalan", "40 km/sa", "55 m", "Güvenle geçti"], ["Vedat", "95 km/sa", "10 m", "Öndeki araca çarptı"], ["Yavuz", "45 km/sa", "50 m", "Güvenle geçti"]], [.8, .9, 1.2, 1.3])),
3: on(kurgu="KG3", parts=[
  ("Ayete göre gaybı kimin bildiğini yazınız.", "Yalnızca Allah.", 3, None),
  ("Ayetle bağdaşmayan iki yaygın uygulamayı, neden bağdaşmadığını belirterek yazınız.", "Fala baktırmak ve burç yorumuna göre karar vermek; ikisi de geleceğin insanlarca bilinebileceği iddiasına dayanır.", 6, (3, "Bir uygulamayı nedeniyle ya da iki uygulamayı neden belirtmeden yazan cevap 3 puan alır."))]),
4: dict(karar="yenile", kurgu="KG4", baglam_alani="şans taşı ilanı", neden="T4 ile aynı dört batıl inanç kartı",
  kok="Voleybol seçmelerine hazırlanan Pelin, internette bir ilan gördü ve “Antrenman yerine bunu mu alsam?” diye düşündü.",
  parts=[
  ("İlandaki iddialardan kader inancıyla bağdaşmayan ikisini yazınız.", "Taşın şans getireceği (sınavı, maçı kazandıracağı) ve taşın kazalardan koruyacağı.", 4, (2, "İlandaki iddialardan yalnız birini doğru yazan cevap 2 puan alır.")),
  ("Bu iddialardan birinin neden yanlış olduğunu açıklayınız.", "Bir taşın sonucu değiştirme gücü yoktur; başarı insanın emeğiyle, korunma tedbirle ilgilidir ve sonuç Allah'ın takdirindedir.", 4, (2, "\"Batıl inançtır\" yazıp nedenini belirtmeyen cevap 2 puan alır.")),
  ("Pelin'e, seçmelere doğru biçimde hazırlanması için bir öneri yazınız.", "Eksik olduğu vuruşları düzenli çalışması, ardından sonucu Allah'a bırakması.", 3, (1, "\"Çalışsın\" gibi, seçmelere özgü bir iş ya da güvenme belirtmeyen genel cevap 1 puan alır."))],
  uyaran="belge", gorsel_islev="Satıcının iddiaları yalnız ilandadır.",
  g=lambda y: svgyaz(y, C.sohbet([("Şans Dükkânı", "Mavi şans taşı 750 TL! Yanında taşı, girdiğin her sınavı ve maçı kazan.", "sol"), ("Şans Dükkânı", "Seni kazalardan da korur. Almayanın işi rast gitmez!", "sol")], "İlan"))),
5: on(kurgu="KG14", parts=[
  ("Ailenin not ettiği davranışları “tedbir” ve “batıl inanç” olarak iki gruba ayırınız.", "Tedbir: emniyet kemeri, deprem çantası, tesisat kontrolü. Batıl inanç: uğurlu kalem, nazar boncuğuyla kazadan korunacağını sanmak, burç yorumuna göre karar vermek.", 6, (3, "Her doğru yerleştirme 1 puandır; üç davranışı doğru yerleştiren cevap 3 puan alır.")),
  ("Ayırırken kullandığınız ölçütü yazıp bu ölçütü listede olmayan bir davranışa uygulayınız.", "Ölçüt: Davranış zararı gerçekten azaltıyor mu? Örneğin kask takmak darbeyi azalttığı için tedbirdir; at nalı asmak azaltmadığı için batıl inançtır.", 5, (2, "Ölçütü yazıp yeni bir davranışa uygulamayan ya da ölçütsüz örnek veren cevap 2 puan alır."))]),
6: dict(karar="yenile", kurgu="KG15", baglam_alani="keman seçmesi", neden="T14 ile birebir aynı iş başvurusu olayı",
  kok="Gençlik orkestrasına ikinci kez kabul edilmeyen Sevim, jüri kâğıdını okumadan “Kısmetim kapalı, kemanı bırakıyorum.” dedi.",
  parts=[
  ("Jüri kâğıdına göre Sevim'in ilk seçmeden bu yana geliştirdiği ve hâlâ eksik kalan yönünü yazınız.", "Geliştirdiği: nota okuma (45'ten 80'e). Eksik kalan: ritim (50'den 52'ye).", 4, (2, "Yönlerden yalnız birini puanlarıyla doğru belirleyen cevap 2 puan alır.")),
  ("Jüri kâğıdındaki bilgilerin “Kısmetim kapalı.” sözünü neden çürüttüğünü açıklayınız.", "Çalıştığı yönde puanı yükselmiştir; demek ki sonucu kısmeti değil çabası etkilemektedir. Kabul edilmemesinin nedeni de bellidir: ritim eksikliği.", 5, (2, "Sözün yanlış olduğunu yazıp puanlardaki değişmeyi kullanmayan cevap 2 puan alır.")),
  ("Sevim'e bir sonraki seçme için uygulanabilir bir öneri yazınız.", "Her gün metronomla ritim çalışması, sonra sonucu Allah'a bırakması.", 3, (1, "Ritim eksikliğine değinmeyen genel bir çalışma önerisi 1 puan alır."))],
  uyaran="tablo", gorsel_islev="İki seçmenin puanları yalnız jüri kâğıdındadır.",
  g=lambda y: tb(y, "Jüri kâğıdı: Sevim", ["Yön", "1. seçme", "2. seçme"], [["Nota okuma", "45", "80"], ["Ritim", "50", "52"], ["Ses temizliği", "70", "74"]], [1.4, 1, 1], C.KOYU)),
7: dict(karar="yenile", kurgu="KG17", baglam_alani="baraj gölünde boğulmalar", neden="T10 ile aynı baret-kaza grafiği",
  kok="Bir baraj gölünde yıllara göre yaşanan boğulma olaylarının sayısı grafikte verilmiştir. 2023 yılının başında göle cankurtaran görevlendirilmiş ve tehlikeli bölgeler çevrilmiştir.",
  parts=[
  ("2022 ve 2023 yıllarındaki olay sayılarını okuyup aradaki değişimi hesaplayınız.", "2022'de 13, 2023'te 5; olay sayısı 8 azalmıştır.", 3, (1, "İki sayıyı doğru okuyup farkı yazmayan ya da yanlış hesaplayan cevap 1 puan alır.")),
  ("Bu değişimin olası nedenini, verilen bilgiye dayanarak yazınız.", "2023 başında cankurtaran görevlendirilmesi ve tehlikeli bölgelerin çevrilmesi.", 3, (1, "Yalnız \"önlem alındı\" yazıp hangi önlem olduğunu belirtmeyen cevap 1 puan alır.")),
  ("“Boğulanların alnında böyle yazılıydı, önlem bir şeyi değiştirmez.” diyen birine grafikteki verilerle cevap yazınız.", "Önlemlerden sonra olaylar 13'ten 5'e, sonra 3'e düşmüştür; önlem zararı azaltır. Kader, tedbiri bırakmanın gerekçesi değildir.", 6, (3, "Görüşün yanlış olduğunu açıklayıp sayısal veri kullanmayan ya da yalnız veriyi aktaran cevap 3 puan alır."))],
  uyaran="grafik", gorsel_islev="Yıllara göre olay sayıları yalnız grafiktedir.",
  g=lambda y: svgyaz(y, C.sutun(["2021", "2022", "2023", "2024"], {"Olay": [14, 13, 5, 3]}, "Boğulma olayı sayısı"))),
8: dict(karar="yenile", kurgu="KG17", baglam_alani="lodos ve soba zehirlenmesi", neden="T3 ile aynı dere yatağı-yamaç karşılaştırması",
  kok="Lodoslu bir gecede sobadan sızan gazdan zehirlenen aile, komşuları sayesinde hastaneye ulaştı. Evin büyüğü “Yazılan başa gelir.” dedi. İtfaiye ertesi gün evde inceleme yaptı.",
  parts=[
  ("İtfaiye raporundan ailenin yerine getirmediği iki önlemi bulunuz.", "Bacanın iki yıldır temizletilmemesi ve lodos uyarısına rağmen sobanın gece söndürülmemesi (gaz alarmı bulunmaması da kabul edilir).", 4, (2, "Rapordaki eksiklerden yalnız birini yazan cevap 2 puan alır.")),
  ("Bu olayda doğa yasalarının payını ve insanın sorumluluğunu ayrı ayrı açıklayınız.", "Lodosun bacayı geri tepmesi Allah'ın koyduğu doğa yasalarına göre olur, insan bunu durduramaz. Bacayı temizletmek ve sobayı söndürmek ise insanın elindedir; bunları yapmamak kadere yüklenemez.", 7, (3, "Yalnız doğa yasasını ya da yalnız insanın sorumluluğunu açıklayan cevap 3 puan alır."))],
  uyaran="belge", gorsel_islev="Alınmayan önlemler yalnız rapordadır.",
  g=lambda y: tb(y, "İtfaiye inceleme raporu", ["İncelenen", "Durum"], [["Baca", "İki yıldır temizletilmemiş."], ["Lodos uyarısı", "18.00'de telefona ulaşmış, okunmuş."], ["Soba", "Gece boyunca yanık bırakılmış."], ["Gaz alarmı", "Evde yok."]], [1, 2])),
9: on(kurgu="KG14", parts=[
  ("Hadiste insana önerilen iki adımı sırasıyla yazınız.", "Önce tedbir almak (deveyi bağlamak), sonra Allah'a güvenmek (tevekkül).", 4, (2, "İki adımı ters sırayla ya da yalnız birini yazan cevap 2 puan alır.")),
  ("İskeleye korkuluk taktırmayıp “Allah korur.” diyen bir şantiye sorumlusunun tutumunu bu hadise göre değerlendiriniz.", "Sorumlu, hadisteki ilk adımı atlamıştır. Korkuluk, ağ ve kask gibi önlemler alınmadan Allah'a güvendiğini söylemek tevekkül değil ihmaldir.", 7, (3, "Tutumun yanlış olduğunu yazıp hadisteki hangi adımın atlandığını göstermeyen cevap 3 puan alır."))]),
10: on(kurgu="KG16", parts=[
  ("Tahtadaki adımları uygun sıraya koyunuz.", "L – K – M ya da L – M – K; nedenlerin araştırılması ilk sırada olmalıdır.", 4, (2, "Üç adımı yazıp L'yi ortaya yerleştiren cevap 2 puan alır; L sondaysa puan verilmez.")),
  ("Nedenleri araştırma adımının neden ilk sırada olması gerektiğini yazınız.", "Neyin eksik olduğu bilinmeden doğru önlem alınamaz ve doğru eğitim verilemez.", 3, (1, "Yalnız \"önemlidir\" yazıp öteki adımlarla ilişki kurmayan cevap 1 puan alır.")),
  ("“Kaderde varmış.” deyip bu adımları atlayan bir fabrikada bir yıl içinde neler olabileceğini açıklayınız.", "Kazanın nedeni sürer, eksikler giderilmez ve benzer kazalar yaşanabilir; kimse sorumluluk üstlenmemiş olur.", 5, (2, "\"Yine kaza olur\" yazıp atlanan adımlarla ilişkilendirmeyen cevap 2 puan alır."))]),
11: on(kurgu="KG4", parts=[
  ("Batuhan'ın notlarından yanlış olanların numaralarını belirleyiniz.", "2 ve 4.", 4, (2, "Yanlış notlardan yalnız birini bulan cevap 2 puan alır.")),
  ("Yanlış notları doğru biçimde yeniden yazınız.", "2: Günler uğurlu ya da uğursuz olmaz; işlerin sonucu günle ilgili değildir. 4: Fal geleceği bildirmez; gaybı yalnızca Allah bilir.", 8, (4, "İki nottan yalnız birini doğru düzelten cevap 4 puan alır."))]),
12: on(kurgu="KG15", parts=[
  ("İki ayetin insanın sorumluluğu hakkındaki ortak mesajını, ayetlerden birer ifadeyle göstererek yazınız.", "İnsanın başına gelenlerde kendi davranışının payı vardır: \"ellerinizle işledikleriniz\", \"kendi durumunu değiştirmedikçe\".", 5, (2, "Ortak mesajı yazıp ayetlerden ifade göstermeyen cevap 2 puan alır.")),
  ("Her yıl taşan derenin yatağını temizlemeyen bir köyün “Kaderimiz böyle.” sözünü bu ayetlerle değerlendiriniz.", "Köy, taşkında kendi ihmalinin payını görmelidir (I). Yatağı temizleyip önlem alarak durumunu değiştirmeye başlamalıdır (II).", 7, (3, "Yalnız ihmali ya da yalnız durumu değiştirme gereğini bir ayetle ilişkilendiren cevap 3 puan alır."))]),
13: dict(karar="yenile", kurgu="KG8", baglam_alani="parktaki yaşlı çınar", neden="T6 ile aynı iki köy ve heyelan olayı",
  kok="Bir parktaki asırlık çınarın dalı fırtınada kırıldı. Mahalle meclisine, bundan sonrası için üç öneri sunuldu. Uzman, ağacın sağlıklı olduğunu ama iki kuru dalın düşebileceğini bildirdi.",
  parts=[
  ("Hangi öneriyi seçeceğinizi, uzmanın görüşünü kullanarak gerekçesiyle yazınız.", "2. öneri. Ağaç sağlıklı olduğu için kesmek gerekmez; kuru dalları budamak ve altını çevirmek tehlikeyi azaltır.", 6, (3, "2. öneriyi seçip uzmanın görüşüne dayanmayan bir gerekçe yazan cevap 3 puan alır.")),
  ("1. önerideki düşüncenin dayandığı yanlış anlayışı açıklayınız.", "Olacakların önceden yazılı olduğunu ve önlemin işe yaramayacağını sanmaktadır; kaderi tedbirsizliğe gerekçe yapmaktadır.", 6, (3, "\"Alın yazısı\" adını yazıp tedbirle ilişkisini açıklamayan cevap 3 puan alır."))],
  uyaran="tablo", gorsel_islev="Üç önerinin içeriği yalnız tablodadır.",
  g=lambda y: tb(y, "Mahalle meclisine sunulan öneriler", ["Öneri", "İçerik"], [["1", "“Dal birinin üstüne düşecekse zaten düşer. Hiçbir şey yapmayalım.”"], ["2", "“Kuru dalları budatalım, iş bitene kadar altını çevirelim.”"], ["3", "“Bir daha dal düşmesin diye ağacı kökünden keselim.”"]], [.5, 3])),
14: dict(karar="yenile", kurgu="KG1", baglam_alani="müşterisi azalan iki lokanta", neden="T9 ile aynı fal-plan karşılaştırması",
  kok="Aynı caddedeki iki lokantanın müşterileri azaldı. Lokanta sahiplerinin yaptıkları ve üç ay sonraki durum tabloda verilmiştir.",
  parts=[
  ("İki lokanta sahibinin sorunun nedenine bakışını karşılaştırınız.", "Hakkı Bey nedeni dükkânın uğursuzluğunda arıyor; Gönül Hanım müşterilere sorup gerçek nedeni bulmaya çalışıyor.", 6, (3, "Yalnız bir lokanta sahibinin bakışını doğru açıklayan cevap 3 puan alır.")),
  ("Hakkı Bey'in “Dükkânın yeri uğursuz.” sözünü çürüten bilgiyi tablodan bulup açıklayınız.", "İki lokanta da aynı caddededir; Gönül Hanım'ın müşterisi 25'ten 60'a çıkmıştır. Sonucu yer değil, yapılan iş değiştirmiştir.", 6, (3, "Müşteri sayılarını yazıp aynı cadde ya da yapılan işle ilişki kurmayan cevap 3 puan alır."))],
  uyaran="tablo", gorsel_islev="Yapılanlar ve müşteri sayıları yalnız tablodadır.",
  g=lambda y: tb(y, "İki lokantanın üç ayı", ["", "Hakkı Bey", "Gönül Hanım"], [["İlk durum", "Günde 25 müşteri", "Günde 25 müşteri"], ["Yaptığı", "“Dükkânın yeri uğursuz.” deyip kapıya at nalı astı.", "Müşterilere sordu, yavaş servisi düzeltti."], ["Üç ay sonra", "Günde 18 müşteri", "Günde 60 müşteri"]], [.8, 1.3, 1.3])),
15: on(kurgu="KG4", parts=[
  ("Çevrenizde duyabileceğiniz, kaderle ilgili yanlış anlayış içeren iki söz yazınız.", "\"Alnımda ne yazıyorsa o olur.\", \"Kara bahtlıyım.\", \"Kaza kaderde varmış.\" vb.", 4, (2, "Yanlış anlayış içeren yalnız bir söz yazan cevap 2 puan alır.")),
  ("Yazdığınız sözlerden birini doğru anlayışa göre değiştirip okul gazetesi için üç cümlelik bir açıklama yazınız.", "Örneğin: \"Kaza kaderde varmış demek yerine neyi ihmal ettiğime bakarım. Çünkü tedbir almak benim sorumluluğumdur. Elimden geleni yaptıktan sonra Allah'a güvenirim.\"", 8, (4, "Sözü düzelten ama sorumluluk ya da tedbirle gerekçelendirmeyen cevap 4 puan alır."))]),
}
