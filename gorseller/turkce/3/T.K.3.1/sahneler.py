"""T.K.3.1 Konuşmalarını yönetebilme · 3. sınıf (konuşma amacı, dinleyici ve ortam analizi, hazırlık, materyal, süre)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.K.3.1"


def V01():  # sınıf meclisi: Yusuf ayakta sunum yapıyor; panoda afiş; sınıf oturuyor
    return S("ap_sinif", pano(880, 220, 420, 300, afis(960, 240, 260, 260, P["yesil"], ("cinar", 1), 2)), K("yusuf_on_gosteren", 720),
             K("ece_yan_oturan", 260), K("kerem_yan_oturan", 470), K("ogrt_k_yan_oturan", 1420, True, 560))


def V02():  # konuşma materyalleri: küre, harita, mikroskop, fotoğraf makinesi, afiş, tablet
    return nesneler(["kure", "harita_rulo", "mikroskop", "kamera", lambda L, Hh: afis(L / 2 - 100, 30, 200, 280, P["mavi"], ("dunya", 0.9), 2),
                     lambda L, Hh: ekran(L / 2 - 90, 40, 180, 270, ("gunes_sistemi_mini", 1))], 3, boylar=[230, 200, 230, 170, 0, 0])


def V03():  # hazırlık dizisi KARIŞIK (4 panel): sunum / kütüphanede bilgi toplama / not kartı hazırlama / annesine prova -> 2-3-4-1
    a = [parka("ap_sinif"), pk("ayse_on_gosteren", 400), pk("kerem_arka", 170, False, 380)]
    b = [parka("ap_kutuphane"), pk("ayse_yan_yukari", 300), esya("kitap_yigini", 560, PZ, 90)]
    c = pzemin("#FFF6E5", P["ahsap"]) + [masa(320, PZ, 330, 170), pk("ayse_yan_oturan", 250), kart(420, PZ - 290, 120, 100, P["sari"], None, 2)]
    d = pzemin("#FFF6E5", P["ahsap"]) + [pk("ayse_on_gosteren", 250), pk("anne_yan_oturan", 580, True, 540)]
    return paneller([a, b, c, d], LW, LH)


def V04():  # dinleyici: küçük kardeş (kreş) / sınıf / büyükler (dede-nine) — 3 panel
    a = pzemin("#FDF1F4") + [pk("ece_yan_duz", 250, False, 300), pk("yusuf_yan_duz", 500, True, 420)]
    b = [parka("ap_sinif"), pk("yusuf_on_gosteren", 400), pk("kerem_arka", 180, False, 380), pk("ayse_arka", 620, False, 380)]
    c = pzemin("#FFF6E5", P["ahsap"]) + [pk("dede_yan_oturan", 560, True, 540), pk("nine_yan_oturan", 720, True, 520), pk("yusuf_yan_duz", 220, False, 420)]
    return dizi(a, b, c)


def V05():  # konuşma süresi: kum saati ve analog saat 10.00 → 10.05 (2 panel)
    a = pzemin("#EAF4FB") + [saat(250, 230, 150, 10, 0), esya("kum_saati", 580, PZ, 260)]
    b = pzemin("#EAF4FB") + [saat(250, 230, 150, 10, 5), esya("kum_saati", 580, PZ, 260)]
    return dizi(a, b)


def V06():  # ortam: müze yerine kütüphane, park, hastane bekleme, sahne -> uygun konuşma
    return kare_izgara([[parca(a, 400, 450, yukseklik=450)] for a in ("ap_kutuphane", "ap_park", "ap_hastane", "ap_sahne")])


def V07():  # konuşma planı şeması (4 kutu oklu): selamlama (el sallayan Kerem) / konu (dünya küresi) / örnek (güneş paneli) / teşekkür (mutlu yüz)
    s = Sahne(W, 560); fns = [lambda x: kisi("kerem_on_gosteren", x + 150, 400, 300), lambda x: esya("kure", x + 150, 260, 220, capa="merkez"),
                              lambda x: esya("gunes_paneli", x + 150, 260, 200, capa="merkez"), lambda x: yuz(x + 150, 250, 90, "mutlu")]
    for i, fn in enumerate(fns):
        x = 50 + i * 390
        s.ekle(rect(x, 90, 300, 320, P["beyaz"], rx=18, sw=3), fn(x), rect(x, 430, 300, 80, P["acik_gri"], rx=12, sw=2.5)); s.etiket_bandi(x, 430, 300, 80)
        if i < 3: s.ekle(line(x + 310, 250, x + 360, 250, sw=7), ok_ucu(x + 378, 250, 0, P["kontur"], 28))
    return s


def V08():  # Atatürk ve Kahramanlarımız: 29 Ekim töreninde Ece kürsüde konuşuyor, bayraklar
    return S("ap_sahne", turk_bayragi(250, 180, 220), turk_bayragi(1130, 180, 220), E("bayrak_dizisi", 800, 110, 110, capa="merkez"),
             K("ece_on_duz", 800, False, 330, 690), K("ogrt_e_on_duz", 300, False, 600, 980), K("kerem_arka", 700, False, 470, 960), K("ayse_arka", 1000, False, 470, 960))


def V09():  # telefonla randevu: anne telefonla doktora konuşuyor (balon) — Ece izliyor
    return S("ap_salon", K("anne_yan_duz", 650, False, 540), E("akilli_telefon", 690, ZY - 465, 60, capa="merkez"), K("ece_yan_oturan", 1050, True),
             balon(250, 180, 380, 120, 660, 440))


def V10():  # 2 panel ses: kalabalık okul bahçesinde yüksek sesle duyuru (öğretmen) / sınıfta normal ses
    a = [parka("ap_okul_bahce"), pk("ogrt_e_on_gosteren" if False else "ogrt_e_yan_gosteren", 150, False, 520)] + [kisi(n + "_arka", 330 + i * 120, 680, 280) for i, n in enumerate(["kerem", "ayse", "yusuf", "ece"])]
    b = [parka("ap_sinif"), pk("ogrt_e_yan_duz", 600, True, 520), pk("kerem_yan_oturan", 250, False, 380)]
    return dizi(a, b)


def V11():  # röportaj: Yusuf dedesine soru soruyor; elinde not kartı; ses kaydı için telefon masada
    return S("ap_salon", K("dede_yan_oturan", 1050, True, 560), K("yusuf_yan_oturan", 580), masa(700, ZY, 250, 180), E("akilli_telefon", 820, ZY - 188, 50),
             balon(260, 200, 360, 120, 600, 470))


def V12():  # konuşma amacı-kişi eşleme: bilgi veren bilim insanı, ikna eden satıcı, teşekkür eden çocuk, özür dileyen çocuk (balonlu 4 panel)
    a = pzemin("#EAF4FB") + [pk("bilimci_yan_gosteren", 300, False, 520), esya("kure", 580, PZ, 180)]
    b = [parka("ap_market"), pk("esnaf_yan_gosteren", 300, False, 520), esya("meyve_sepeti", 560, PZ, 120)]
    c = pzemin("#F2F8EC") + [pk("kerem_yan_duz", 300), pk("dede_yan_duz", 560, True, 520), esya("hediye_kutusu", 420, PZ - 230, 60, capa="merkez")]
    d = pzemin("#FDF1F4") + [pk("yusuf_yan_duz", 300), pk("ayse_yan_duz", 540, True), esya("kitap_acik", 600, PZ + 2, 40)]
    return paneller([a, b, c, d], LW, LH)


def V13():  # hazırlıksız konuşma: okul bahçesinde arkadaş grubu sohbet ediyor
    return S("ap_okul_bahce", K("ece_yan_duz", 500), K("kerem_on_duz", 720), K("ayse_on_duz", 900), K("yusuf_yan_duz", 1120, True))


def V14():  # sunum kartları: 3 numarasız kart (resimli) karışık sırada: tohum, filiz, ağaç
    def kt(ic): return lambda L, Hh: "\n".join([rect(40, 30, L - 80, Hh - 60, P["acik_sari"], rx=16, sw=3), ic(L, Hh)])
    tohum = lambda L, Hh: ellipse(L / 2, Hh / 2 + 40, 60, 18, P["kahve"], sw=3) + ellipse(L / 2, Hh / 2 + 30, 16, 10, P["acik_kahve"], sw=2)
    filiz = lambda L, Hh: ellipse(L / 2, Hh / 2 + 60, 60, 16, P["kahve"], sw=3) + path(f"M{L/2},{Hh/2+60} L{L/2},{Hh/2-30}", "none", sw=6) + ellipse(L / 2 - 25, Hh / 2 - 30, 26, 12, P["yesil"], sw=2.5) + ellipse(L / 2 + 25, Hh / 2 - 30, 26, 12, P["yesil"], sw=2.5)
    agac = lambda L, Hh: esya("cinar", L / 2, Hh - 50, Hh - 110)
    return nesneler([kt(agac), kt(tohum), kt(filiz)], 3, (500, 420))


def V15():  # sahne korkusu: Kerem sahnenin kenarında bekliyor, düşüncesinde korkmuş yüz; öğretmen cesaret veriyor
    return S("ap_sahne", K("kerem_yan_duz", 600, False, 330, 690), dusunce(700, 160, 260, 180, 640, 380, yuz(830, 250, 60, "korkmus")),
             K("ogrt_k_yan_gosteren", 330, False, 470, 690))


PLAN = [
    ("V01", "sahne", "Yusuf panodaki afişle sunum yapıyor; sınıf dinliyor", "K2, BG", "Afiş, konuşan Yusuf", "afiş satırları", V01),
    ("V02", "seçenek ızgarası", "Küre, harita, mikroskop, kamera, afiş, tablet", "T3k konuya uygun materyal", "Materyal", "6 alt bant", V02),
    ("V03", "olay dizisi KARIŞIK (4 panel)", "Sunum / kütüphanede araştırma / not kartı / prova (doğru 2-3-4-1)", "K7 hazırlık sırası", "Mekân, eşya", "4 panel bandı", V03),
    ("V04", "karşılaştırma (3 panel)", "Küçük kardeşe / sınıfa / dede-nineye konuşma", "K6 dinleyiciye uygun konuşma", "Dinleyici", "3 panel bandı", V04),
    ("V05", "karşılaştırma (2 panel, saat)", "10.00 ve 10.05; kum saati", "K4 konuşma süresi", "İbreler", "2 panel bandı", V05),
    ("V06", "mekân ızgarası", "Kütüphane, park, hastane, sahne", "K6 ortam-ses tonu", "Mekân", "4 alt bant", V06),
    ("V07", "şema (konuşma planı)", "Selamlama → konu (küre) → örnek (güneş paneli) → teşekkür", "K7, K8 eksik bölüm", "Kutu sırası", "4 alt bant", V07),
    ("V08", "sahne", "29 Ekim töreni: Ece kürsüde konuşuyor, bayraklar", "K2, BG", "Bayraklar", "yok", V08),
    ("V09", "sahne", "Anne telefonla konuşuyor, Ece izliyor", "K8 balon (telefon konuşması), K13", "Telefon", "balon", V09),
    ("V10", "karşılaştırma (2 panel)", "Bahçede kalabalığa duyuru / sınıfta tek öğrenciye konuşma", "K7 ses tonu, T3k", "Dinleyici sayısı", "2 panel bandı", V10),
    ("V11", "sahne", "Röportaj: Yusuf dedesine soru soruyor, masada telefon", "K8 soru balonu, BG", "Konuşan Yusuf", "balon", V11),
    ("V12", "olay ızgarası (4 panel)", "Bilgi veren bilim insanı / satıcı / hediye veren Kerem / Ayşe'nin kitabını düşüren Yusuf", "K6 konuşma amacı (bilgi, ikna, teşekkür, özür)", "Durum", "4 panel bandı", V12),
    ("V13", "sahne", "Okul bahçesinde 4 arkadaş sohbet ediyor", "K2 hazırlıksız konuşma, K13", "Grup", "yok", V13),
    ("V14", "seçenek ızgarası (kart)", "Ağaç, tohum, filiz kartları (karışık)", "K7 kart sırası (2-3-1)", "Büyüme evresi", "3 alt bant", V14),
    ("V15", "sahne + düşünce", "Kerem sahne kenarında, korkmuş yüz düşüncesi; öğretmen yönlendiriyor", "K11, T3k öneri", "Düşünce", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Konuşmalarını yönetebilme", "3. sınıf Türkçe, 1. dönem. Hedef görselli oran %55.", sys.argv)
