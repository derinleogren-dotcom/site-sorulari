"""ENG.2.1 Okulda selamlaşma ve tanışma; okuldaki kişiler ve yerler; haftanın günleri; millî bayramlar.
Çalıştır: python3 -I sahneler.py [V01 V02 ...]"""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
from ilk_ing import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "ENG.2.1"


def V01():  # okul kapısında sabah selamı: Ece el kaldırıp öğretmeni selamlıyor
    s = Sahne(W, H); s.ekle(gok(W, H, "#EAF4FB"), rect(-5, 760, W + 10, 160, P["yer_gri"]))
    from vektorkit.gok import gunes
    s.ekle(gunes(170, 170, 60))
    s.ekle(esya("okul_kapisi", 1080, 790, 470))
    s.ekle(kisi("ogrt_k_yan_duz", 760, 880, ayna=True))
    s.ekle(kisi("ece_on_gosteren", 420, 885))
    s.ekle(balon(250, 250, 300, 110, 420, 470), balon(800, 200, 300, 110, 760, 330))
    return s


def V02():  # bahçede tanışma: Kerem ve Yusuf karşılıklı, iki balon
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("kerem_yan_duz", 640, 890), kisi("yusuf_yan_duz", 960, 890, ayna=True))
    s.ekle(balon(260, 230, 340, 120, 630, 500), balon(1000, 230, 340, 120, 965, 500))
    return s


def _gun_panel(evre):
    """Günün dört vakti: sabah (doğan güneş, okula yürüyen), öğle (tepede güneş, beslenme), akşam (batan güneş, eve dönüş), gece (ay, yatak)."""
    from vektorkit.gok import gunes, ay
    LW, LH = 800, 600; o = []
    g = {"sabah": "#FFF1D6", "ogle": "#D6EEFA", "aksam": "#F7C9A1", "gece": "#2E3B5C"}[evre]
    o.append(rect(-5, -5, LW + 10, LH + 10, g, sw=0.01)); o.append(rect(-5, 500, LW + 10, 110, P["cimen"] if evre != "gece" else "#4E6B4A"))
    if evre == "sabah":
        o.append(gunes(120, 430, 60)); o.append(esya("okul", 560, 505, 260)); o.append(kisi("kerem_yan_yuruyen", 300, 585, boy=330))
    elif evre == "ogle":
        o.append(gunes(400, 90, 55)); o.append(ik.masa(240, 420, 320, 585)); o.append(esya("sandvic", 340, 422, 60)); o.append(esya("elma", 450, 422, 55))
        o.append(kisi("kerem_yan_oturan", 170, 585, boy=330))
    elif evre == "aksam":
        o.append(gunes(680, 470, 60)); o.append(esya("mustakil_ev", 560, 505, 280)); o.append(kisi("kerem_yan_yuruyen", 250, 585, boy=330))
    else:
        o.append(ay(620, 110, 50))
        for x, y in ((120, 80), (260, 150), (420, 60), (720, 230)): o.append(circle(x, y, 5, "#FFF6C8", sw=0.01))
        o.append(esya("mustakil_ev", 400, 505, 300)); o.append(pencere(370, 300, 70, 60, gok_renk="#F7C948"))
    return o


def V03():  # günün vakitleri: Good morning / afternoon / evening / night
    return paneller([_gun_panel(e) for e in ("sabah", "ogle", "aksam", "gece")], 800, 600, bant=90)


def V04():  # vedalaşma: Ayşe sınıf kapısından çıkarken el sallıyor, öğretmen masasında
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_k_yan_oturan", 470, 885))
    s.ekle(kisi("ayse_on_gosteren", 1180, 885))
    s.ekle(balon(1240, 230, 300, 110, 1190, 470), balon(250, 240, 300, 110, 450, 450))
    return s


