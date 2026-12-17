"""5. sınıf 20+5 iskeleti (17.12). kur(K, KAZ, H, onek, konu, TARIF, ETIKETLI) -> V, W, bitir."""
import sys, json, re
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen"); sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from havuz import Q, yaz
from gorsel_bag import bagla, cizim
from dengele5 import dengele5
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen6")
from q6 import dengele6
from harf_duzelt import duzelt
from oyss import M, yaz_oyss
import os, subprocess
AD = "/mnt/project-files/sayfa_duzeni/kod/a_duzeni.py"

def bar(yol, e, d, baslik, ymax, ylab):
    yol = yol.replace("/mnt/project-files/gorseller", "/home/user/yerel_gorsel"); os.makedirs(os.path.dirname(yol), exist_ok=True)
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    ax.bar(e, d, color=["#4A7FC1", "#6BAA5A", "#F29E4C", "#8A6BB8", "#D9644A"][:len(d)], edgecolor="#3A3A3A", linewidth=1.5)
    for i, x in enumerate(d): ax.text(i, x + ymax * 0.015, str(x), ha="center", fontsize=12, fontweight="bold")
    ax.set_ylabel(ylab); ax.set_ylim(0, ymax); ax.grid(axis="y", color="#E6E8EB"); ax.set_axisbelow(True)
    ax.set_title(baslik, fontweight="bold"); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(yol, facecolor="white"); plt.close(fig)

def kur(sinif, K, TARIF, ETIKETLI):
    kok = os.environ.get("TR_KOK", "/home/user/repo/ortaokul_turkce") + f"/{sinif}_sinif/{K}/"
    SET = kok + "test01"
    def V(v):
        c = cizim(K, v, TARIF[v])
        if v[0] == "G": c.update(tur="grafik", cizen="matplotlib")
        return {"gorsel": bagla(K, v, SET, etiket=(v in ETIKETLI), adlar=ETIKETLI.get(v)), "cizim": c}
    def W(v):
        e = {"etiket": False} if v not in ETIKETLI else ({"adlar": ETIKETLI[v]} if ETIKETLI[v] else {})
        return {"_v": (K, v, e), "cizim": {"tur": "grafik" if v[0] == "G" else "resim", "tarif": TARIF[v], "durum": "cizildi", "cizen": "matplotlib" if v[0] == "G" else "vektorkit"}}
    return kok, SET, V, W

def bitir(sinif, K, metin, H, onek, konu, S, O, kok):
    SET = kok + "test01"
    assert len(S) == 20 and len(O) == 5, (len(S), len(O))
    for q in S:
        b = " ".join(re.findall(r"<b>(.*?)</b>", q["kok"], re.S))
        q["kok_tipi"] = "olumsuz" if (q["mantik"].startswith("K3") or "<u>" in b) else ("öncüllü" if q["mantik"].startswith("K1") else "olumlu")
    from havuz import perm
    for q in S:
        if all(x.strip().isdigit() for x in q["secenekler"]):
            yeni = "".join(sorted("ABCD", key=lambda h: int(q["secenekler"]["ABCD".index(h)])))
            perm(q, yeni); q["sabit_sira"] = True
    dengele6(S, K + "-1")
    yaz(S, SET + "/sorular.json", sinif, K, metin, set_no=1, hafta=H, kod_onek=onek, baslik_konu=konu)
    p = SET + "/sorular.json"; d = json.load(open(p)); [duzelt(q) for q in d["sorular"]]; d["set_no"] = "01"; json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
    yaz_oyss(O, kok + "OYSS", sinif, K, metin, onek, konu, H, bolumler=[(0, 5)])
    kisa = K.replace(".", "")[1:]
    for t, ad in (("test01", "Test01"), ("OYSS/oyss01", "OYSS01")):
        k = kok + t; b = os.path.basename(k)
        for z in ("", "--cozumlu"):
            subprocess.run([sys.executable, AD, k] + ([z] if z else []), capture_output=True)
        for tur in ("ogrenci", "cozumlu"):
            src = f"{k}/{b}_A-{tur}.pdf"
            if os.path.exists(src): os.replace(src, f"{k}/Turkce_{sinif}_T{kisa}_{ad}_A-{tur}.pdf")
    os.makedirs("/home/user/kor", exist_ok=True)
    subprocess.run(f"{sys.executable} /mnt/project-files/ortaokul_turkce/_calisma/gen5/paket.py {SET} > /home/user/kor/{onek}_paket.md", shell=True, cwd="/")
    print("ANAHTAR", "".join(q["cevap"] for q in json.load(open(p))["sorular"]))
