"""Ünite 2-3 kazanımları için GORSEL_PLANI.md üretir (sahneler.py'deki OZEL açıklamaları + SABLON eşlemesi)."""
import sys, os, re, importlib.util, inspect
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
KAZ = {}
for l in open("/mnt/project-files/ortaokul_havuz/inkilap/ITA811_havuz/../00_KAZANIM_LISTESI_VE_HAVUZ_ONERISI.md" if False else "/dev/null"): pass
SAB = {"yakinsak": ("Neden-sonuç şeması: n sebep kutusu → 1 sonuç", "K9 neden-sonuç", "Okların birleştiği kutu", "Tüm kutular"),
       "iraksak": ("Tek olay → n sonuç kutusu", "K9 / K4 çok yönlü sonuç", "Dallanan oklar", "Tüm kutular"),
       "bos_venn": ("İkili Venn şeması", "K2 karşılaştırma", "Kesişim alanı", "2 başlık, 3 alan"),
       "ogrenciler_balonlu": ("Kadro öğrencileri ve boş konuşma balonları", "K13 görüş / Tip3d düzeltme", "Kimin balonu", "Balonlar"),
       "bos_kartlar": ("Numara halkalı olay kartları", "K7 sıralama / K10 numaralı bilgi", "Kart numaraları", "Kartlar"),
       "bos_eslestir": ("İki sütun eşleştirme kutuları", "K6 eşleştirme", "Numara-harf halkaları", "Tüm kutular"),
       "bos_tablo": ("Boş tablo (ikonlu satırlar)", "Tablolu, K6 / K10", "Satır ikonları", "Hücreler"),
       "bos_agac": ("D/Y dallanma ağacı, 8 çıkış", "K12 D/Y", "Dallanma", "7 kutu, 8 çıkış"),
       "belge": ("Belge kâğıdı", "Belge, H1 kaynak", "Belge metni (sonra)", "Metin alanı"),
       "zaman_bos": ("Yatay zaman şeridi", "K7 sıralama / K5 eksik halka (kesikli kutu)", "Durak sırası", "Kutular"),
       "bos_kavram": ("Kavram haritası: merkez + dallar", "K8 kavram-özellik", "Merkez-dal", "Kutular"),
       "merdiven": ("Basamak şeması", "K7 aşama sıralama / K5", "Basamak sırası", "Kutular"),
       "uc_panel": ("Üç panel karşılaştırma", "K2 karşılaştırma / K6", "Panel içerikleri", "3 başlık"),
       "terazi": ("Terazi: iki kefe, boş etiket kutuları", "Tip3k karar / K2 denge", "Kefe eğimi", "2 kefe kutusu")}
for kl in sorted(d for d in os.listdir(".") if re.match(r"ITA\.8\.[23]\.\d$", d)):
    spec = importlib.util.spec_from_file_location("m", f"{kl}/sahneler.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    satir = []; n = 0
    for fn in m.OZEL:
        n += 1; src = inspect.getsource(fn); c = re.search(r"#\s*(.+)", src)
        tur = "Grafik (matplotlib)" if fn.__code__.co_argcount == 1 else ("Harita" if "Harita(" in src or "tarihi_harita" in src else "Sahne / şema")
        satir.append(f"| {m.K}_V{n:02d} | {c.group(1).strip() if c else fn.__name__} | {tur}: bağlam, K1 çıkarım, K3 konum, Tip3c | Sahnede tarif edilen öğeler | Halkalar / bantlar |")
    for fn, kw in m.SABLON:
        n += 1; a, b, c_, d = SAB[fn.__name__]; ek = ", ".join(f"{k}={v}" for k, v in kw.items() if k != "kisiler")
        if "kisiler" in kw: ek = "/".join(kw["kisiler"])
        satir.append(f"| {m.K}_V{n:02d} | {a} ({ek}) | {b} | {c_} | {d} |")
    doc = (m.__doc__ or "").strip()
    open(f"{kl}/GORSEL_PLANI.md", "w").write(f"# {kl.replace('ITA', 'İTA')} · Görsel planı\n\n{doc}\n\nGerçek kişi portresi yok, genel figür. Kod: `sahneler.py` ({n} görsel, PNG 2400 px + SVG).\n\n"
        "| Kod | Sahne | Hizmet ettiği mantık / kalıp | Cevabı belirleyen öğe | Boş etiket yeri |\n|---|---|---|---|---|\n" + "\n".join(satir) + "\n")
    print(kl, n)