def V05():  # okuldaki kişiler: öğretmen, müdür, öğrenci, doktor (okul sağlık), servis şoförü (esnaf), aşçı/kantinci
    def kart(ic):
        return [rect(-5, -5, 610, 610, "#F4F7FA", sw=0.01), rect(-5, 520, 610, 90, P["yer_gri"])] + ic
    k = [kart([tahta(60, 120, 300, 200), kisi("ogrt_k_yan_gosteren", 430, 560, boy=470)]),
         kart([esya("kitaplik", 130, 520, 330), kisi("ogrt_e_yan_oturan", 380, 560, boy=470)]),
         kart([kisi("kerem_yan_yuruyen", 300, 560, boy=440)]),
         kart([kisi("doktor_on_duz", 300, 560, boy=470)]),
         kart([esya("okul_servisi", 230, 545, 230), kisi("esnaf_on_duz", 480, 560, boy=440)]),
         kart([esya("kantin_tezgah", 300, 560, 290)])]
    return izgara(k, 3, 600, 600)


def V06():  # okuldaki yerler: sınıf, kütüphane, kantin, bahçe, spor sahası, laboratuvar
    def yer(ad, bg=None):
        if bg: return [parca(bg, 400, 600, yukseklik=600)]
        return [rect(-5, -5, 810, 610, "#F4F7FA", sw=0.01), esya(ad, 400, 560, 440)]
    k = [yer(None, "ap_sinif"), yer(None, "ap_kutuphane"), yer("kantin_tezgah"), yer(None, "ap_okul_bahce"), yer("spor_sahasi"), yer(None, "ap_lab")]
    return izgara(k, 3, 800, 600)


def V07():  # Kerem kütüphanede kitap okuyor (yer sorusu: Where is Kerem?)
    s = Sahne(W, H); s.ekle(arka("ap_kutuphane"))
    s.ekle(kisi("kerem_yan_oturan", 640, 885))
    s.ekle(ik.masa(780, 700, 300, 885)); s.ekle(esya("kitap_acik", 900, 702, 80))
    s.ekle(balon(980, 200, 320, 110, 760, 470))
    return s


def V08():  # kantinde Yusuf, kantinciden sandviç istiyor
    s = Sahne(W, H); s.ekle(rect(-5, -5, W + 10, H + 10, "#FBF4E6", sw=0.01), rect(-5, 800, W + 10, 120, P["acik_kahve"]))
    s.ekle(kisi("esnaf_on_duz", 1050, 640, boy=430))
    s.ekle(esya("kantin_tezgah", 1000, 860, 420))
    s.ekle(kisi("yusuf_yan_duz", 450, 885))
    s.ekle(balon(160, 220, 320, 110, 470, 470), balon(1150, 120, 300, 100, 1060, 230))
    return s


def _takvim7(ikonlar, vurgu=None, bos=()):
    s = Sahne(W, 700)
    x0, y0, cw, ch = 40, 60, (W - 80) / 7, 520
    for i in range(7):
        x = x0 + i * cw
        renk = "#FFF3C4" if vurgu == i else "#FFFFFF"
        s.ekle(rect(x, y0, cw, ch, renk, sw=3))
        s.ekle(rect(x, y0, cw, 90, P["acik_mavi"] if i < 5 else "#F6C3D0", sw=3)); s.etiket_bandi(x, y0, cw, 90)
        if i not in bos and ikonlar[i]:
            s.ekle(ikon(ikonlar[i], x + cw / 2, y0 + 90 + (ch - 90) / 2, cw * 0.72))
    return s


def V09():  # Ece'nin haftası: her güne bir etkinlik ikonu (Pzt kitap, Salı top, Çarş. palet, Perş. gitar, Cuma ip, Cmt uçurtma, Paz balonlar)
    return _takvim7(["kitap_acik", "futbol_topu", "boya_paleti", "gitar", "ip_atlama", "ucurtma", "balonlar"])


def V10():  # haftalık plan: bugün (sarı) Çarşamba; iki gün boş
    return _takvim7(["kitap_acik", None, "gitar", "futbol_topu", None, "bisiklet", "kek"], vurgu=2, bos=(1, 4))


def V11():  # 29 Ekim: okul bahçesinde çocuklar ellerinde Türk bayrağı, bayrak dizisi
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(esya("bayrak_dizisi", 800, 330, 170))
    for i, ad in enumerate(COCUKLAR):
        x = 380 + i * 280
        s.ekle(kisi(f"{ad}_on_gosteren", x, 890))
    for i in range(4):
        x = 380 + i * 280
        s.ekle(el_bayragi("TUR", x - 100, 545, w=90, sop=120))
    return s


