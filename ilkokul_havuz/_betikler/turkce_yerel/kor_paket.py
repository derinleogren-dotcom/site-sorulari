# Kör çözüm paketi: cevapsız soru listesi (kök, şıklar, mutlak görsel yolu) -> /tmp/kor/<kod>.json
import json, sys, os, re
os.makedirs('/tmp/kor', exist_ok=True)
for yol in sys.argv[1:]:
    d = json.load(open(yol)); kod = d['ogrenme_ciktisi'].split()[0]
    base = os.path.dirname(os.path.abspath(yol))
    out = []
    for q in d['sorular']:
        g = q.get('gorsel'); g = os.path.normpath(os.path.join(base, g)) if g else None
        out.append(dict(no=q['no'], kok=re.sub('<[^>]+>', ' ', q['kok'].replace('<br>', '\n')), secenekler=q['secenekler'], gorsel=g, **({'tablo': q['tablo']} if q.get('tablo') else {})))
    json.dump(out, open(f'/tmp/kor/{kod}.json', 'w'), ensure_ascii=False, indent=1); print(kod, len(out))
