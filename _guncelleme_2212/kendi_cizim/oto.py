"""\"Setting:\" biçimli istemleri okuyup tarif satırına çevirir: python3 oto.py > t_oto.py"""
import json, re, zlib
R = {r["kod"]: r for r in json.load(open("/tmp/bek.json"))}; L = json.load(open("/tmp/lis.json"))
q = lambda s: re.findall(r'"([^"]+)"', s)
print('"""oto.py ile istemlerden çıkarıldı."""')
for k in L:
    o = R[k]["oz"]; h = zlib.crc32(k.encode())
    if "Setting:" not in o: continue
    n = re.findall(r'"(\d)\. ([^"]+)"', o); kart = re.findall(r'card "(\w+)": "([^"]+)"', o); ad = re.findall(r'"([A-ZÇĞİÖŞÜ][a-zçğıöşü]+)": "([^"]+)"', o); zin = re.search(r'exact order: (.+?")\.', o); gz = re.findall(r'masthead "([^"]+)" with headline "([^"]+)"', o)
    b = re.search(r'(?:heading|title) "([^"]+)"', o); b = b[1] if b else ""
    yz = "tahta" if "chalkboard" in o[:200] else "defter" if "notebook" in o[:200] else "muze" if "museum" in o[:200] else "kitap" if "textbook page" in o[:200] else "pano" if "cork" in o[:200] or "notice board" in o[:200] else "kart"
    if gz: s = f"masa(izgara(2, [div('belge gzt', div('gad', a, 'font-size:40px') + div('gta','1' if 0 else '') + div('man2', b) + '<div class=yazi></div>', 'padding:20px 22px') for a, b in {gz!r}], bos=26), 'ahsap')"
    elif zin: s = f"tahta(akis([kutu(x,'ciz orta') for x in {q(zin[1])!r}], 'v'), {'yesil siyah'.split()[h%2]!r})"
    elif kart:
        y = {"pano": f"pano(X, c={['','yesil','mavi','gri'][h%4]!r})"}.get(yz, f"masa(X, {['ahsap','acik','yesilz','tas'][h%4]!r})")
        s = y.replace("X", f"izgara(2, [kart(a, sim(b), b) for a, b in {kart!r}], bos=30)")
    elif ad: s = [f"tahta(konusma({ad!r}), {['yesil','siyah'][h//7%2]!r})", f"kagit(konusma({ad!r}), 'duvar', s='background:#eaf2f5')", f"kagit(konusma({ad!r}), 'tas', s='background:#fbf3df')"][h % 3]
    elif "concept map" in o: L_ = [x for x in q(o.split("each box containing")[1].split(". Beside")[0])] if "each box containing" in o else []; s = f"tahta(merkez(kutu({q(o)[0]!r},'ciz orta','font-weight:700'), [kutu(x,'ciz orta') for x in {L_!r}]), 'yesil')"
    elif n:
        y = {"tahta": f"lambda x: tahta(x, {['yesil','siyah'][h%2]!r})", "defter": f"lambda x: defter(x, {['kare','cizgi','sari'][h%3]!r})", "muze": f"lambda x: afis(x, '#f7f1e3', '#4b3a2a', 'lacivert', c={['a','b'][h%2]!r})", "kitap": "lambda x: kagit(x, 'acik', c='kitap')", "pano": f"lambda x: pano('<div style=\"background:#fff;padding:26px 30px\">'+x+'</div>', c={['','yesil','mavi','gri'][h%4]!r})", "kart": f"lambda x: kagit(x, {['ahsap','acik','yesilz','tas'][h%4]!r}, c={['','krem'][h//5%2]!r})"}[yz]
        s = f"notlar({b!r}, {n!r}, {y})"
    else: s = "None  # ELLE"
    print(f'C("{k}", {s})')
