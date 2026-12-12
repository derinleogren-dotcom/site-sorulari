"""T.D.3.3 Dinlediklerini/izlediklerini çözümleyebilme · 3. sınıf (hikâye unsurları, giriş-gelişme-sonuç, anahtar kelime, kişileştirme)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.D.3.3"


def mini(ic, renk="#FFFFFF"):
    return [rect(-5, -5, 510, 340, renk, sw=0.01)] + ic


def V01():  # olay örgüsü dağı: tepe eğrisi üzerinde giriş, gelişme, sonuç küçük resimleri
    s = Sahne(W, 800)
    s.ekle(path("M100,680 C400,680 600,160 800,160 C1000,160 1200,680 1500,680", "none", sw=6))
    for (x, y), fn in zip([(260, 520), (800, 210), (1340, 520)],
                          [lambda x, y: esya("kedi", x, y + 90, 170), lambda x, y: esya("cinar", x, y + 100, 200) + esya("kedi", x + 10, y - 20, 60, capa="merkez"),
                           lambda x, y: kisi("ece_on_duz", x - 50, y + 100, 200) + esya("kedi", x + 60, y + 100, 90)]):
        s.ekle(rect(x - 150, y - 130, 300, 240, P["beyaz"], rx=16, sw=3), kirp(f"d{x}", x - 145, y - 125, 290, 230, fn(x, y)))
        s.etiket_bandi(x - 150, y + 120, 300, 60)
    return s


def V02():  # kişi/varlık kadrosu: dede, nine, Kerem, Ayşe, kedi, köpek
    return nesneler([lambda L, Hh, a=a: kisi(a, L / 2, Hh - 15, 320 if a.startswith(("dede", "nine")) else 260) for a in ("dede_on_duz", "nine_on_duz", "kerem_on_duz", "ayse_on_duz")] + ["kedi", "kopek"],
                    3, boylar=[0, 0, 0, 0, 230, 230])


def V03():  # mekânlar: köy, şehir, orman, sahil, kütüphane, hastane
    return izgara([[parca(a, 250, 330, yukseklik=330)] for a in ("ap_koy", "ap_sehir", "ap_orman", "ap_sahil", "ap_kutuphane", "ap_hastane")], 3, 500, 330, bant=70)


def V04():  # zaman: kış sabahı, yaz öğlesi, sonbahar akşamı, bahar gecesi
    def p(gok, zemin, ic): return [rect(-5, -5, 810, 460, gok, sw=0.01), zemin_seridi(800, 380, 80, zemin)] + ic
    kar = [esya("kar_tanesi", 80 + i * 140, 80 + (i % 2) * 120, 40, capa="merkez") for i in range(5)]
    return kare_izgara([p("#E3ECF5", P["beyaz"], [circle(160, 330, 60, P["acik_sari"], sw=3)] + kar),
                        p("#BFDCEF", P["cimen"], [circle(400, 90, 70, P["sari"], sw=3), esya("cinar", 620, 390, 250)]),
                        p("#F3B98A", P["acik_kahve"], [circle(650, 330, 70, P["turuncu"], sw=3), esya("sonbahar_agaci", 250, 390, 250)]),
                        p("#2E3B5C", "#6E8F5A", [esya("ay_hilal_ilk", 600, 120, 100, capa="merkez"), esya("ari_cicek", 260, 390, 160)])], 2, (800, 450))


def V05():  # anahtar kelime görselleri (orman yangını önleme): söndürücü, çadır, ağaç, su matarası, kamp ateşi yerine kibrit yok -> çadır, orman
    return nesneler(["yangin_sondurucu", "kamp_cadiri", "orman", "su_matarasi", "itfaiye_bina", "cinar"], 3, boylar=[220, 200, 200, 220, 200, 250])


def V06():  # KARIŞIK 4 panel: kitapçıda kitap alıyor / kumbaraya para atıyor / kitabı okuyor / kumbara dolu -> 2-4-1-3
    a = [parka("ap_market"), pk("ayse_yan_duz", 300, False, 400), kitap_kapagi(370, 300, 80, 110, P["mavi"], ("dunya_kure", 1))]
    b = pzemin("#FFF6E5", P["ahsap"]) + [masa(320, PZ, 330, 170), esya("kumbara", 480, PZ - 178, 110), pk("ayse_yan_duz", 220, False, 400)]
    c = pzemin("#FFF6E5", P["ahsap"]) + [pk("ayse_yan_oturan", 330, False, 400), esya("kitap_acik", 410, PZ - 210, 45, capa="merkez")]
    d = pzemin("#FFF6E5", P["ahsap"]) + [masa(320, PZ, 330, 170), esya("kumbara", 480, PZ - 178, 110)] + [esya("bozuk_para", 380 + k * 40, PZ - 178, 30) for k in range(6)]
    return paneller([a, b, c, d], LW, LH)


def V07():  # ödül töreni: Ayşe kupayı öğretmenden alıyor; çocuklar alkışlıyor
    return S("ap_okul_bahce", K("ogrt_k_yan_duz", 900, True, 560), K("ayse_yan_duz", 650), kupa(770, ZY - 230, 110),
             K("kerem_on_duz", 280), K("ece_on_duz", 420), K("yusuf_on_duz", 1250))


def V08():  # giriş-gelişme-sonuç: kedi ağaçta, Ece görüyor / itfaiyeci uzanıyor / kedi yerde, Ece seviyor
    a = [parka("ap_park"), esya("cinar", 500, PZ + 5, 470), esya("kedi", 520, 170, 70, capa="merkez"), pk("ece_yan_yukari", 200, False, 400)]
    b = [parka("ap_park"), esya("cinar", 500, PZ + 5, 470), esya("kedi", 520, 170, 70, capa="merkez"), pk("itfaiye_yan_gosteren", 330, False, 520)]
    c = [parka("ap_park"), esya("cinar", 600, PZ + 5, 470), pk("ece_yan_egilmis", 250, False, 400), esya("kedi", 420, PZ + 2, 100, True)]
    return dizi(a, b, c)


def V09():  # karakter: Kerem sandviçini Yusuf'la paylaşıyor / Yusuf tek başına yiyor (2 panel)
    a = [parka("ap_okul_bahce"), pk("kerem_yan_duz", 280), pk("yusuf_yan_duz", 520, True), esya("sandvic", 400, PZ - 230, 60, capa="merkez")]
    b = [parka("ap_okul_bahce"), pk("kerem_yan_duz", 200, True), pk("yusuf_yan_duz", 560, True), esya("sandvic", 520, PZ - 240, 60, capa="merkez")]
    return dizi(a, b)


def V10():  # bilgilendirici sıra (3 panel): arı çiçekte / arı peteği / kavanozdaki bal yerine sofrada ekmek ve petek
    a = [rect(-5, -5, 810, 630, "#F4FAEC", sw=0.01), esya("ari_cicek", 400, 560, 420)]
    b = [rect(-5, -5, 810, 630, "#FFF6E0", sw=0.01), esya("ari_petek", 400, 560, 420)]
    c = pzemin("#FFF6E5", P["ahsap"]) + [masa(150, PZ, 500, 200), esya("ekmek", 300, PZ - 208, 70), esya("ari_petek", 500, PZ - 208, 110)]
    return dizi(a, b, c)


def V11():  # karşılaştırma tablosu: iki kitap (kapak) × kişi, yer, zaman sütunları; boş
    s = Sahne(W, 700)
    kap = lambda renk, ad: (lambda x, y: kitap_kapagi(x - 45, y - 60, 90, 120, renk, (ad, 1), sirt=False))
    x0, cw, ch = 220, 290, 180
    s.ekle(rect(x0, 60, cw * 4, ch * 3, P["beyaz"], rx=10, sw=3), rect(x0, 60, cw * 4, ch, P["acik_mavi"], rx=10, sw=3), rect(x0, 60, cw, ch * 3, P["acik_sari"], rx=10, sw=3))
    for j in range(1, 4): s.ekle(line(x0 + j * cw, 60, x0 + j * cw, 60 + ch * 3, sw=2.5))
    for i in range(1, 3): s.ekle(line(x0, 60 + i * ch, x0 + cw * 4, 60 + i * ch, sw=2.5))
    s.ekle(kisi("kerem_on_duz", x0 + 1.5 * cw, 60 + ch - 15, 150), esya("mustakil_ev", x0 + 2.5 * cw, 60 + ch / 2, 120, capa="merkez"), saat(x0 + 3.5 * cw, 60 + ch / 2, 60, 9, 0))
    s.ekle(kap(P["turuncu"], "ceylan")(x0 + cw / 2, 60 + 1.5 * ch), kap(P["mavi"], "balik")(x0 + cw / 2, 60 + 2.5 * ch))
    return s


def V12():  # dağda koyun sürüsü ve çoban köpeği; uzakta kurt
    return S("ap_dag", E("koyun", 600, ZY, 180), E("koyun", 780, ZY - 20, 160), E("koyun", 940, ZY, 170, True), E("kopek", 420, ZY, 190),
             E("kurt", 1380, ZY - 120, 130, True), K("ciftci_yan_duz", 240, False, 560))


def V13():  # şiir görseli: rüzgârda savrulan sonbahar yaprakları
    yap = "\n".join(ellipse(200 + (i * 131) % 1300, 150 + (i * 71) % 600, 18, 9, [P["turuncu"], P["kirmizi"], P["sari"]][i % 3], sw=1.5, extra=f'transform="rotate({(i * 37) % 180} {200 + (i * 131) % 1300} {150 + (i * 71) % 600})"') for i in range(30))
    rz = "\n".join(path(f"M{100 + k * 60},{300 + k * 120} q200,-60 400,0 t400,0", "none", sw=3, extra='opacity="0.5"') for k in range(3))
    return S(None, rect(0, 0, W, ZY, "#FCEBD2", sw=0.01), zemin_seridi(W, ZY, 40, P["acik_kahve"]), E("sonbahar_agaci", 350, ZY, 600), rz, yap, K("yusuf_yan_duz", 1100, True))


def V14():  # bayram: köy meydanında davul-zurna, ikram edilen şeker, çocuklar ve dede
    return S("ap_koy", E("davul_zurna", 400, ZY, 260), K("dede_yan_duz", 800, False, 560), E("bayram_sekeri", 940, ZY - 300, 70, capa="merkez"),
             K("kerem_yan_duz", 1100, True), K("ece_yan_duz", 1280, True))


def V15():  # kişileştirme: yüzü olan güneş ve bulut konuşuyor (balonlar)
    return S(None, rect(0, 0, W, H, "#D7EEFA", sw=0.01), zemin_seridi(W, 800, 100), circle(450, 330, 150, P["sari"], sw=4), yuz(450, 330, 110, "mutlu"),
             esya("bulut", 1150, 330, 260, capa="merkez"), yuz(1150, 350, 70, "uzgun", "#FFFFFF"),
             balon(250, 60, 300, 100, 420, 180), balon(1000, 60, 300, 100, 1130, 220))


PLAN = [
    ("V01", "şema (olay örgüsü dağı)", "Giriş: kedi / gelişme: ağaçtaki kedi / sonuç: Ece ve kedi", "K6 bölüm eşleme, K7", "Tepe üzerindeki yer", "3 alt bant", V01),
    ("V02", "seçenek ızgarası (kadro)", "Dede, nine, Kerem, Ayşe, kedi, köpek", "K2 kişi/varlık kadrosu, K4", "Kim var/yok", "6 alt bant", V02),
    ("V03", "mekân ızgarası (6)", "Köy, şehir, orman, sahil, kütüphane, hastane", "K6 mekân, K2", "Mekân", "6 alt bant", V03),
    ("V04", "zaman ızgarası", "Kış sabahı, yaz öğlesi, sonbahar akşamı, bahar gecesi", "K6 zaman (mevsim+gün)", "Güneş/Ay ve mevsim ipucu", "4 alt bant", V04),
    ("V05", "seçenek ızgarası (anahtar kelime)", "Söndürücü, çadır, orman, matara, itfaiye binası, ağaç", "K2 anahtar kelime-görsel", "Konu ile ilgisi", "6 alt bant", V05),
    ("V06", "olay dizisi KARIŞIK (4 panel)", "Kitap alıyor / kumbaraya atıyor / okuyor / kumbara dolu (doğru 2-4-1-3)", "K7 sıralama, K11", "Kumbara ve kitap", "4 panel bandı", V06),
    ("V07", "sahne", "Ödül töreni: Ayşe kupayı alıyor, arkadaşları izliyor", "K2, BG", "Kupa", "yok", V07),
    ("V08", "olay dizisi (giriş-gelişme-sonuç)", "Kedi ağaçta → itfaiyeci uzanıyor → kedi Ece'nin yanında", "K6 bölüm, K11", "Kedinin yeri", "3 panel bandı", V08),
    ("V09", "karşılaştırma (2 panel)", "Kerem sandviçini paylaşıyor / Yusuf tek başına", "K7 karakter özelliği, K13", "Sandviçin yeri, yönler", "2 panel bandı", V09),
    ("V10", "olay dizisi (bilgilendirici)", "Arı çiçekte → petek → sofrada petek", "K7 sıralı metin yapısı", "Panel sırası", "3 panel bandı", V10),
    ("V11", "tablo (boş)", "İki kitap kapağı × kişi, yer, zaman", "K5, K8 karşılaştırma tablosu", "Başlık ikonları", "6 boş hücre", V11),
    ("V12", "sahne", "Dağda çoban, köpek, koyunlar; uzakta kurt", "K2, BG çıkarım", "Kurdun yeri", "yok", V12),
    ("V13", "sahne (şiir)", "Rüzgârda savrulan sonbahar yaprakları, Yusuf", "K2 şiirin konusu", "Rüzgâr çizgileri, yaprak", "yok", V13),
    ("V14", "sahne", "Bayram: köy meydanında davul-zurna, şeker ikramı", "K2, BG kültür", "Çalgı, şeker", "yok", V14),
    ("V15", "sahne (kişileştirme)", "Yüzü olan güneş (mutlu) ve bulut (üzgün) konuşuyor", "K2 kişileştirme, K13", "Yüzler, balonlar", "2 balon", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Dinlediklerini/izlediklerini çözümleyebilme", "3. sınıf Türkçe, 1. dönem. Hedef görselli oran %55.", sys.argv)
