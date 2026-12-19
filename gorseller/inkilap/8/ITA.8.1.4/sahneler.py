"""İTA.8.1.4 görselleri: Mustafa Kemal'in askerlik hayatı (Trablusgarp, Balkan, Sofya, Çanakkale, Kafkas, Suriye-Filistin). Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
from vektorkit.nesne import masa_ust
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA814"
S = dict(SEHIR, Trablus=(13.19, 32.89), Bingazi=(20.07, 32.12), Derne=(22.64, 32.77), Tobruk=(23.96, 32.08),
         Bolayır=(26.75, 40.52), Muş=(41.49, 38.74), Bitlis=(42.11, 38.40), Kudüs=(35.21, 31.77),
         Arıburnu=(26.28, 40.24), Anafartalar=(26.36, 40.31), Conkbayırı=(26.32, 40.25), Seddülbahir=(26.19, 40.05), Kilitbahir=(26.38, 40.15))

def V01():  # Trablusgarp haritası: Trablus, Bingazi, Derne, Tobruk halkaları; İstanbul'dan gidiş oku
    return tarihi_harita((9.0, 29.0, 31.0, 42.0), halkalar=[S["Trablus"], S["Bingazi"], S["Derne"], S["Tobruk"], S["İstanbul"]],
                         oklar=[[S["İstanbul"], (27.0, 38.0), (29.5, 33.5), (29.9, 31.3), (25.0, 31.6)]], alt_bant=110)

def V02():  # Çanakkale yarımadası yakın harita (10 m veri): Arıburnu, Conkbayırı, Anafartalar, Seddülbahir
    h = Harita((25.95, 39.9, 26.85, 40.55), 1600).ulkeler(veri="ne_10m_admin_0_countries_tur")
    for k in ("Arıburnu", "Conkbayırı", "Anafartalar", "Seddülbahir"): h.numara(*S[k])
    h.ok([(25.95, 40.20), (26.22, 40.23)], kesik=True); h.ok([(25.95, 40.0), (26.15, 40.04)], kesik=True)
    return h.sahne(110)

def V03():  # tüm cepheler genel harita
    return tarihi_harita((9.0, 28.5, 47.0, 44.5), halkalar=[S["Tobruk"], S["Edirne"], S["Gelibolu"], S["Sofya"], S["Muş"], S["Halep"], S["Kudüs"]], alt_bant=110)

def V04():  # Balkan Savaşları: Bolayır, Edirne, Sofya halkaları
    return tarihi_harita((20.5, 39.0, 30.5, 44.5), halkalar=[S["Bolayır"], S["Edirne"], S["Sofya"], S["İstanbul"], S["Selanik"]],
                         oklar=[[S["İstanbul"], (27.8, 41.3), S["Edirne"]]], alt_bant=110)

def V05():  # siper: cephe sahnesi, nöbet tutan askerler
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#E9EEF2", sw=0), parca("cephe_siper", 800, 1000, genislik=1600))
    s.ekle(parca("osmanli_asker", 520, 860, yukseklik=380), parca("osmanli_asker", 1100, 860, yukseklik=380, ayna=True))
    return s

def V06():  # karargâh: çadır, masada harita ve telgraf, subay figürü (genel)
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#F3EBDD", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    s.ekle(parca("cadir_karargah", 430, ZY, yukseklik=560))
    s.ekle(masa_ust(820, 620, 520, 36), rect(850, 656, 26, ZY - 656, P["kahve"]), rect(1290, 656, 26, ZY - 656, P["kahve"]))
    s.ekle(f'<path d="M880,618 L900,590 L1120,590 L1140,618 Z" fill="#F6ECD2" {kontur(2.5)}/>', parca("telgraf", 1240, 622, yukseklik=110))
    s.ekle(parca("osmanli_asker", 1450, ZY + 20, yukseklik=440, ayna=True))
    return s

def V07(): return merdiven(6)               # rütbe basamakları
def V08(): return merdiven(5, isaretli=2)   # eksik basamak

def V09():  # telgraf başında asker: cepheden haber
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EDE6D6", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kahve"]))
    s.ekle(rect(1040, 120, 420, 300, "#BFDCEF", sw=4), f'<line x1="1250" y1="120" x2="1250" y2="420" {kontur(4)}/>')
    s.ekle(masa_ust(300, 600, 700, 40), rect(330, 640, 30, ZY - 640, P["kahve"]), rect(940, 640, 30, ZY - 640, P["kahve"]))
    s.ekle(parca("telgraf", 560, 602, yukseklik=170), parca("mektup", 820, 602, yukseklik=80))
    s.ekle(parca("osmanli_asker", 1180, ZY + 20, yukseklik=520, ayna=True))
    s.etiket_bandi(80, ZY + 10, 500, 80); return s

def zirhli(x, y, w):  # WWI zırhlı savaş gemisi silueti (kodla; kütüphanede yok)
    h = w * 0.16
    g = f'<path d="M{x-w/2},{y} L{x+w/2},{y} L{x+w*0.42},{y+h} L{x-w*0.46},{y+h} Z" fill="#7D8792" {kontur(3)}/>'
    g += rect(x - w * 0.28, y - h * 0.55, w * 0.5, h * 0.55, "#9AA4AE", sw=2.5)
    for dx in (-0.12, 0.05): g += rect(x + w * dx, y - h * 1.5, w * 0.05, h * 0.95, "#5E6670", sw=2.5)
    for dx in (-0.4, 0.32): g += rect(x + w * dx, y - h * 0.35, w * 0.1, h * 0.35, "#5E6670", sw=2) + f'<line x1="{x+w*dx}" y1="{y-h*0.2}" x2="{x+w*dx-w*0.09*(1 if dx<0 else -1)}" y2="{y-h*0.25}" stroke="#3A3A3A" stroke-width="6"/>'
    g += f'<line x1="{x-w*0.2}" y1="{y-h*0.55}" x2="{x-w*0.2}" y2="{y-h*2.2}" {kontur(3)}/>'
    return g

def V10():  # kara-deniz kıyısı: yarımadada savunma, denizde savaş gemileri (çıkarma)
    s = Sahne(1600, 1000); UY = 420
    s.ekle(rect(0, 0, 1600, UY, "#EAF3FA", sw=0), rect(0, UY, 1600, 600, P["deniz"], sw=0))
    s.ekle(f'<path d="M0,1000 L0,520 Q300,480 520,600 Q700,700 760,1000 Z" fill="{P["cimen"]}" {kontur(3)}/>')
    s.ekle(parca("top", 300, 640, yukseklik=150), parca("osmanli_asker", 470, 760, yukseklik=260))
    for x, w in ((1050, 420), (1380, 300)): s.ekle(zirhli(x, UY + 110, w))
    for x in (880, 1060): s.ekle(f'<path d="M{x},700 h90 l-15,26 h-60 Z" fill="{P["kahve"]}" {kontur(2.5)}/>')
    return s

def V11(): return ogrenciler_balonlu(["emre", "elif", "can"])
def V12(): return bos_kartlar(6)
def V13(): return bos_agac()
def V14(): return bos_kavram(6)
def V15(): return bos_tablo(4, 3, ikonlar=["top", "cadir_karargah", "cephe_siper", "telgraf"])
def V16(): return bos_eslestir(5, 5)
def V17(): return zaman_bos(6, isaretli=4)

def V18():  # belge: askerî rapor/telgraf kâğıdı
    s = Sahne(1400, 1000)
    s.ekle(rect(150, 50, 1100, 900, "#F4EFE3", sw=3), rect(150, 50, 1100, 120, "#5e0f22", sw=3))
    s.ekle(circle(240, 110, 40, "#FFFFFF", sw=2), kutu(330, 80, 860, 60, "#FFFFFF", "#FFFFFF", 6, 1))
    s.etiket_bandi(340, 85, 840, 50)
    s.ekle(kutu(220, 220, 960, 600, "#FFFFFF", "#C9A96E", 8, 2, kesik=True)); s.etiket_bandi(230, 230, 940, 580)
    s.ekle(circle(1100, 880, 46, "none", sw=3)); return s



HEPSI = [V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12, V13, V14, V15, V16, V17, V18]
if __name__ == "__main__":
    for fn in HEPSI: kaydet(fn(), OUT, f"{K}_V{int(fn.__name__[1:]):02d}"); print("ok", fn.__name__)