def V12():  # okul sahnesinde bayram gösterisi: sahnede iki çocuk, perde, bayraklar
    s = Sahne(W, H); s.ekle(rect(-5, -5, W + 10, H + 10, "#F7EFE3", sw=0.01))
    s.ekle(esya("sahne_konferans", 800, 900, 900))
    s.ekle(bayrak("TUR", 690, 120, 220))
    s.ekle(kisi("ece_on_duz", 640, 700, boy=300), kisi("yusuf_on_gosteren", 960, 700, boy=300))
    return s


def V13():  # bayram kutlama davetiyesi (yazısız): üstte bayrak, balon, konfeti ikonları
    s = Sahne(W, 1000)
    s.ekle(ik.davetiye_kart(300, 60, 1000, 880, P["kirmizi"], ["balonlar", "konfeti", "bayrak_dizisi"], n_satir=5))
    s.ekle(bayrak("TUR", 1150, 90, 130))
    return s


def _seri_panel(adim):
    LW, LH = 800, 600; o = [rect(-5, -5, LW + 10, LH + 10, "#EEF5FA", sw=0.01), rect(-5, 520, LW + 10, 90, P["yer_gri"])]
    if adim == "ev":
        o += [esya("mustakil_ev", 220, 525, 330), kisi("anne_on_duz", 430, 590, boy=420), kisi("kerem_yan_yuruyen", 640, 590, boy=330)]
    elif adim == "kapi":
        o += [esya("okul_kapisi", 520, 525, 330), kisi("kerem_on_gosteren", 200, 590, boy=330), kisi("ogrt_k_yan_duz", 380, 590, boy=420, ayna=True)]
    else:
        o = [parca("ap_sinif", 400, 600, yukseklik=600), kisi("kerem_yan_oturan", 400, 595, boy=330)]
    return o


def V14():  # olay dizisi (karışık): [sınıfta oturuyor] [evden çıkıp anneye el sallıyor] [kapıda öğretmeni selamlıyor] → doğru 2-3-1
    return paneller([_seri_panel(a) for a in ("sinif", "ev", "kapi")], 800, 600, bant=90)


def V15():  # resim grafiği: okulda en sevdiğimiz yer (kitap=kütüphane 5, top=bahçe 7, sandviç=kantin 3, palet=resim 4)
    s = Sahne(W, 1000)
    s.ekle(ik.ikonlu_cubuk(60, 40, 1480, 920, [5, 7, 3, 4], ["kitap_acik", "futbol_topu", "sandvic", "boya_paleti"], renk=P["mavi"], max_deger=8, izgara=8))
    return s


def _selam(dogru):
    LW, LH = 800, 600; o = [parca("ap_sinif", 400, 600, yukseklik=600)]
    o.append(kisi("ogrt_k_yan_duz", 230, 595, boy=430))
    o.append(kisi("ece_on_gosteren" if dogru else "ece_arka", 560, 595, boy=330))
    if dogru: o.append(balon(470, 60, 260, 90, 560, 250))
    return o


def V16():  # karşılaştırma: Ece öğretmeni selamlıyor / Ece öğretmene sırtını dönmüş
    return paneller([_selam(True), _selam(False)], 800, 600, bant=90)


def V17():  # tanışma kartları: 4 kadro portresi + ad/yaş bandı + sevdiği şey ikonu
    s = Sahne(W, 1000)
    sev = {"ece": ["boya_paleti"], "kerem": ["futbol_topu"], "ayse": ["kitap_acik"], "yusuf": ["ucurtma"]}
    renk = {"ece": "#F6C3D0", "kerem": "#BFDCEF", "ayse": "#CFE8C4", "yusuf": "#F6C9C3"}
    for i, ad in enumerate(COCUKLAR):
        r, c = divmod(i, 2)
        s.ekle(ik.profil_karti(50 + c * 770, 50 + r * 470, 730, 420, ad, renk[ad], sev[ad]))
    return s


if __name__ == "__main__":
    calistir_hepsi(globals(), OUT, KOD, sys.argv)
