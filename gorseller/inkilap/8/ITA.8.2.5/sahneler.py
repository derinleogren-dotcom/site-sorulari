"""İTA.8.2.5 görselleri: Millî Mücadele'nin hazırlık döneminde Mustafa Kemal'in çalışmaları (Samsun–Ankara). Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
from vektorkit.nesne import masa_ust
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA825"
S = SEHIR
ROTA = ["İstanbul", "Samsun", "Havza", "Amasya", "Erzurum", "Sivas", "Ankara"]

def rota():  # İstanbul → (deniz) Samsun → Havza → Amasya → Erzurum → Sivas → Ankara
    h = Harita(TR_BBOX, 1600).kara()
    h.ok([S["İstanbul"], (31.0, 41.6), (34.5, 42.1), S["Samsun"]], renk="#2f6496", kesik=True)
    h.ok([S["Samsun"], S["Havza"], S["Amasya"]], renk=ANA); h.ok([S["Amasya"], (38.5, 40.3), S["Erzurum"]], renk=ANA)
    h.ok([S["Erzurum"], S["Sivas"]], renk=ANA); h.ok([S["Sivas"], (35.4, 39.4), S["Ankara"]], renk=ANA)
    for k in ROTA: h.numara(*S[k], r=22)
    return h.sahne(110)

def rota_bos():  # yalnız numara halkaları (sıralama sorusu)
    h = Harita(TR_BBOX, 1600).kara()
    for k in ROTA[1:]: h.numara(*S[k])
    return h.sahne(110)

def vapur():  # Karadeniz'de dalgalı denizde eski buharlı vapur, uzakta kıyı
    s = Sahne(1600, 1000); UY = 420
    s.ekle(rect(0, 0, 1600, UY, "#DCE6EE", sw=0), rect(0, UY, 1600, 580, "#5F95BE", sw=0))
    s.ekle(f'<path d="M1100,{UY} Q1300,330 1600,350 V{UY} Z" fill="#7FA36A" {kontur(2.5)}/>')
    for i in range(6): s.ekle(f'<path d="M{-100+i*60},{560+i*70} q100,-30 200,0 t200,0 t200,0 t200,0 t200,0 t200,0 t200,0 t200,0 t200,0" fill="none" stroke="#FFFFFF" stroke-width="4" opacity="0.6"/>')
    s.ekle(parca("buharli_gemi", 700, 760, yukseklik=380))
    for i in range(4): s.ekle(ellipse(560 + i * 70, 300 - i * 40, 70, 40, "#9AA0A6", sw=0, extra='opacity="0.7"'))
    return s

def kongre_binasi():  # kongre binası önünde halk ve bayraklar
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EAF3FA", sw=0), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    s.ekle(parca("kongre_bina", 800, ZY - 30, genislik=1000))
    s.ekle(bayrak(110, 160, 160, direk=ZY - 100), bayrak(1330, 160, 160, direk=ZY - 100))
    for i, (ad, x) in enumerate((("dede_on_duz", 260), ("baba_on_duz", 420), ("esnaf_on_duz", 1180), ("ciftci_on_duz", 1340))):
        s.ekle(parca(ad, x, ZY + 50, yukseklik=330))
    return s

def telgraf_iki():  # iki telgrafhane: soldaki ve sağdaki masa, aradaki tel (telgraf yazışması)
    s, k = iki_panel(1600, 900, ok=False)
    for i, (x, y, w, h) in enumerate(k):
        ZY = y + h - 40
        s.ekle(masa_ust(x + 60, ZY - 200, w - 120, 30), rect(x + 80, ZY - 170, 24, 170, P["kahve"]), rect(x + w - 104, ZY - 170, 24, 170, P["kahve"]))
        s.ekle(parca("telgraf", x + w * (0.35 if i == 0 else 0.65), ZY - 198, yukseklik=140))
        s.ekle(parca(["baba_yan_duz", "ogrt_e_yan_duz"][i], x + w * (0.8 if i == 0 else 0.2), ZY, yukseklik=430, ayna=i == 0))
    (x1, y1, w1, _), (x2, *_r) = k
    s.ekle(f'<path d="M{x1+w1*0.35},{y1+60} Q{(x1+w1+x2)/2},{y1+160} {x2+k[1][2]*0.65},{y1+60}" fill="none" stroke="{KOYU}" stroke-width="4" stroke-dasharray="14 10"/>')
    return s

def istasyon():  # Ankara'ya varış: eski tren istasyonu önünde karşılayan halk
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#F1EDE4", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    s.ekle(parca("tren_istasyonu", 800, ZY - 40, genislik=1200))
    for i, (ad, x) in enumerate((("nine_on_duz", 200), ("dede_on_duz", 340), ("ciftci_on_duz", 480), ("osmanli_asker", 1140), ("anne_on_duz", 1280), ("esnaf_on_duz", 1420))):
        s.ekle(parca(ad, x, ZY + 60, yukseklik=330))
    return s

def genelge_masa():  # gece, masada yazılan genelge kâğıtları, lamba
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#8A5A35", sw=0), f'<ellipse cx="760" cy="500" rx="700" ry="430" fill="#FFF3C4" fill-opacity="0.25"/>')
    for i, (x, y, a) in enumerate(((330, 220, -4), (760, 200, 2))):
        s.ekle(f'<g transform="rotate({a} {x+200} {y+280})"><rect x="{x}" y="{y}" width="400" height="560" fill="#FBF6E6" {kontur(3)}/>'
               + "".join(f'<line x1="{x+40}" y1="{y+80+k*40}" x2="{x+360-(k%4)*45}" y2="{y+80+k*40}" stroke="#555" stroke-width="5" stroke-linecap="round" stroke-dasharray="16 10"/>' for k in range(11)) + '</g>')
    s.ekle(parca("hat_kalem", 1330, 760, yukseklik=220), circle(1240, 300, 70, "#FFF3C4", sw=3))
    return s

OZEL = [rota, rota_bos, vapur, kongre_binasi, telgraf_iki, istasyon, genelge_masa]
SABLON = [(belge, dict(tur="resmi")), (belge, dict(tur="eski")), (merdiven, dict(n=5)), (bos_tablo, dict(satir=4, sutun=4, ikonlar=["telgraf", "kongre_bina", "okul", "tren_istasyonu"])),
          (bos_kartlar, dict(n=6)), (bos_agac, {}), (bos_eslestir, dict(n=5, m=5)), (ogrenciler_balonlu, dict(kisiler=["elif", "ali", "defne"])),
          (zaman_bos, dict(n=6, isaretli=3)), (bos_kavram, dict(n=5)), (iraksak, dict(n=4)), (bos_venn, {}), (yakinsak, dict(n=3))]
if __name__ == "__main__": print(uret(K, OUT, OZEL, SABLON))
