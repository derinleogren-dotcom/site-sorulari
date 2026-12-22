"""Cevapsız çözüm paketi (yalnız baştan yazılan sorular; hepsi için --tum): python3 korpaket.py KOD … → /tmp/kor/<KOD>.md (+ eski görsellerin kolajı). Cevap, çözüm ve gerekçe pakete girmez."""
import json, re, os, sys, subprocess, cairosvg
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def duz(s): return re.sub(r"</?(b|u|br)[^>]*>", lambda m: "_" if m[1] == "u" else " ", re.sub(r"<sup>(.*?)</sup>", r"^(\1)", str(s)))
def svgmetin(f):
    s = open(f).read(); L = [(float(y), float(x), re.sub("<[^>]+>", "", t)) for x, y, t in re.findall(r'<text x="([\d.-]+)" y="([\d.-]+)"[^>]*>(.*?)</text>', s)]
    sat = {}
    for y, x, t in L: sat.setdefault(round(y / 6), []).append((x, t))
    return " / ".join(" | ".join(t for _, t in sorted(v)) for _, v in sorted(sat.items()))
for k in [a for a in sys.argv[1:] if a[0] != "-"]:
    S = "8" if k.startswith("M.") else k.split(".")[1]; o = []; res = []
    for t in ("test", "OYSS"):
        for q in json.load(open(f"{R}/{S}_sinif/{k}/{t}/sorular.json"))["sorular"]:
            if q.get("duzeltme") != "yenile" and "--tum" not in sys.argv: continue
            g = q.get("gorsel"); ek = ""
            if g:
                f = g if g[0] == "/" else f"{R}/{S}_sinif/{k}/{t}/{g}"
                if f.endswith(".svg"): ek = ("[TABLO/BELGE] " if re.search("tablo|belge", f) else "[ÇİZİM kolajda] ") + svgmetin(f)
                if ek.startswith("[ÇİZİM"): n = f"{'O' if t == 'OYSS' else 'T'}{q['no']}"; p = f"/tmp/kor/png/{k}_{n}.png"; os.makedirs("/tmp/kor/png", exist_ok=True); cairosvg.svg2png(url=f, write_to=p, output_width=640); res.append((n, p))
                elif not f.endswith(".svg") and os.path.exists(f): n = f"{'O' if t == 'OYSS' else 'T'}{q['no']}"; res.append((n, f)); ek = f"[RESİM {n}: kolajda]"
                elif not ek: ek = "[SAHNE GÖRSELİ, tarifi] " + q.get("gorsel_istem", "")
            for a in ("tablo", "belge", "metin"):
                if q.get(a): ek += " [EK] " + json.dumps(q[a], ensure_ascii=False)
            o.append(f"### {'O' if t == 'OYSS' else 'T'}{q['no']}\n{ek}\n{duz(q['kok'])}\n" + ("\n".join(f"{h}) {duz(s)}" for h, s in zip("ABCDE", q["secenekler"])) if q.get("secenekler") else "\n".join(f"{p['label'] or i}) {duz(p['kok'])}" for i, p in enumerate(q["parts"]))))
    open(f"/tmp/kor/{k}.md", "w").write("\n\n".join(o))
    for i in range(0, len(res), 12):
        subprocess.run(["montage"] + [z for n, f in res[i:i+12] for z in ("-label", n, f)] + ["-tile", "4x", "-geometry", "440x330+8+8", "-pointsize", "20", f"/tmp/kor/{k}_{i//12+1}.png"])
    print(k, len(o), "soru", len(res), "resim", os.path.getsize(f"/tmp/kor/{k}.md") // 1024, "KB")
