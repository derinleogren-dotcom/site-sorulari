"""Y.4.1.4 Çocuk ile yetişkin arasındaki farkları açıklar · görseller (kadro + kod, yazı yok)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
from _din4 import besik, gunes
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.1.4"
LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")

def V01():  # boy karşılaştırma: Kerem ve baba boy cetvelinin iki yanında
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F3F7FA"), zemin(W, 860, "#E3D3BA"))
    s.ekle(boy_cetveli(800, 870, 700, 14), kisi("kerem_on_duz", 640, 875), kisi("baba_on_duz", 980, 875))
    s.kaydet(yol("V01"))

def V02():  # karşılaştırma: çiftçi traktörün yanında / Yusuf oyuncak arabasıyla
    a = [arka("ap_tarla", LW, LH), parca("traktor", 480, 580, yukseklik=250), kisi("ciftci_yan_duz", 180, 590, 400)]
    b = [rect0(0, 0, LW, LH, "#FFF7E8"), zemin(LW, 470, "#E3C79B"), kisi("yusuf_yan_egilmis", 300, 590, 380), esya("oyuncak_araba2", 540, 590, 90)]
    paneller([a, b], LW, LH).kaydet(yol("V02"))

def V03():  # karşılaştırma: doktor hastanede çalışıyor / Ece sınıfta ders dinliyor
    a = [arka("ap_hastane", LW, LH), kisi("doktor_yan_gosteren", 400, 590, 430)]
    b = [arka("ap_sinif", LW, LH), kisi("ece_yan_oturan", 420, 590, 380)]
    paneller([a, b], LW, LH).kaydet(yol("V03"))

def V04():  # markette anne kasada ödüyor, Ayşe sepeti tutuyor
    s = Sahne(W, H); s.ekle(arka("ap_market"))
    s.ekle(esya("market_kasasi", 520, 885, 330), kisi("anne_yan_duz", 820, 885, ayna=True), kisi("ayse_yan_duz", 1050, 885, ayna=True), esya("alisveris_sepeti", 950, 830, 100))
    s.kaydet(yol("V04"))

def V05():  # yaş sıralaması (karışık): [öğretmen] [beşik] [nine] [Ece]; küçükten büyüğe 2-4-1-3
    z = lambda: [rect0(0, 0, LW, LH, "#F3F7FA"), zemin(LW, 520, "#E3D3BA")]
    pan = [z() + [kisi("ogrt_k_on_duz", 400, 570, 500)], z() + [besik(400, 560, 260)], z() + [kisi("nine_on_duz", 400, 570, 480)], z() + [kisi("ece_on_duz", 400, 570, 400)]]
    paneller(pan, LW, LH).kaydet(yol("V05"))

def V06():  # mutfak: baba ocakta yemek yapıyor, Ece sofraya tabak koyuyor (görev paylaşımı)
    s = Sahne(W, H); s.ekle(arka("ap_mutfak"))
    s.ekle(ocak(1180, 885, 260), tencere(1150, 650, 120), kisi("baba_yan_duz", 950, 885))
    s.ekle(masa(470, 885, 420, 280), tabak(400, 607, 110), tabak(540, 607, 110), kisi("ece_yan_duz", 720, 885, ayna=True))
    s.kaydet(yol("V06"))

def V07():  # seçim günü: muhtarlık önünde sandık, yetişkinler sırada, Kerem uzaktan izliyor
    s = Sahne(W, H); s.ekle(gok(W, H, "#E3F1FA"), zemin(W, 760, "#D8D2C4"))
    s.ekle(esya("muhtarlik", 330, 770, 420), masa(800, 885, 260, 230), oy_sandigi(800, 655, 140))
    for i, ad in enumerate(["dede_yan_duz", "anne_yan_duz", "baba_yan_duz"]): s.ekle(kisi(ad, 1010 + i * 170, 885, ayna=True))
    s.ekle(kisi("kerem_yan_duz", 140, 885))
    s.kaydet(yol("V07"))

def _h(*fn): return [rect0(0, 0, LW, LH, "#FFFFFF"), *fn]
def V08():  # ızgara 2x4: araba anahtarı, oy pusulası, iş çantası, para / oyuncak, okul çantası, boya kalemi, top
    ic = [_h(anahtar(250, 300, 330, aci=-15)), _h(oy_pusulasi(400, 300, 300)), _h(esya("koli", 400, 500, 300)), _h(esya("bozuk_para", 400, 460, 260)),
          _h(esya("bebek_oyuncak", 400, 520, 360)), _h(esya("okul_cantasi", 400, 520, 360)), _h(esya("boya_kalemi", 400, 480, 280)), _h(esya("futbol_topu", 400, 460, 260))]
    izgara(ic, 4, LW, LH).kaydet(yol("V08"))

def V09():  # ayakkabı ve ceket: yetişkin ve çocuk boyları yan yana
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#FFFFFF"), zemin(W, 780, "#E6E8EB"))
    s.ekle(ceket(520, 380, 420, P["lacivert"]), ceket(1100, 470, 240, GOMLEK["kerem"]))
    s.ekle(ayakkabi(330, 780, 240, P["kahve"]), ayakkabi(590, 780, 240, P["kahve"]), ayakkabi(980, 780, 140, P["kirmizi"]), ayakkabi(1140, 780, 140, P["kirmizi"]))
    s.kaydet(yol("V09"))

def V10():  # tablo: çocuk / yetişkin × araç kullanma, okula gitme, oy verme, oyun oynama
    s = Sahne(W, 900); x0, y0, cw, ch, bas = 80, 40, 300, 260, 240
    sutun = [lambda x, y: esya("otobus", x, y + 70, 110), lambda x, y: esya("okul", x, y + 75, 140), lambda x, y: oy_sandigi(x, y + 85, 150),
             lambda x, y: esya("futbol_topu", x, y + 55, 110)]
    tablo = [[0, 1, 0, 1], [1, 0, 1, 1]]
    s.ekle(rect(x0, y0, bas + 4 * cw, 3 * ch, "#FFFFFF", sw=3), rect(x0, y0, bas + 4 * cw, ch, "#FFF4D6", sw=3))
    for j, fn in enumerate(sutun): s.ekle(fn(x0 + bas + j * cw + cw / 2, y0 + ch / 2))
    for i, ad in enumerate(["yusuf_on_duz", "baba_on_duz"]):
        y = y0 + (i + 1) * ch; s.ekle(line(x0, y, x0 + bas + 4 * cw, y, sw=3), kisi(ad, x0 + bas / 2, y + ch - 12, 230 if i else 180))
        for j in range(4):
            cx = x0 + bas + j * cw + cw / 2
            s.ekle(tik(cx, y + ch / 2, 80) if tablo[i][j] else carpi(cx, y + ch / 2, 70))
    for j in range(5): s.ekle(line(x0 + bas + j * cw, y0, x0 + bas + j * cw, y0 + 3 * ch, sw=3))
    s.kaydet(yol("V10"))

def V11():  # parkta dede bankta oturuyor, Yusuf yanında ayakta konuşuyor (deneyim)
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(kisi("dede_yan_oturan", 700, 885), kisi("yusuf_yan_duz", 1000, 885, ayna=True), balon(380, 250, 330, 110, 690, 420))
    s.kaydet(yol("V11"))

def V12():  # yaya geçidinde anne ve Ece el ele (yetişkin korur)
    s = Sahne(W, H); s.ekle(arka("ap_sokak"))
    s.ekle(kisi("anne_yan_yuruyen" if "anne_yan_yuruyen" in D else "anne_yan_duz", 760, 885), kisi("ece_yan_yuruyen", 620, 885))
    s.kaydet(yol("V12"))

def V13():  # mutfak tehlikesi: anne ocak başında, Kerem uzakta bekliyor
    s = Sahne(W, H); s.ekle(arka("ap_mutfak"))
    s.ekle(ocak(1180, 885, 260), tencere(1180, 650, 130), kisi("anne_yan_duz", 950, 885), kisi("kerem_yan_duz", 420, 885))
    s.kaydet(yol("V13"))

def V14():  # sütun grafiği: Kerem'in boyu 1., 2., 3., 4. sınıfta (eksen sayısız; ızgara çizgili)
    s = Sahne(W, 900); x0, y0, gw, gh = 180, 60, 1300, 700
    for i in range(7): s.ekle(line(x0, y0 + gh - i * gh / 6, x0 + gw, y0 + gh - i * gh / 6, sw=2, color=P["acik_gri"]))
    s.ekle(line(x0, y0, x0, y0 + gh, sw=4), line(x0, y0 + gh, x0 + gw, y0 + gh, sw=4))
    for i, v in enumerate([3, 3.5, 4, 4.5]):
        bx = x0 + 120 + i * 300; bh = gh * v / 6
        s.ekle(rect(bx, y0 + gh - bh, 160, bh, GOMLEK["kerem"], sw=3))
        s.etiket_bandi(bx - 20, y0 + gh + 15, 200, 70)
    s.etiket_bandi(20, y0, 140, gh)
    s.kaydet(yol("V14"))

def V15():  # okul servisi: şoför (yetişkin) aracın yanında, çocuklar binmek için sırada
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(esya("okul_servisi", 1050, 860, 300), kisi("esnaf_yan_duz", 1380, 885, ayna=True))
    for i, ad in enumerate(["ayse", "yusuf", "ece"]): s.ekle(kisi(f"{ad}_yan_duz", 330 + i * 170, 885))
    s.kaydet(yol("V15"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
