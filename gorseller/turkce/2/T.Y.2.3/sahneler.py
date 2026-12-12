"""T.Y.2.3 Yazma kurallarını uygulayabilme · 2. sınıf (sayfa düzeni, kenar boşluğu, başlık yeri, satır ve sözcük aralığı, büyük harf gerektiren özel adlar, cümle sonu tonu).
Görselde harf yok: yazı satırları gri bantlarla gösterilir; noktalama ve harfler soruya eklenir."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.Y.2.3"


def sayfa(x, y, w, h, baslik="orta", kenar=True, girinti=True, egik=False, n=9):
    o = [rect(x, y, w, h, P["beyaz"], rx=6, sw=3)]
    if kenar: o.append(line(x + w * 0.12, y, x + w * 0.12, y + h, sw=2, color=P["kirmizi"]))
    sx = x + (w * 0.16 if kenar else w * 0.03); ex = x + w * 0.95
    by = y + h * 0.1
    bw = w * 0.36
    bx = {"orta": x + (w - bw) / 2 + (w * 0.05 if kenar else 0), "sol": sx, "sag": ex - bw}[baslik]
    o.append(rect(bx, by, bw, h * 0.045, P["koyu_gri"], rx=6, sw=0.01))
    for i in range(n):
        yy = y + h * 0.22 + i * h * 0.075
        o.append(line(x, yy + h * 0.03, x + w, yy + h * 0.03, sw=1.2, color=P["acik_mavi"]))
        x0 = sx + (w * 0.07 if (girinti and i in (0, 5)) else 0)
        x1 = ex if i not in (4, n - 1) else sx + (ex - sx) * 0.55
        if egik: o.append(f'<rect x="{x0 + (i % 3) * 8}" y="{yy}" width="{x1 - x0 - 20}" height="{h * 0.022}" rx="6" fill="{P["gri"]}" transform="rotate({-3 + (i % 4) * 2} {x0} {yy})"/>')
        else: o.append(rect(x0, yy, x1 - x0, h * 0.022, P["gri"], rx=6, sw=0.01))
    return "\n".join(o)


def V01():  # 4 sayfa: (1) başlık ortada, kenar boşluğu var (2) başlık solda (3) kenar boşluğu yok (4) satırlar eğri
    L, Hh = 380, 470
    hs = [[rect(-5, -5, L + 10, Hh + 10, "#F4F4F4", sw=0.01), sayfa(30, 20, 320, 430, **kw)] for kw in
          (dict(), dict(baslik="sol"), dict(kenar=False), dict(egik=True))]
    return izgara(hs, 4, L, Hh, bant=80)


def V02():  # 2 panel: dik ve düzenli yazı / eğik ve sıkışık yazı (satırlar)
    a = [rect(-5, -5, 810, 630, "#F4F4F4", sw=0.01), sayfa(150, 30, 500, 560)]
    b = [rect(-5, -5, 810, 630, "#F4F4F4", sw=0.01), sayfa(150, 30, 500, 560, egik=True, girinti=False)]
    return dizi(a, b)


def V03():  # sınıfta öğretmen tahtadaki satırları gösteriyor, Kerem defterine yazıyor
    t = tahta(820, 220, 560, 300) + satirlar(870, 270, 460, 5, ara=50, kal=14, renk="#DDE8E2")
    return S("ap_sinif", t, K("ogrt_k_yan_gosteren", 700, False, 560), masa(260, ZY, 330, 200), K("kerem_yan_oturan", 190))


def V04():  # mektup düzeni: sağ üstte tarih yeri, solda hitap yeri, satırlar, sağ altta imza yeri (boş kutular)
    s = Sahne(W, 900); x, y, w, h = 400, 30, 800, 840
    s.ekle(rect(x, y, w, h, P["beyaz"], rx=8, sw=3))
    for bx, by, bw in [(x + w - 270, y + 50, 220), (x + 60, y + 150, 260), (x + w - 300, y + h - 120, 250)]:
        s.ekle(rect(bx, by, bw, 60, "#FFF4D6", rx=8, sw=2.5, extra='stroke-dasharray="10 8"')); s.etiket_bandi(bx, by, bw, 60)
    s.ekle(satirlar(x + 120, y + 260, w - 180, 9, ara=52, kal=13))
    return s


def V05():  # zarf düzeni: sol üst gönderen, sağ alt alıcı satırları, pul
    s = Sahne(W, 800)
    s.ekle(rect(200, 100, 1200, 620, "#F6E7C8", rx=10, sw=3), rect(1210, 140, 150, 170, P["kirmizi"], rx=6, sw=2.5),
           satirlar(250, 160, 360, 3, ara=40, kal=12, son=0.7), satirlar(760, 470, 560, 4, ara=52, kal=14, son=0.6))
    return s


def V06():  # davetiye düzeni: üstte başlık, ortada resim, satırlar, sağ altta imza yeri
    return S(None, kart(450, 30, 700, 840, P["mor"], ("balonlar", 0.95), 3), rect(900, 760, 220, 50, "#FFF4D6", rx=8, sw=2.5, extra='stroke-dasharray="10 8"'))


def V07():  # sözcük aralığı (3 satır): düzenli aralık / bitişik / çok açık
    s = Sahne(W, 700); s.ekle(rect(150, 40, 1300, 620, P["beyaz"], rx=10, sw=3))
    duz = [(0, 160), (190, 120), (340, 200), (570, 140), (740, 180)]
    bit = [(0, 160), (162, 120), (284, 200), (486, 140), (628, 180)]
    acik = [(0, 160), (260, 120), (480, 200), (790, 140)]
    for r, kel in enumerate([duz, bit, acik]):
        y = 140 + r * 180
        s.ekle(line(200, y + 40, 1400, y + 40, sw=1.5, color=P["acik_mavi"]))
        for x, w in kel: s.ekle(rect(260 + x, y, w, 30, P["gri"], rx=10, sw=0.01))
        s.etiket_bandi(160, y - 10, 80, 60)
    return s


def V08():  # Ayşe tahtaya yazıyor (satırlar)
    t = tahta(600, 170, 760, 360) + satirlar(650, 230, 600, 5, ara=60, kal=16, renk="#DDE8E2", son=0.4)
    return S("ap_sinif", t, K("ayse_yan_yukari", 520))


def V09():  # özel ad mı? ızgara: Ece, şehir, kedi, bayrak, köpek, okul
    return nesneler([lambda L, Hh: kisi("ece_on_duz", L / 2, Hh - 20, 320), lambda L, Hh: parca("ap_sehir", L / 2, Hh, yukseklik=Hh),
                     "kedi", lambda L, Hh: turk_bayragi(L / 2 - 130, Hh / 2 - 85, 260), "kopek", "okul"], 3, boylar=[0, 0, 230, 0, 220, 230])


def V10():  # cümle sonu tonu (3 panel): Ece anlatıyor (nötr) / Kerem soruyor (şaşkın) / Ayşe sevinçle bağırıyor (mutlu)
    def p(ad, tip): return pzemin("#F2F8EC") + [pk(ad, 300, False, 400), balon(380, 40, 360, 190, 330, 220), yuz(560, 135, 70, tip)]
    return dizi(p("ece_yan_duz", "notr"), p("kerem_on_gosteren", "saskin"), p("ayse_on_duz", "mutlu"))


def V11():  # 2 panel: paragraf girintili sayfa / girintisiz sayfa
    a = [rect(-5, -5, 810, 630, "#F4F4F4", sw=0.01), sayfa(150, 30, 500, 560, girinti=True)]
    b = [rect(-5, -5, 810, 630, "#F4F4F4", sw=0.01), sayfa(150, 30, 500, 560, girinti=False)]
    return dizi(a, b)


def V12():  # form: üç farklı yerde boş kutu (sol üst, orta, sağ alt); imza nereye?
    s = Sahne(W, 900); x, y, w, h = 400, 30, 800, 840
    s.ekle(rect(x, y, w, h, P["beyaz"], rx=8, sw=3), rect(x + 250, y + 40, 300, 40, P["koyu_gri"], rx=8, sw=0.01))
    for i in range(6):
        yy = y + 140 + i * 80
        s.ekle(rect(x + 60, yy, 200, 16, P["gri"], rx=8, sw=0.01), rect(x + 300, yy - 14, 440, 44, P["beyaz"], rx=6, sw=2))
    for bx, by in [(x + 60, y + 640), (x + 280, y + 720), (x + 520, y + 640)]:
        s.ekle(rect(bx, by, 220, 80, "#FFF4D6", rx=8, sw=2.5, extra='stroke-dasharray="10 8"'))
    return s


def V13():  # kitap kapağına ad yazma: üç kapakta boş bant farklı yerde (üst, orta, alt)
    def kap(yer, renk):
        def f(L, Hh):
            x, y, w, h = L / 2 - 140, 20, 280, 380
            o = [rect(x, y, w, h, renk, rx=6, sw=3), esya("leylek", x + w / 2, y + h * 0.55, h * 0.4, capa="merkez")]
            by = {"ust": y + h * 0.06, "orta": y + h * 0.42, "alt": y + h * 0.82}[yer]
            o.append(bos_bant(x + w * 0.12, by, w * 0.76, h * 0.12))
            return "\n".join(o)
        return f
    return nesneler([kap("ust", P["mavi"]), kap("orta", P["yesil"]), kap("alt", P["turuncu"])], 3, (500, 420))


def V14():  # dikte: öğretmen kitaptan okuyor, Ece ve Yusuf yazıyor
    return S("ap_sinif", K("ogrt_e_yan_duz", 1350, True, 560), E("kitap_acik", 1265, ZY - 330, 60, capa="merkez"),
             masa(330, ZY, 300, 200), K("ece_yan_oturan", 260), masa(800, ZY, 300, 200), K("yusuf_yan_oturan", 730))


def V15():  # kartpostal düzeni: resim alanı sol, adres satırları sağ, pul ve boş ad kutusu
    s = Sahne(W, 900)
    s.ekle(rect(200, 120, 1200, 700, "#FFFDF6", rx=14, sw=3), kirp("kd", 240, 160, 540, 620, parca("ap_dag", 510, 780, yukseklik=620)),
           rect(240, 160, 540, 620, "none", rx=6, sw=3), line(830, 180, 830, 760, sw=2.5), rect(1220, 170, 130, 150, P["kirmizi"], rx=6, sw=2.5),
           satirlar(880, 420, 460, 4, ara=70, kal=10, son=1), rect(880, 680, 300, 60, "#FFF4D6", rx=8, sw=2.5, extra='stroke-dasharray="10 8"'))
    return s


PLAN = [
    ("V01", "seçenek ızgarası (sayfa)", "Başlık ortada / başlık solda / kenar boşluksuz / eğri satırlı", "K10 hata bulma, K2 doğru sayfa", "Başlık yeri, kırmızı kenar çizgisi", "4 alt bant", V01),
    ("V02", "karşılaştırma (2 panel)", "Düzenli sayfa / eğik, girintisiz sayfa", "K7, K13", "Satır düzeni", "2 panel bandı", V02),
    ("V03", "sahne", "Öğretmen tahtadaki satırları gösteriyor, Kerem yazıyor", "K2, BG", "Tahta", "tahta satırları", V03),
    ("V04", "belge şeması (mektup)", "Tarih, hitap, imza yerleri kesik çizgili kutu", "K8 bölüm yerleştirme, K6", "Kutu konumları", "3 kutu", V04),
    ("V05", "belge şeması (zarf)", "Sol üst gönderen, sağ alt alıcı satırları, pul", "K6, K2", "Satır yerleri", "yok", V05),
    ("V06", "belge (davetiye)", "Davetiye: resim, satırlar, sağ alt imza kutusu", "K8, K2", "İmza kutusu", "satırlar + kutu", V06),
    ("V07", "şema (sözcük aralığı)", "3 satır: düzenli / bitişik / çok açık aralık", "K10, K2", "Bant aralıkları", "3 satır başı etiketi", V07),
    ("V08", "sahne", "Ayşe tahtaya yazıyor (satırlar)", "K9, K2", "Satırların düzeni", "tahta", V08),
    ("V09", "seçenek ızgarası", "Ece, şehir, kedi, bayrak, köpek, okul", "K2 özel ad (büyük harf), K9", "Varlığın adı metinde", "6 alt bant", V09),
    ("V10", "olay dizisi (3 panel, balon+yüz)", "Ece anlatıyor (nötr) / Kerem soruyor (şaşkın) / Ayşe sevinçle bağırıyor", "K6 cümle sonu işareti eşleme", "Yüz ifadesi", "3 balon + bant", V10),
    ("V11", "karşılaştırma (2 panel)", "Paragraf başı girintili / girintisiz sayfa", "K10, K7", "Satır başı", "2 panel bandı", V11),
    ("V12", "belge (form)", "Form: satırlar ve üç kesik çizgili kutu", "K2 imza/tarih yeri", "Kutu konumları", "3 kutu", V12),
    ("V13", "seçenek ızgarası (kapak)", "Ad bandı üstte / ortada / altta kapaklar", "K2, K13", "Bant yeri", "kapak bantları + 3 alt bant", V13),
    ("V14", "sahne", "Dikte: öğretmen okuyor, Ece ve Yusuf yazıyor", "K2, BG", "Okuyan öğretmen", "yok", V14),
    ("V15", "belge (kartpostal)", "Dağ resmi, adres satırları, pul, boş ad kutusu", "K8, K6", "Bölümler", "satırlar + kutu", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Yazma kurallarını uygulayabilme", "2. sınıf Türkçe, 1. dönem. Görselde harf yok; yazı gri bantlarla. Hedef görselli oran %60 (bu kazanımda yazım soruları çoğunlukla metinli olacağından görsel daha az soruda kullanılır).", sys.argv)
