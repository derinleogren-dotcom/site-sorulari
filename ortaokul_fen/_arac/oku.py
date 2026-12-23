# Kazanımın bütün sorularını denetim için sıkışık döker: python3 _arac/oku.py <klasör> [T|O]
import sys, os, importlib.util
d = os.path.abspath(sys.argv[1]); ne = sys.argv[2] if len(sys.argv) > 2 else "TO"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sp = importlib.util.spec_from_file_location("s", d + "/sorular.py"); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
def g(x):
    a = x.get("g")
    return "" if not a else f" [{a}:{'GEMİNİ ' + str(S.GEM[a][0] if isinstance(S.GEM[a], tuple) else S.GEM[a])[:420] if a in S.GEM else 'KOD gorseller/' + a + '.png'}]"
if "T" in ne:
    for i, x in enumerate(S.T, 1):
        di = x["s"].index(x["dogru"]) if x.get("sira") else 0
        print(f"T{i} {x['tip']}|{x['kalip']}|{x['z']}{g(x)}\n{x['k']}")
        for j, s in enumerate(x["s"]): print(("  + " if j == di else "  - ") + str(s) + ("" if j == di else f"  « {x['cel'][j]}"))
        print("  Ç:", x["coz"], "\n")
if "O" in ne:
    for i, x in enumerate(S.O, 1):
        print(f"O{i} {x['tip']}|{x['z']}{g(x)}\n{x['k']}")
        for p in x["p"]: print(f"  · {p[0]} ({p[2]}p)\n    = {p[1]}\n    kısmi: {p[3]}")
        print()
