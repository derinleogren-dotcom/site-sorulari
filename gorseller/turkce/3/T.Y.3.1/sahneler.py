"""T.Y.3.1 Yazılı anlatım becerilerini yönetebilme · 3. sınıf (amaç, hedef okur, plan, kaynak, taslak, kontrol, paylaşım, ortam)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.Y.3.1"


def ust_kagit(x, y, w, h):  # masada yatan kağıt (yandan)
    return rect(x, y, w, h, P["beyaz"], rx=3, sw=2.5)


def V01():  # KARIŞIK yazma süreci (4 panel): kontrol (büyüteç) / düşünme / yazma / panoya asma -> doğru 2-3-1-4
    a = pzemin("#EEF4FB", P["ahsap"]) + [masa(320, PZ, 330, 170), pk("kerem_yan_oturan", 250), ust_kagit(410, PZ - 192, 150, 20), esya("buyutec", 470, PZ - 290, 110, capa="merkez")]
    b = pzemin("#EEF4FB", P["ahsap"]) + [masa(320, PZ, 330, 170), pk("kerem_yan_oturan", 250), dusunce(330, 40, 300, 190, 280, 250, esya("ampul", 480, 135, 120, capa="merkez"))]
    c = pzemin("#EEF4FB", P["ahsap"]) + [masa(320, PZ, 330, 170), pk("kerem_yan_egilmis", 240), ust_kagit(410, PZ - 192, 150, 20), esya("kalem", 450, PZ - 225, 70, capa="merkez")]
    d = pzemin("#EEF4FB") + [pano(330, 120, 380, 300, kagit(420, 150, 150, 220, 6)), pk("kerem_yan_yukari", 230)]
    return paneller([a, b, c, d], LW, LH)


def V02():  # hedef okur: dede, öğretmen, arkadaş (kime yazıyorum?)
    return nesneler(["dede_on_duz", "ogrt_e_on_duz", "yusuf_on_duz"], 3, (500, 420), boylar=[360, 360, 300])


def V03():  # amaca göre yazı: davetiye, mektup, afiş, alışveriş listesi
    return nesneler(["davetiye_bos", "mektup", lambda L, Hh: afis(L / 2 - 110, 20, 220, 320, P["yesil"], ("cinar", 0.9), 2),
                     lambda L, Hh: kagit(L / 2 - 95, 30, 190, 300, 7, renk="#FFF9DB", baslik=False)], 4, (380, 360), boylar=[250, 230, 0, 0])


def V04():  # zihin haritası: ortada orman, dallarda kurt, ceylan, akarsu, çınar (boş bantlar)
    s = Sahne(W, 900); cx, cy = 800, 450
    ucl = [(300, 190, "kurt"), (1300, 190, "ceylan"), (300, 710, "akarsu"), (1300, 710, "cinar")]
    for x, y, _ in ucl: s.ekle(line(cx, cy, x, y, sw=6, color=P["koyu_gri"]))
    s.ekle(circle(cx, cy, 170, P["acik_yesil"] if "acik_yesil" in P else "#E3F2DC", sw=4), esya("orman", cx, cy, 190, capa="merkez"))
    for x, y, ad in ucl:
        s.ekle(rect(x - 150, y - 140, 300, 230, P["beyaz"], rx=20, sw=3), esya(ad, x, y - 25, 160, capa="merkez"), rect(x - 130, y + 100, 260, 50, P["acik_gri"], rx=10, sw=2.5))
        s.etiket_bandi(x - 130, y + 100, 260, 50)
    return s


def taslak(x, y, w, h):
    o = [rect(x, y, w, h, P["beyaz"], rx=6, sw=3)]
    for i in range(8):
        yy = y + h * 0.12 + i * h * 0.1
        o.append(rect(x + w * 0.1, yy, w * 0.78, h * 0.028, P["gri"], rx=6, sw=0.01))
        if i in (1, 4, 6): o.append(line(x + w * 0.15, yy + h * 0.014, x + w * 0.6, yy + h * 0.014, sw=4, color=P["kirmizi"]))
    o.append(path(f"M{x + w * 0.85},{y + h * 0.35} C{x + w * 1.02},{y + h * 0.45} {x + w * 1.0},{y + h * 0.6} {x + w * 0.8},{y + h * 0.62}", "none", sw=3).replace('stroke="'+P["kontur"], 'stroke="'+P["mavi"]))
    o.append(ok_ucu(x + w * 0.8, y + h * 0.62, 180, P["mavi"], 16))
    return "\n".join(o)


def V05():  # taslak / temiz kopya
    a = [rect(-5, -5, 810, 630, "#F4F4F4", sw=0.01), taslak(170, 30, 460, 560)]
    b = [rect(-5, -5, 810, 630, "#F4F4F4", sw=0.01), kagit(170, 30, 460, 560, 8)]
    return dizi(a, b)


def V06():  # kaynak tarama: kütüphanede Ayşe; masada ansiklopedi ve tablet, yanında leylek bilgi kartı
    return S("ap_kutuphane", masa(560, ZY, 520, 230), K("ayse_yan_oturan", 460), nesne("ansiklopedi", 660, ZY - 238, 120) if False else E("kitap_yigini", 650, ZY - 236, 110),
             E("kitap_acik", 790, ZY - 236, 60), kart(880, ZY - 400, 190, 160, P["mavi"], ("leylek", 1), 1))


def V07():  # yazma ortamı: sessiz kütüphane / kalabalık sokak (Ece aynı defterle)
    a = [parka("ap_kutuphane"), masa(380, PZ, 330, 170), pk("ece_yan_oturan", 310), ust_kagit(470, PZ - 192, 150, 20)]
    b = [parka("ap_sokak"), esya("otobus", 560, PZ, 210), pk("ece_yan_egilmis", 260), ust_kagit(300, PZ - 270, 120, 20)]
    return dizi(a, b)


def V08():  # yazma araçları seçimi: akıllı telefon, kalem, boya kalemi, silgili kalem, cetvel, hat kalemi
    return nesneler(["akilli_telefon", "kalem", "boya_kalemi", "silgi_kalem", "cetvel", "hat_kalem"], 3, boylar=[220, 200, 220, 220, 120, 220])


def V09():  # Cumhuriyet Bayramı tebrik kartı: sınıfta Yusuf kart hazırlıyor, duvarda bayrak
    return S("ap_sinif", turk_bayragi(1080, 120, 300), masa(560, ZY, 460, 230), K("yusuf_yan_oturan", 460),
             kart(660, ZY - 362, 200, 130, P["kirmizi"], None, 1), E("boya_kalemi", 900, ZY - 236, 80))


def V10():  # plan şeması (giriş-gelişme-sonuç): otobüsle yola çıkış -> piknikte meyve sepeti -> eve dönüş
    s = Sahne(W, 600); xs = [120, 620, 1120]
    ics = [lambda x: esya("otobus", x + 180, 330, 190), lambda x: esya("meyve_sepeti", x + 180, 330, 200), lambda x: esya("mustakil_ev", x + 180, 400, 280)]
    for i, x in enumerate(xs):
        s.ekle(rect(x, 80, 360, 360, P["beyaz"], rx=18, sw=3), kirp(f"p{i}", x + 4, 84, 352, 352, ics[i](x)), rect(x, 460, 360, 90, P["acik_gri"], rx=12, sw=2.5))
        s.etiket_bandi(x, 460, 360, 90)
        if i < 2: s.ekle(line(x + 375, 260, x + 485, 260, sw=8), ok_ucu(x + 500, 260, 0, P["kontur"], 34))
    return s


def V11():  # kontrol listesi kartı: 4 satır ikon (başlık, satır düzeni, silgi, büyüteç) + kutular, 2 işaretli
    s = Sahne(W, 900); x, y, w = 450, 60, 700
    s.ekle(rect(x, y, w, 780, "#FFF9DB", rx=20, sw=3), bos_bant(x + 120, y + 30, 460, 70))
    ik = [lambda cx, cy: rect(cx - 60, cy - 14, 120, 28, P["koyu_gri"], rx=8, sw=0.01), lambda cx, cy: satirlar(cx - 70, cy - 40, 140, 4, ara=26, kal=10),
          lambda cx, cy: esya("silgi_kalem", cx, cy, 120, capa="merkez"), lambda cx, cy: esya("buyutec", cx, cy, 120, capa="merkez")]
    for i, f in enumerate(ik):
        yy = y + 190 + i * 145
        s.ekle(rect(x + 40, yy - 60, w - 80, 120, P["beyaz"], rx=12, sw=2.5), f(x + 150, yy), rect(x + 260, yy - 18, 260, 36, P["acik_gri"], rx=8, sw=0.01),
               rect(x + w - 150, yy - 40, 80, 80, P["beyaz"], rx=8, sw=3))
        if i < 2: s.ekle(tik(x + w - 110, yy, 34))
    return s


def V12():  # geri bildirim: Kerem yazdığını Ayşe'ye okutuyor, Ayşe kağıda bakıyor
    return S("ap_sinif", masa(700, ZY, 520, 230), K("kerem_yan_oturan", 560), K("ayse_yan_egilmis", 1000, True), ust_kagit(760, ZY - 252, 180, 22))


def V13():  # gönderme yolu (2 panel): Ece zarfı posta kutusuna atıyor / Ece tabletten ileti gönderiyor
    kutu = rect(510, PZ - 230, 100, 160, P["sari"], rx=14, sw=3) + rect(552, PZ - 70, 16, 70, P["gri"], sw=2.5) + rect(525, PZ - 200, 70, 12, P["kontur"], rx=4, sw=0.01)
    a = [parka("ap_sokak"), kutu, pk("ece_yan_duz", 330), zarf(410, 280, 80, 46)]
    b = pzemin("#FFF6E5", P["ahsap"]) + [masa(320, PZ, 330, 170), pk("ece_yan_oturan", 250), ekran(400, PZ - 300, 180, 130, None, 0)]
    return dizi(a, b)


def V14():  # sınıf panosu: Kerem panoya yazı asıyor, Ece bakıyor
    p = pano(560, 110, 720, 420, kagit(600, 140, 160, 220, 6), afis(800, 140, 180, 250, P["turuncu"], ("ucurtma", 0.8), 2), kart(1020, 160, 220, 200, P["yesil"], ("serce", 0.9), 1))
    return S("ap_sinif", p, K("kerem_yan_yukari", 470), K("ece_yan_duz", 1400, True))


def V15():  # yazma süresi planı: saat 3 yazmaya başladı / saat 4 bitirdi (saat ve kağıt dolu/yarım)
    a = [rect(-5, -5, 810, 630, "#EEF4FB", sw=0.01), saat(250, 300, 170, 3, 0), kagit(470, 110, 260, 380, 3)]
    b = [rect(-5, -5, 810, 630, "#EEF4FB", sw=0.01), saat(250, 300, 170, 4, 0), kagit(470, 110, 260, 380, 8, imza=True)]
    return dizi(a, b)


PLAN = [
    ("V01", "olay dizisi KARIŞIK (4 panel)", "Kontrol / düşünme / yazma / panoya asma (doğru 2-3-1-4)", "K7 süreç sırası", "Kerem'in işi", "4 panel bandı", V01),
    ("V02", "seçenek ızgarası (okur)", "Dede, öğretmen, arkadaş", "K6 hedef okur", "Kişi", "3 alt bant", V02),
    ("V03", "seçenek ızgarası (amaç)", "Davetiye, mektup, afiş, liste", "K6 amaç-tür", "Belge biçimi", "4 alt bant", V03),
    ("V04", "şema (zihin haritası)", "Orman → kurt, ceylan, akarsu, çınar", "K8 plan, K6", "Dal görselleri", "4 boş bant", V04),
    ("V05", "karşılaştırma (2 panel)", "Karalamalı taslak / temiz kopya", "K2 taslak-düzeltme", "Çizik ve oklar", "2 panel bandı", V05),
    ("V06", "sahne", "Kütüphanede kaynak tarayan Ayşe, leylek kartı", "K2 kaynak kullanma", "Kitaplar, kart", "yok", V06),
    ("V07", "karşılaştırma (2 panel)", "Kütüphanede yazan Ece / otobüs yanında eğilip yazan Ece", "K5 uygun ortam", "Ortam", "2 panel bandı", V07),
    ("V08", "seçenek ızgarası (araç)", "Telefon, kalem, boya kalemi, silgili kalem, cetvel, hat kalemi", "K6 araç seçimi", "Araç", "6 alt bant", V08),
    ("V09", "sahne", "Cumhuriyet Bayramı kartı hazırlayan Yusuf", "K2 amaç, BG (Atatürk teması)", "Bayrak, kart", "yok", V09),
    ("V10", "şema (giriş-gelişme-sonuç)", "Otobüs → meyve sepeti → ev", "K6 plan bölümleri, K8", "Kutu sırası", "3 alt bant", V10),
    ("V11", "kontrol listesi (belge)", "Başlık, satır, silgi, büyüteç satırları; 2'si işaretli", "K5 kontrol, K8 eksik adım", "İşaretli/boş kutular", "başlık bandı + satır bantları", V11),
    ("V12", "sahne", "Kerem yazısını Ayşe'ye okutuyor", "K2 geri bildirim", "Bakış yönü", "yok", V12),
    ("V13", "karşılaştırma (2 panel)", "Posta kutusu / tablet ile gönderme", "K5 paylaşım yolu", "Araç", "2 panel bandı", V13),
    ("V14", "sahne", "Sınıf panosuna yazı asan Kerem", "K2 paylaşım", "Pano ögeleri", "yok", V14),
    ("V15", "karşılaştırma (2 panel, saatli)", "Saat 3 yarım kağıt / saat 4 imzalı dolu kağıt", "K11 süre, K12 hesap", "Saat ve kağıt", "2 panel bandı", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Yazılı anlatım becerilerini yönetebilme", "3. sınıf Türkçe, 1. dönem (6. haftadan itibaren). Hedef görselli oran %55.", sys.argv)
