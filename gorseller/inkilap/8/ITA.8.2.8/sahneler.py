"""İTA.8.2.8 görselleri: Mustafa Kemal'in ve Türk milletinin Sevr Antlaşması'na tepkileri. Görselde yazı yok.
Sevr bölge sınırları ders kitabı haritalarına göre yaklaşık çizilmiştir (ölçekli değil)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA828"
BOLGE = {
    "yunan_izmir": ([(26.6, 39.3), (27.6, 39.2), (28.2, 38.6), (28.0, 37.9), (27.2, 37.7), (26.3, 38.3)], "#2f6496"),
    "yunan_trakya": ([(26.0, 40.6), (26.6, 40.4), (27.6, 40.9), (28.6, 41.0), (28.0, 41.6), (27.0, 42.0), (26.3, 41.8)], "#2f6496"),
    "bogazlar": ([(26.1, 40.0), (27.0, 40.0), (29.0, 40.4), (29.9, 40.8), (29.4, 41.25), (28.0, 41.1), (26.6, 40.6)], "#9a7b00"),
    "italyan": ([(28.0, 37.9), (29.5, 38.3), (31.5, 38.0), (32.6, 37.0), (32.0, 36.4), (30.5, 36.2), (29.0, 36.6), (27.4, 37.0)], "#4d7d2a"),
    "fransiz": ([(33.5, 36.4), (35.0, 37.8), (37.5, 38.4), (39.5, 38.2), (40.5, 37.3), (38.5, 36.8), (36.2, 36.3), (34.5, 36.3)], "#6a3fb0"),
    "kurt": ([(38.5, 38.4), (40.5, 38.6), (43.0, 38.6), (43.5, 37.3), (41.5, 37.1), (40.5, 37.3)], "#b0640f"),
    "ermeni": ([(41.0, 39.2), (42.0, 41.0), (43.4, 41.2), (44.5, 39.8), (43.4, 38.8), (41.5, 38.7)], "#C8102E"),
}

def sevr(renkli=True, numarali=False):
    h = Harita(TR_BBOX, 1600).ulkeler(renk={"TUR": "#F4F1EA"}, veri="ne_10m_admin_0_countries_tur")
    bas = len(h.ogeler)
    for ad, (pts, c) in BOLGE.items(): h.bolge(pts, c if renkli else "#C9CDD2", opacity=0.55)
    ic = "".join(h.ogeler[bas:]); del h.ogeler[bas:]; h.kirp_ulke("TUR", ic) if False else h.ham(f'<clipPath id="trk"><path d="{h.ulke_yolu("TUR", veri="ne_10m_admin_0_countries_tur")}"/></clipPath><g clip-path="url(#trk)">{ic}</g>')
    if numarali:
        import statistics as st
        for ad, (pts, c) in BOLGE.items(): h.numara(st.mean(p[0] for p in pts), st.mean(p[1] for p in pts), r=22)
    return h.sahne(110)

def sevr_renkli(): return sevr(True)
def sevr_numarali(): return sevr(False, True)

def tbmm_tepki(): return meclis_ic(balonlu=True)

def saltanat_tbmm():  # iki panel: İstanbul'daki yönetim binası ↔ Ankara'daki meclis (karşıt tutum)
    s, k = iki_panel(1600, 900, ok=False)
    (x, y, w, h), (x2, y2, w2, h2) = k
    s.ekle(parca("kongre_bina", x + w / 2, y + h - 40, genislik=w - 80), parca("eski_meclis", x2 + w2 / 2, y2 + h2 - 40, genislik=w2 - 80))
    s.ekle(f'<g stroke="{KOYU}" stroke-width="8" stroke-linecap="round"><line x1="775" y1="380" x2="825" y2="430"/><line x1="825" y1="380" x2="775" y2="430"/></g>')
    return s

def kalan_toprak():  # Türklere bırakılan alan: orta Anatolia vurgulu, kıyılar gri
    h = Harita(TR_BBOX, 1600).ulkeler(renk={"TUR": "#D9DCE0"}, veri="ne_10m_admin_0_countries_tur")
    h.bolge([(29.0, 41.2), (31.5, 41.4), (36.0, 41.7), (39.5, 41.1), (40.5, 39.6), (39.5, 38.3), (37.5, 38.4), (35.0, 37.8), (33.0, 37.4), (31.5, 38.0), (29.5, 38.4), (28.6, 39.3), (29.2, 40.2), (30.0, 40.8)], ANA, opacity=0.35, stroke=ANA)
    return h.sahne(110)

OZEL = [sevr_renkli, sevr_numarali, kalan_toprak, tbmm_tepki, saltanat_tbmm]
SABLON = [(belge, dict(tur="resmi")), (belge, dict(tur="gazete")), (iraksak, dict(n=4)), (bos_tablo, dict(satir=4, sutun=3)),
          (ogrenciler_balonlu, dict(kisiler=["zeynep", "emre", "defne"])), (bos_kartlar, dict(n=4)), (bos_agac, {}), (bos_eslestir, dict(n=4, m=4)),
          (bos_venn, {}), (bos_kavram, dict(n=5)), (zaman_bos, dict(n=6, isaretli=5)), (terazi, dict(egim=-10))]
if __name__ == "__main__": print(uret(K, OUT, OZEL, SABLON))
