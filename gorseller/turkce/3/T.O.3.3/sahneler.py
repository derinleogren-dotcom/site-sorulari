"""T.O.3.3 Okuduklarını çözümleyebilme · 3. sınıf (metin türü, hikâye unsurları, bölümler, neden-sonuç, kişileştirme, karşılaştırma)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.O.3.3"


def siir(x, y, w, h):
    o = [rect(x, y, w, h, P["beyaz"], rx=6, sw=3), rect(x + w * 0.3, y + h * 0.07, w * 0.4, h * 0.04, P["koyu_gri"], rx=6, sw=0.01)]
    for b in range(2):
        for i in range(4):
            ww = w * (0.55 if i % 2 == 0 else 0.45)
            o.append(rect(x + (w - ww) / 2, y + h * (0.2 + b * 0.38 + i * 0.075), ww, h * 0.025, P["gri"], rx=5, sw=0.01))
    return "\n".join(o)


def V01():  # metin türü ızgarası: şiir, mektup, bilgi kartı, masal kapağı, afiş, tarif kartı
    return nesneler([lambda L, Hh: siir(L / 2 - 110, 20, 220, 300), lambda L, Hh: kagit(L / 2 - 110, 20, 220, 300, 6, imza=True),
                     lambda L, Hh: kart(L / 2 - 140, 30, 280, 290, P["mavi"], ("ceylan", 1), 2), lambda L, Hh: kitap_kapagi(L / 2 - 110, 20, 220, 300, P["mor"], ("kale_surlari", 1)),
                     lambda L, Hh: afis(L / 2 - 110, 20, 220, 300, P["turuncu"], ("cinar", 1), 2), lambda L, Hh: kart(L / 2 - 140, 30, 280, 290, P["acik_sari"], ("kek", 1), 2)], 3)


def V02():  # hikâye haritası (5 kutu, oklu): Ayşe / park / saat 4 / ağaçta kedi (sorun) / itfaiyeci (çözüm)
    s = Sahne(W, 560)
    fns = [lambda x: kisi("ayse_on_duz", x + 130, 390, 270), lambda x: parca("ap_park", x + 130, 400, yukseklik=280), lambda x: saat(x + 130, 250, 90, 4, 0),
           lambda x: esya("cinar", x + 130, 390, 260) + esya("kedi", x + 140, 200, 50, capa="merkez"), lambda x: kisi("itfaiye_on_duz", x + 130, 390, 270)]
    for i, fn in enumerate(fns):
        x = 30 + i * 315
        s.ekle(rect(x, 100, 260, 300, P["beyaz"], rx=16, sw=3), kirp(f"h{i}", x + 4, 104, 252, 292, fn(x)), rect(x, 420, 260, 80, P["acik_gri"], rx=12, sw=2.5)); s.etiket_bandi(x, 420, 260, 80)
        if i < 4: s.ekle(line(x + 266, 250, x + 296, 250, sw=6), ok_ucu(x + 310, 250, 0, P["kontur"], 22))
    return s


def V03():  # KARIŞIK mektubun yolculuğu (4 panel): dede okuyor / Ece yazıyor / kamyon taşıyor / Ece zarfı kutuya atıyor -> 2-4-3-1
    kutu = lambda x: rect(x - 50, PZ - 230, 100, 160, P["sari"], rx=14, sw=3) + rect(x - 8, PZ - 70, 16, 70, P["gri"], sw=2.5) + rect(x - 35, PZ - 200, 70, 12, P["kontur"], rx=4, sw=0.01)
    a = [parka("ap_koy"), pk("dede_yan_duz", 330, False, 520), kagit(420, 210, 90, 120, 4, baslik=False)]
    b = pzemin("#FFF6E5", P["ahsap"]) + [masa(320, PZ, 330, 170), pk("ece_yan_oturan", 250), kagit(420, PZ - 300, 90, 120, 4, baslik=False)]
    c = [rect(-5, -5, 810, 630, "#E5F0F8", sw=0.01), zemin_seridi(800, PZ, 90, P["yer_gri"]), esya("kamyon", 420, PZ, 230)]
    d = [parka("ap_sokak"), kutu(560), pk("ece_yan_duz", 330), zarf(420, 280, 80, 46)]
    return paneller([a, b, c, d], LW, LH)


def V04():  # şiir görseli: deniz kıyısı, gemi, serçeler
    return S("ap_sahil", E("gemi", 1150, 560, 200), E("serce", 400, 300, 70, capa="merkez"), E("serce", 520, 250, 60, capa="merkez", ayna=True))


def V05():  # masal görseli: gece ormanda kurt ve ceylan; dolunay
    return S("ap_orman", rect(0, 0, W, H, "#14213D", sw=0.01, extra='opacity="0.45"'), esya("ay_dolunay", 1350, 130, 110, capa="merkez"),
             E("kurt", 520, ZY, 240), E("ceylan", 1100, ZY, 280, True))


def V06():  # zıt kavram çiftleri: hızlı/yavaş (tren, kağnı), ağır/hafif (tuğla, balon), dolu/boş kumbara yerine kitap yığını/tek kitap
    L, Hh = 500, 300
    c = lambda ic: [rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01)] + ic
    return izgara([c([esya("tren", 250, 250, 150)]), c([esya("kagni", 250, 250, 180)]),
                   c([esya("tugla_dik_yatay", 250, 250, 170)]), c([esya("balon", 250, 260, 200)]),
                   c([esya("kitap_yigini", 250, 260, 200)]), c([esya("kitap_acik", 250, 200, 90, capa="merkez")])], 2, L, Hh, bant=60)


def V07():  # suyun yolculuğu (3 panel): yağmur bulutu / akarsu / göl
    return dizi([rect(-5, -5, 810, 630, "#E3EEF7", sw=0.01), esya("yagmur_bulutu", 400, 300, 380, capa="merkez")],
                [rect(-5, -5, 810, 630, "#EEF6E6", sw=0.01), esya("akarsu", 400, 320, 420, capa="merkez")],
                [rect(-5, -5, 810, 630, "#EEF6E6", sw=0.01), esya("gol", 400, 320, 330, capa="merkez")])


def V08():  # karakter karşılaştırma tablosu: kurt ve koyun satırları; 3 boş sütun (başlık simgeleri: yüz mutlu, yüz kızgın, ev)
    s = Sahne(W, 700); x0, cw, ch = 220, 290, 180
    s.ekle(rect(x0, 60, cw * 4, ch * 3, P["beyaz"], rx=10, sw=3), rect(x0, 60, cw * 4, ch, P["acik_mavi"], rx=10, sw=3), rect(x0, 60, cw, ch * 3, P["acik_sari"], rx=10, sw=3))
    for j in range(1, 4): s.ekle(line(x0 + j * cw, 60, x0 + j * cw, 60 + ch * 3, sw=2.5))
    for i in range(1, 3): s.ekle(line(x0, 60 + i * ch, x0 + cw * 4, 60 + i * ch, sw=2.5))
    s.ekle(yuz(x0 + 1.5 * cw, 150, 60, "mutlu"), yuz(x0 + 2.5 * cw, 150, 60, "kizgin"), esya("orman", x0 + 3.5 * cw, 150, 120, capa="merkez"))
    s.ekle(esya("kurt", x0 + cw / 2, 60 + 1.5 * ch, 130, capa="merkez"), esya("koyun", x0 + cw / 2, 60 + 2.5 * ch, 120, capa="merkez"))
    return s


def V09():  # ana fikir: yardım kolileri hazırlayan çocuklar ve öğretmen
    return S("ap_okul_bahce", masa(480, ZY, 640, 230), E("yardim_kolisi", 620, ZY - 238, 120), E("yardim_kolisi", 800, ZY - 238, 120), E("koli", 980, ZY - 238, 110),
             K("ece_yan_duz", 380), K("yusuf_yan_duz", 1250, True), K("ogrt_e_on_duz", 1430, False, 560))


def V10():  # giriş-gelişme-sonuç: uçurtma malzemeleri / uçurtma yerde, Ece iple bağlıyor / uçurtma gökte
    a = pzemin("#EAF4FB", P["ahsap"]) + [masa(150, PZ, 500, 200), esya("kalem", 280, PZ - 208, 40), esya("cetvel", 420, PZ - 208, 30), esya("boya_kalemi", 560, PZ - 208, 80)]
    b = [parka("ap_park"), pk("ece_yan_egilmis", 260), esya("ucurtma", 470, PZ - 2, 110)]
    c = [parka("ap_park"), pk("ece_yan_yukari", 230), esya("ucurtma", 600, 130, 140, capa="merkez"), path("M270,330 Q450,260 590,170", "none", sw=2.5)]
    return dizi(a, b, c)


def V11():  # kişileştirme: yüzü olan kalem ve silgi konuşuyor
    k = esya("kalem", 520, 520, 480, capa="merkez") + yuz(520, 470, 55, "mutlu", "#FFFFFF")
    sg = rect(940, 420, 300, 180, "#F4A7B9", rx=30, sw=4) + yuz(1090, 510, 60, "kizgin", "#FFFFFF")
    return S(None, rect(0, 0, W, H, "#FFF6E5", sw=0.01), k, sg, balon(250, 60, 340, 110, 500, 300), balon(980, 160, 340, 110, 1080, 410))


def V12():  # iki bilgi kartı karşılaştırma: leylek ve serçe
    return nesneler([lambda L, Hh: kart(30, 20, L - 60, Hh - 40, P["mavi"], ("leylek", 1), 4), lambda L, Hh: kart(30, 20, L - 60, Hh - 40, P["yesil"], ("serce", 0.8), 4)], 2, (760, 600))


def V13():  # duygular (5): korkmuş, mutlu, üzgün, kızgın, uykulu
    return yuzler(["korkmus", "mutlu", "uzgun", "kizgin", "uykulu"])


def V14():  # neden-sonuç zinciri: yağmur bulutu -> sel -> itfaiyeci yardım
    s = Sahne(W, 520)
    for i, fn in enumerate([lambda x: esya("yagmur_bulutu", x, 230, 220, capa="merkez"), lambda x: esya("sel", x, 230, 240, capa="merkez"), lambda x: kisi("itfaiye_on_duz", x, 400, 330)]):
        x = 280 + i * 520
        s.ekle(rect(x - 200, 50, 400, 380, P["beyaz"], rx=18, sw=3), kirp(f"n{i}", x - 196, 54, 392, 372, fn(x)))
        if i < 2: s.ekle(line(x + 210, 240, x + 290, 240, sw=8), ok_ucu(x + 310, 240, 0, P["kontur"], 30))
    return s


def V15():  # Bilgi Hazinemiz: kütüphanede masada kil tablet ve papirüs; bilim insanı anlatıyor, Ayşe ve Kerem
    return S("ap_kutuphane", masa(520, ZY, 520, 230), E("kil_tablet", 650, ZY - 238, 110), E("papirus", 880, ZY - 238, 90),
             K("bilimci_yan_gosteren", 1250, True, 560), K("ayse_yan_duz", 330), K("kerem_yan_duz", 450))


PLAN = [
    ("V01", "seçenek ızgarası (metin türü)", "Şiir, mektup, bilgi kartı, masal kapağı, afiş, tarif kartı", "K6 tür-görünüm, K2", "Sayfa düzeni", "6 alt bant", V01),
    ("V02", "şema (hikâye haritası)", "Ayşe → park → saat 4 → ağaçtaki kedi → itfaiyeci", "K6 unsur, K8 eksik", "Kutu sırası", "5 alt bant", V02),
    ("V03", "olay dizisi KARIŞIK (4 panel)", "Dede okuyor / Ece yazıyor / kamyon / posta kutusu (doğru 2-4-3-1)", "K7", "Mektubun yeri", "4 panel bandı", V03),
    ("V04", "sahne (şiir)", "Sahil, gemi, serçeler", "K2 şiirin konusu", "Deniz ögeleri", "yok", V04),
    ("V05", "sahne (masal)", "Gece ormanda kurt ve ceylan", "K2 zaman/mekân, K13", "Ay, karakterler", "yok", V05),
    ("V06", "karşılaştırma ızgarası (3 çift)", "Tren/kağnı, tuğla/balon, kitap yığını/tek kitap", "K6 zıt anlam", "Çiftler", "6 alt bant", V06),
    ("V07", "olay dizisi (3 panel)", "Yağmur bulutu → akarsu → göl", "K7, K11", "Suyun yeri", "3 panel bandı", V07),
    ("V08", "tablo (boş)", "Kurt ve koyun × mutlu, kızgın, orman", "K5, K8 karakter karşılaştırma", "Başlık ikonları", "6 boş hücre", V08),
    ("V09", "sahne", "Yardım kolisi hazırlayan çocuklar ve öğretmen", "K2 ana fikir, BG", "Koliler", "yok", V09),
    ("V10", "olay dizisi (giriş-gelişme-sonuç)", "Malzemeler → uçurtma yerde → uçurtma gökte", "K6 bölüm", "Uçurtmanın durumu", "3 panel bandı", V10),
    ("V11", "sahne (kişileştirme)", "Yüzü olan kalem (mutlu) ve silgi (kızgın) konuşuyor", "K2 kişileştirme, K13", "Yüzler, balonlar", "2 balon", V11),
    ("V12", "belge (2 bilgi kartı)", "Leylek ve serçe kartları", "K7, K5", "Kart resimleri", "kart satırları", V12),
    ("V13", "seçenek ızgarası (duygu)", "Korkmuş, mutlu, üzgün, kızgın, uykulu", "K2 ana duygu", "Yüz", "5 alt bant", V13),
    ("V14", "şema (neden-sonuç)", "Yağmur bulutu → sel → itfaiyeci", "K11, K7", "Ok yönü", "yok", V14),
    ("V15", "sahne", "Kütüphanede kil tablet ve papirüs; bilim insanı anlatıyor", "K2, BG (Bilgi Hazinemiz)", "Eski yazı malzemeleri", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Okuduklarını çözümleyebilme", "3. sınıf Türkçe, 1. dönem. Hedef görselli oran %55.", sys.argv)
