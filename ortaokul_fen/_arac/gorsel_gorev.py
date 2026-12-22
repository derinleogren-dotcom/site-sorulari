"""Çizilecek görselin istemini, etiketlerini ve onu kullanan soruları basar.
python3 _arac/gorsel_gorev.py F.8.3.1.2 P04 P12 ..."""
import sys, glob, json, importlib.util, os
kod = sys.argv[1]; d = os.path.abspath(glob.glob(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), f"*_sinif/{kod}_*"))[0])
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location("S", d + "/sorular.py"); S = importlib.util.module_from_spec(sp); os.chdir(d); sp.loader.exec_module(S)
T = json.load(open(d + "/site.json"))["sorular"]; O = json.load(open(d + "/oyss.json"))["sorular"]
print("KLASÖR", d)
for p in sys.argv[2:]:
    i, et = S.GEM[p] if isinstance(S.GEM[p], tuple) else (S.GEM[p], [])
    print(f"\n===== {p}\nİSTEM: {i}\nKODUN ALTA EKLEYECEĞİ ETİKETLER: {et}")
    for q in T:
        if str(q.get("gorsel", "")).endswith(p + ".png"): print(f"T{q['no']}: {q['kok']}\n  " + "\n  ".join(f"{h}) {s}" for h, s in zip("ABCD", q["secenekler"])) + f"\n  CEVAP {q['cevap']}: {q['cozum']}")
    for q in O:
        if str(q.get("gorsel", "")).endswith(p + ".png"): print(f"OYSS{q['no']}: {q['kok']}\n  " + "\n  ".join(f"{x['label']}) {x['kok']} -> {x['beklenen']}" for x in q["parts"]))
