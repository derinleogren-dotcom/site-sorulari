# Son işlem (17.12): kaynak etiketi, cevap harfi dengesi (sözel şıklar), art arda aynı harf ≤2, OYSS TAM/KISMİ/SIFIR + emir kipi görev cümlesi.
# Kullanım: python3 son_isle.py <kazanım klasörü> [...]
import json, sys, random, re
from collections import Counter
KAYNAK = 'özgün · FeWrite ilkokul havuzu (2026-27)'
def kismi(p):
    o = p['olcut']
    if p['puan'] <= 1: return 'Tek puanlık; kısmi puan yok.'
    if re.search(r'Her doğru 1 p|1 p, .*1 p', o): return 'İstenenlerden yalnız biri doğruysa 1 p.'
    if o.startswith('Uygun'): return 'Doğru yönde ama eksik ya da belirsiz açıklama 1 p.'
    if 'Eksiksiz' in o: return 'Bir öğesi eksik ya da hatalıysa 1 p.'
    if 'çift' in o or 'örnek' in o: return 'Biri uygun, diğeri hatalıysa 1 p.'
    return 'Yol/yöntem doğru, sonuç hatalıysa 1 p.'
def isle(d):
    tp = f'{d}/test/sorular.json'; t = json.load(open(tp)); Q = t['sorular']
    L = 'ABCD'[:len(Q[0]['secenekler'])]; n = len(Q); R = random.Random(n * 7 + len(d))
    hedef = {c: n // len(L) + (1 if i < n % len(L) else 0) for i, c in enumerate(L)}
    say = lambda q: all(re.fullmatch(r'[\d ]+', s) for s in q['secenekler'])
    num = lambda x: int(x.replace(' ', ''))
    fmt = lambda v: f'{v:,}'.replace(',', ' ') if v >= 10000 else str(v)
    def kaydir(q, yon):  # sayısal şıkta bir çeldiriciyi doğrunun öbür yanına taşı (yon -1: harf öne, +1: harf arkaya)
        ss = q['secenekler']; d = ss[L.index(q['cevap'])]; dv = num(d)
        ced = {q['secenekler'][L.index(k)]: v for k, v in q['celdiriciler'].items()}
        aday = [x for x in ss if x != d and (num(x) < dv if yon == -1 else num(x) > dv)]
        if not aday: return False
        cik = max(aday, key=num) if yon == -1 else min(aday, key=num)
        adim = 100 if dv >= 1000 else 10 if dv >= 50 else 1
        for k in range(1, 9):
            v = dv + yon * -1 * adim * k if False else (dv + adim * k if yon == -1 else dv - adim * k)
            if v > 0 and fmt(v) not in ss: break
        else: return False
        ced.pop(cik); ced[fmt(v)] = f"{'Fazla' if v > dv else 'Eksik'} hesaplanmış; doğru sonuç {d}."
        yeni = sorted([d] + list(ced), key=num); q['secenekler'] = yeni; q['cevap'] = L[yeni.index(d)]
        q['celdiriciler'] = {L[yeni.index(x)]: r for x, r in ced.items()}
        q['sonuc'] = f"Doğru cevap {q['cevap']}) {d}. " + ' '.join(f"{k} şıkkı olmaz: {v}" for k, v in sorted(q['celdiriciler'].items()))
        return True
    for _ in range(200):
        c = Counter(q['cevap'] for q in Q)
        fazla = [x for x in L if c[x] > hedef[x] + 1]
        if not fazla: break
        x = fazla[0]; eksik = min(L, key=lambda y: c[y] - hedef[y])
        yon = -1 if L.index(eksik) < L.index(x) else 1
        ok = any(kaydir(q, yon) for q in R.sample(Q, n) if say(q) and q['cevap'] == x)
        if not ok: break
    cnt = Counter(q['cevap'] for q in Q if say(q))
    serbest = [q for q in Q if not say(q)]
    for q in serbest:  # sözel şıklarda doğru cevabı en eksik harfe taşı
        eks = max(L, key=lambda c: (hedef[c] - cnt[c], R.random()))
        dogru = q['secenekler'][L.index(q['cevap'])]
        ced = {q['secenekler'][L.index(k)]: v for k, v in q['celdiriciler'].items()}
        diger = [s for s in q['secenekler'] if s != dogru]; R.shuffle(diger)
        diger.insert(L.index(eks), dogru); q['secenekler'] = diger; q['cevap'] = eks; cnt[eks] += 1
        q['celdiriciler'] = {L[diger.index(s)]: v for s, v in ced.items()}
        q['sonuc'] = f"Doğru cevap {eks}) {dogru}. " + ' '.join(f"{k} şıkkı olmaz: {v}" for k, v in sorted(q['celdiriciler'].items()))
    for _ in range(5000):  # art arda aynı harf ≤2, aynı görsel art arda değil
        bad = [i for i in range(2, n) if Q[i]['cevap'] == Q[i-1]['cevap'] == Q[i-2]['cevap']]
        bad += [i for i in range(1, n) if Q[i]['gorsel'] and Q[i]['gorsel'] == Q[i-1]['gorsel']]
        if not bad: break
        i = R.choice(bad); j = R.randrange(n); Q[i], Q[j] = Q[j], Q[i]
    else: raise SystemExit(d + ': sıra düzeltilemedi')
    for i, q in enumerate(Q, 1): q['no'] = i; q['kaynak'] = KAYNAK
    json.dump(t, open(tp, 'w'), ensure_ascii=False, indent=1)
    op = f'{d}/OYSS/sorular.json'; o = json.load(open(op))
    for q in o['sorular']:
        q['kaynak'] = KAYNAK
        q['gorev_cumlesi'] = 'Aşağıdaki soruları cevapla; işlemlerini ve açıklamalarını göster.'
        for p in q['parts']:
            p['puanlama'] = dict(tam=f"{p['puan']} p: {p['cevap']}", kismi=kismi(p), sifir='0 p: boş, ilgisiz ya da yanlış cevap.')
    json.dump(o, open(op, 'w'), ensure_ascii=False, indent=1)
    print(d.split('/')[-1], 'son işlem tamam ·', dict(Counter(q['cevap'] for q in Q)))
for d in sys.argv[1:]: isle(d.rstrip('/'))
