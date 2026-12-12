"""T.D.2.3 Dinlediklerini/izlediklerini çözümleyebilme · 2. sınıf (hikâye unsurları: kişi, yer, zaman, olay; başlık; söz varlığı)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.D.2.3"


def bitki(x, zy, evre, s=1.0):
    o = [ellipse(x, zy, 70 * s, 16 * s, P["kahve"], sw=3)]
    if evre == 0: o.append(ellipse(x, zy - 6 * s, 14 * s, 9 * s, P["acik_kahve"], sw=2.5))
    if evre >= 1: o.append(path(f"M{x},{zy - 4} L{x},{zy - (60 + 90 * (evre - 1)) * s}", "none", sw=6 * s, extra=f'style="stroke:{P["koyu_yesil"]}"'))
    if evre >= 1:
        ty = zy - (60 + 90 * (evre - 1)) * s
        o += [ellipse(x - 26 * s, ty + 10 * s, 26 * s, 12 * s, P["yesil"], sw=2.5), ellipse(x + 26 * s, ty + 10 * s, 26 * s, 12 * s, P["yesil"], sw=2.5)]
    if evre >= 2:
        o += [ellipse(x - 30 * s, zy - 70 * s, 30 * s, 13 * s, P["yesil"], sw=2.5), ellipse(x + 30 * s, zy - 90 * s, 30 * s, 13 * s, P["yesil"], sw=2.5)]
    if evre >= 3:
        ty = zy - 240 * s
        for k in range(6):
            a = math.radians(k * 60); o.append(circle(x + 28 * s * math.cos(a), ty + 28 * s * math.sin(a), 20 * s, P["kirmizi"], sw=2.5))
        o.append(circle(x, ty, 18 * s, P["sari"], sw=2.5))
    return "\n".join(o)


def V01():  # hikâye nerede geçiyor: köy, sahil, orman, hastane
    return kare_izgara([[parca(a, 400, 450, yukseklik=450)] for a in ("ap_koy", "ap_sahil", "ap_orman", "ap_hastane")])


def V02():  # hikâyenin kahramanı kim: dört kadro çocuğu önden
    s = Sahne(W, 760); s.ekle(rect(-5, 600, W + 10, 170, P["acik_gri"], sw=0.01))
    for i, ad in enumerate(["ayse_on_duz", "kerem_on_duz", "ece_on_duz", "yusuf_on_duz"]):
        x = 220 + i * 390; s.ekle(kisi(ad, x, 610, 470)); s.etiket_bandi(x - 150, 640, 300, 90)
    return s


def V03():  # zaman: sabah (doğan güneş), öğle, akşam (batan güneş), gece (ay, yıldız)
    def gok(renk, gy, gr, ay=False):
        o = [rect(-5, -5, 810, 460, renk, sw=0.01), zemin_seridi(800, 380, 80, "#7FA86A")]
        if ay: o += [esya("ay_dolunay", 560, 140, 110, capa="merkez")] + [esya("yildiz", 120 + i * 130, 80 + (i % 2) * 90, 34, capa="merkez") for i in range(4)]
        else: o.insert(1, circle(400 if gy < 200 else 180, gy, gr, P["sari"] if gy < 200 else P["turuncu"], sw=3))
        return o
    return kare_izgara([gok("#FCE3C4", 360, 70), gok("#BFDCEF", 110, 70), gok("#F3B98A", 340, 80), gok("#2E3B5C", 0, 0, True)], 2, (800, 450))


def V04():  # hikâyedeki hayvan hangisi: ceylan, kurt, serçe, leylek, kedi, koyun
    return nesneler(["ceylan", "kurt", "serce", "leylek", "kedi", "koyun"], 3, boylar=[250, 230, 160, 280, 230, 200])


def V05():  # KARIŞIK büyüme dizisi (4 panel): çiçekli bitki, tohum, filiz, yapraklı bitki -> doğru 2-3-4-1
    def pan(e): return [rect(-5, -5, 810, 630, "#EEF6E6", sw=0.01), bitki(400, 590, e, 2.1)]
    return paneller([pan(3), pan(0), pan(1), pan(2)], LW, LH, bant=110)


def V06():  # gece kamp: dağda çadır, dolunay; dede ve Kerem ateş başında değil, çadırın önünde
    s = S("ap_dag", rect(0, 0, W, H, "#14213D", sw=0.01, extra='opacity="0.45"'),
          esya("ay_dolunay", 1350, 150, 120, capa="merkez"), E("kamp_cadiri", 1050, ZY, 280),
          K("dede_yan_duz", 520, False, 560), K("kerem_yan_duz", 740, True))
    return s


def V07():  # kahramanın özelliği: Ece yerdeki yaralı serçeye eğilmiş bakıyor
    return S("ap_park", K("ece_yan_egilmis", 640), E("serce", 830, ZY - 2, 80, True), K("kerem_yan_duz", 1250, True))


def V08():  # zıt kavram çiftleri (3 satır): büyük kedi/yavru, büyük ağaç/küçük ağaç, dolu/boş bardak
    def bardak(cx, cy, dolu):
        o = [path(f"M{cx - 60},{cy - 90} L{cx + 60},{cy - 90} L{cx + 45},{cy + 90} L{cx - 45},{cy + 90} Z", "#F4FAFE", sw=0.01)]
        if dolu: o.append(path(f"M{cx - 56},{cy - 60} L{cx + 56},{cy - 60} L{cx + 45},{cy + 90} L{cx - 45},{cy + 90} Z", P["deniz"], sw=0.01))
        o.append(path(f"M{cx - 60},{cy - 90} L{cx + 60},{cy - 90} L{cx + 45},{cy + 90} L{cx - 45},{cy + 90} Z", "none", sw=3))
        return "\n".join(o)
    L, Hh = 500, 330
    c = lambda ic: [rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01)] + ic
    return izgara([c([esya("kedi", 250, 300, 260)]), c([esya("kedi", 250, 300, 110)]),
                   c([esya("cinar", 250, 310, 280)]), c([esya("cinar", 250, 310, 120)]),
                   c([bardak(250, 170, True)]), c([bardak(250, 170, False)])], 2, L, Hh, bant=60)


def V09():  # leylek hikâyesi (3 panel): köy evinin çatısında leylek / gökyüzünde uçan leylekler / sahilde leylek
    a = [parka("ap_koy"), esya("leylek", 420, 300, 150)]
    b = [rect(-5, -5, 810, 630, "#D7EEFA", sw=0.01)] + [esya("leylek", 200 + i * 200, 200 + (i % 2) * 120, 140, capa="merkez", ayna=True) for i in range(3)]
    c = [parka("ap_sahil"), esya("leylek", 400, 560, 200)]
    return dizi(a, b, c)


def V10():  # hikâye haritası şeması: ortada boş kutu, dört kolda kişi / yer / zaman / olay resmi
    s = Sahne(W, 900); cx, cy = 800, 450
    s.ekle(rect(cx - 170, cy - 70, 340, 140, P["acik_sari"], rx=20, sw=3)); s.etiket_bandi(cx - 170, cy - 70, 340, 140)
    kutular = [(300, 200, lambda x, y: kisi("kerem_on_duz", x, y + 120, 220)),
               (1300, 200, lambda x, y: parca("ap_park", x, y + 115, yukseklik=230)),
               (300, 700, lambda x, y: circle(x, y, 70, P["sari"], sw=3)),
               (1300, 700, lambda x, y: esya("ucurtma", x, y, 190, capa="merkez"))]
    for x, y, fn in kutular:
        s.ekle(line(cx, cy, x, y, sw=4))
    for x, y, fn in kutular:
        s.ekle(rect(x - 210, y - 120, 420, 240, P["beyaz"], rx=16, sw=3), kirp(f"k{x}{y}", x - 205, y - 115, 410, 230, fn(x, y)))
    s.ekle(rect(cx - 170, cy - 70, 340, 140, P["acik_sari"], rx=20, sw=3))
    return s


def V11():  # 10 Kasım: okul bahçesinde yarıya indirilmiş bayrak, çocuklar saygıyla ayakta
    return S("ap_okul_bahce", bayrak_direk(330, ZY, 600, 220, yari=True), K("ogrt_e_on_duz", 620, False, 560),
             K("ayse_on_duz", 860), K("yusuf_on_duz", 1030), K("ece_on_duz", 1200), K("kerem_on_duz", 1370))


def V12():  # 29 Ekim: sınıf panosunda bayrak ve bayrak süsleri; Ece ve Ayşe süslüyor
    return S("ap_sinif", E("bayrak_dizisi", 800, 160, 120, capa="merkez"),
             pano(560, 280, 420, 300, turk_bayragi(640, 340, 260), raptiye(600, 320), raptiye(940, 320)),
             K("ece_yan_yukari", 460), K("ayse_yan_yukari", 1130, True))


def V13():  # duygu değişimi (2 panel): Ayşe kedisini arıyor (üzgün yüz balonu) / kedi bulundu (mutlu yüz balonu)
    a = [parka("ap_park"), pk("ayse_yan_duz", 300), dusunce(430, 40, 230, 180, 330, 230, yuz(545, 130, 70, "uzgun"))]
    b = [parka("ap_park"), pk("ayse_yan_egilmis", 300), esya("kedi", 480, PZ + 2, 120, True), dusunce(430, 40, 230, 180, 330, 230, yuz(545, 130, 70, "mutlu"))]
    return dizi(a, b)


def V14():  # başlık seçimi için üç kapak: kurt ve koyun, ceylan, sonbahar ağacı
    def kap(ad, renk): return lambda L, Hh: kitap_kapagi(L / 2 - 140, 20, 280, 380, renk, (ad, 1))
    return nesneler([kap("koyun", P["yesil"]), kap("ceylan", P["turuncu"]), kap("sonbahar_agaci", P["kirmizi"])], 3, (500, 420))


def V15():  # kütüphanede dede ve Yusuf; masada eski kitap ve kitap yığını (mekân ve kişiler)
    return S("ap_kutuphane", masa(560, ZY, 460, 230), E("eski_kitap", 700, ZY - 238, 80), E("kitap_yigini", 900, ZY - 238, 110),
             K("dede_yan_oturan", 420, False, 560), K("yusuf_yan_oturan", 1180, True))


PLAN = [
    ("V01", "mekân ızgarası", "Köy, sahil, orman, hastane", "K2 hikâye nerede, K6", "Mekân", "4 alt bant", V01),
    ("V02", "kişi ızgarası", "Ayşe, Kerem, Ece, Yusuf (önden)", "K2 kahraman kim (kıyafet ipucu metinde)", "Kıyafet rengi", "4 alt bant", V02),
    ("V03", "zaman ızgarası", "Sabah, öğle, akşam, gece gökyüzü", "K6 zaman, K2", "Güneşin/Ay'ın konumu", "4 alt bant", V03),
    ("V04", "seçenek ızgarası", "Ceylan, kurt, serçe, leylek, kedi, koyun", "K2 hikâyedeki hayvan, K9", "Hayvan", "6 alt bant", V04),
    ("V05", "olay dizisi KARIŞIK (4 panel)", "Çiçekli bitki / tohum / filiz / yapraklı bitki (doğru 2-3-4-1)", "K7 sıralama, K8 eksik halka", "Bitkinin büyüklüğü", "4 panel bandı", V05),
    ("V06", "sahne (zaman+mekân)", "Gece dağda çadır, dolunay; dede ve Kerem", "K2 ne zaman/nerede, K9", "Ay, karanlık gök", "yok", V06),
    ("V07", "sahne", "Ece yerdeki yaralı serçeye eğilmiş bakıyor", "K2 kahramanın özelliği, BG değer", "Serçe, Ece'nin duruşu", "yok", V07),
    ("V08", "karşılaştırma ızgarası (3 çift)", "Büyük kedi/yavru, büyük/küçük ağaç, dolu/boş bardak", "K6 zıt anlamlı sözcük-resim eşleme", "Boyut, doluluk", "6 alt bant", V08),
    ("V09", "olay dizisi (3 panel)", "Leylek çatıda / gökte uçan leylekler / sahilde leylek", "K2 başlık, K7", "Leyleğin yeri", "3 panel bandı", V09),
    ("V10", "şema (hikâye haritası)", "Ortada boş kutu; kişi (Kerem), yer (park), zaman (güneş), olay (uçurtma)", "K8 boşluk, K6", "Kol resimleri", "orta kutu boş", V10),
    ("V11", "sahne", "10 Kasım: yarıya indirilmiş bayrak, öğretmen ve çocuklar saygıyla ayakta", "K2 ne zaman, BG", "Bayrağın yarıda olması", "yok", V11),
    ("V12", "sahne", "29 Ekim: sınıf panosunda bayrak, süsler; Ece ve Ayşe süslüyor", "K2, K9", "Pano, süs", "yok", V12),
    ("V13", "duygu değişimi (2 panel)", "Ayşe kedisini arıyor (üzgün) / kedi bulundu (mutlu)", "K11 ne değişti, K2 duygu", "Yüz balonları", "2 panel bandı", V13),
    ("V14", "seçenek ızgarası (kapak)", "Koyun, ceylan, sonbahar ağacı kapakları", "K6 başlık-kapak, GS", "Kapak resmi", "kapak bantları + 3 alt bant", V14),
    ("V15", "sahne", "Kütüphanede dede ve Yusuf; masada eski kitap ve kitap yığını", "K2 kişi/mekân, K9", "Mekân, kişiler", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Dinlediklerini/izlediklerini çözümleyebilme", "2. sınıf Türkçe, 1. dönem. Dinleme metni sahneye göre yazılır. Hedef görselli oran %60.", sys.argv)
