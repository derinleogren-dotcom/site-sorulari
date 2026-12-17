# sozel.py'nin sınıf/şık sayısı parametreli sürümü (Hayat Bilgisi 1-3, Türkçe 1-3: 3 şık). Sözel dersler için elle yazılmış soru setlerini derleyen araç.
# Her kazanım betiği T (50 test) ve O (15 OYSS) listelerini doldurur, sonra derle(...) çağrılır.
# Denetimler: 50/15 adet, zorluk 16/18/16 ve 5/5/5, en az 8 kalıp, hiçbir kalıp %20'yi geçmez,
# görsel oranı, aynı görsel en çok 3 test + 1 OYSS, şıklar benzersiz, cevap harfleri dengeli, kök tekrarı yok.
import json, os, random, re
from collections import Counter

KOK = os.environ.get('HAVUZ_KOK', '/mnt/project-files/ilkokul_havuz')



def S(kalip, zorluk, uyaran, kok, dogru, yanlis, cozum, gorsel=None, surec='', beceri=''):
    """yanlis: [(şık, neden yanlış), ...] üç tane."""
    return dict(kalip=kalip, zorluk=zorluk, uyaran=uyaran, kok=kok, _dogru=dogru, _yanlis=yanlis,
                cozum=cozum, gorsel=gorsel, surec=surec, beceri=beceri)


def O(gorev, zorluk, kok, parts, gorsel=None):
    """parts: [(soru, puan, beklenen cevap, puanlama ölçütü)]"""
    return dict(gorev=gorev, zorluk=zorluk, kok=kok, gorsel=gorsel,
                parts=[dict(label=f'{chr(97+i)})', kok=a, soru=a, puan=b, cevap=c, olcut=d, beklenen=f'{c} <i>(Ölçüt: {d})</i>')
                       for i, (a, b, c, d) in enumerate(parts)])


def _gyol(ders_klasor, sinif, kod, g):
    if g is None: return None
    if '/' in g: return g
    return f'gorseller/{ders_klasor}/{sinif}/{kod}/{kod}_{g}.png'


REL = '../../../../../'  # test/ ve OYSS/ klasöründen proje köküne
def _gcikis(p):
    return (REL + p) if p and not p.startswith('/') else p


def derle(*, kod, cikti, ders, ders_kod, ders_klasor, konu, T, O_, seed, gorsel_hedef=0.5, not_='', sinif=4, secenek=None, gorsel_max=3):
    R = random.Random(seed)
    ns = secenek or (3 if sinif < 4 else 4); L = 'ABCD'[:ns]
    hata = []
    if len(T) != 50: hata.append(f'test sayısı {len(T)}')
    if len(O_) != 15: hata.append(f'OYSS sayısı {len(O_)}')
    z = Counter(q['zorluk'] for q in T)
    if (z['kolay'], z['orta'], z['zor']) != (16, 18, 16): hata.append(f'zorluk {dict(z)}')
    oz = Counter(q['zorluk'] for q in O_)
    if (oz['kolay'], oz['orta'], oz['zor']) != (5, 5, 5): hata.append(f'OYSS zorluk {dict(oz)}')
    k = Counter(q['kalip'].split(' ')[0] for q in T)
    if len(k) < 8: hata.append(f'kalıp çeşidi {len(k)}')
    for a, n in k.items():
        if n > 10: hata.append(f'kalıp {a} {n} > 10')
    g = sum(1 for q in T if q['gorsel'])
    if g < gorsel_hedef * 50: hata.append(f'görselli {g}/50 < %{int(gorsel_hedef*100)}')
    gk = Counter(q['gorsel'] for q in T if q['gorsel'])
    for a, n in gk.items():
        if n > gorsel_max: hata.append(f'görsel {a} {n} test sorusunda')
    koks = Counter(q['kok'] for q in T)
    for a, n in koks.items():
        if n > 1: hata.append(f'kök tekrarı: {a[:60]}')
    for i, q in enumerate(T):
        if len(q['_yanlis']) != ns - 1: hata.append(f'{i+1}: yanlış şık sayısı')
        ss = [q['_dogru']] + [t for t, _ in q['_yanlis']]
        if len(set(ss)) != ns: hata.append(f'{i+1}: şık tekrarı')
        if q['kalip'].startswith('K3') and '<u>' not in q['kok']: hata.append(f'{i+1}: olumsuz kök altı çizili değil')
    for i, q in enumerate(O_):
        if q['gorsel'] and gk.get(q['gorsel'], 0) + sum(1 for o in O_[:i+1] if o['gorsel'] == q['gorsel']) > gorsel_max + 1: hata.append(f'OYSS {i+1}: görsel {q["gorsel"]} çok kullanılmış')
    for q in list(T) + list(O_):
        p = _gyol(ders_klasor, sinif, kod, q['gorsel'])
        if p and not os.path.exists('/mnt/project-files/' + p): hata.append(f'görsel yok: {p}')
    if hata:
        raise SystemExit(kod + ' DENETİM HATASI:\n  ' + '\n  '.join(hata))

    # cevap harfleri dengeli
    sira = list(range(50)); R.shuffle(sira)
    for _ in range(200):  # aynı görsel art arda gelmesin
        deg = False
        for j in range(1, 50):
            if T[sira[j]]['gorsel'] and T[sira[j]]['gorsel'] == T[sira[j - 1]]['gorsel']:
                kk = R.randrange(50); sira[j], sira[kk] = sira[kk], sira[j]; deg = True
        if not deg: break
    # sayısal sorularda harf sıralamadan gelir; kalan sorular toplamı dengeleyecek biçimde dağıtılır
    def _sayisal(q): return all(re.fullmatch(r'\d+', s) for s in [q['_dogru']] + [x for x, _ in q['_yanlis']])
    sabit = {}
    for i in sira:
        q = T[i]
        if _sayisal(q):
            v = sorted([q['_dogru']] + [x for x, _ in q['_yanlis']], key=int); sabit[i] = L[v.index(q['_dogru'])]
    hedef = Counter({c: 50 // ns + (1 if j < 50 % ns else 0) for j, c in enumerate(L)})
    hedef.subtract(Counter(sabit.values()))
    kalan = [c for c in L for _ in range(max(0, hedef[c]))]
    while len(kalan) < 50 - len(sabit): kalan.append(L[len(kalan) % ns])
    R.shuffle(kalan); it = iter(kalan)
    har = [sabit[i] if i in sabit else next(it) for i in sira]
    cikis = []
    for no, (i, h) in enumerate(zip(sira, har), 1):
        q = dict(T[i]); dogru, yanlis = q.pop('_dogru'), q.pop('_yanlis')
        if q['kalip'].startswith(('K6', 'K7', 'K9')):  # dizi şıkları kendi sırasında karışık kalsın
            pass
        sec = [t for t, _ in yanlis]; R.shuffle(sec); sec.insert(L.index(h), dogru)
        if all(re.fullmatch(r'\d+', s) for s in sec):  # sayısal şıklar artan sırada
            sec.sort(key=int); h = L[sec.index(dogru)]
        nd = dict(yanlis)
        cz = q.pop('cozum')
        neden = ' '.join(f"{L[sec.index(t)]} şıkkı olmaz: {nd[t]}" for t in sorted(nd, key=sec.index))
        q.update(no=no, secenekler=sec, cevap=h, ilke=cz, sonuc=f"Doğru cevap {h}) {dogru}. {neden}", cozum=cz,
                 celdiriciler={L[sec.index(t)]: nd[t] for t in nd},
                 gorsel=_gcikis(_gyol(ders_klasor, sinif, kod, q['gorsel'])), ogrenme_ciktisi=f'{kod} {cikti}',
                 etiket=f"{sinif} · {ders} · {q['uyaran']} · {q['zorluk']} · {kod}", baglam=True,
                 kok_tipi='olumsuz' if q['kalip'].startswith('K3') else 'olumlu', surum=1)
        cikis.append(q)
    d = f'{KOK}/{ders_kod}/{sinif}_sinif/{kod}'
    os.makedirs(f'{d}/test', exist_ok=True); os.makedirs(f'{d}/OYSS', exist_ok=True)
    bas = dict(kademe='ilkokul', ders=ders, ders_kod=ders_kod, sinif=sinif, program='maarif' if sinif < 4 else '2018', ogrenme_ciktisi=f'{kod} {cikti}')
    json.dump(dict(bas, baslik=f'{ders} · {kod} {konu} · Site Havuzu', sinav_profili='okul', not_=not_, sorular=cikis),
              open(f'{d}/test/sorular.json', 'w'), ensure_ascii=False, indent=1)
    oy = []
    for no, q in enumerate(O_, 1):
        q = dict(q); q.update(no=no, tur='açık uçlu', puan=sum(p['puan'] for p in q['parts']),
                              gorsel=_gcikis(_gyol(ders_klasor, sinif, kod, q['gorsel'])), ogrenme_ciktisi=f'{kod} {cikti}')
        oy.append(q)
    json.dump(dict(bas, baslik=f'{ders} · {kod} {konu} · OYSS Havuzu', sinav_profili='ortak sınav', sorular=oy),
              open(f'{d}/OYSS/sorular.json', 'w'), ensure_ascii=False, indent=1)
    # okunur önizleme (öğretmen kontrolü)
    md = [f'# {kod} {cikti}', '', f'{ders} {sinif} · 50 test + 15 OYSS · görselli test: {g}/50 · kalıplar: ' +
          ', '.join(f'{a} {n}' for a, n in sorted(k.items())), '']
    for q in cikis:
        md += [f"## {q['no']}. ({q['kalip']} · {q['zorluk']}{' · ' + os.path.basename(q['gorsel']) if q['gorsel'] else ''})", '',
               re.sub('<[^>]+>', '', q['kok'].replace('<br>', '\n\n')), '']
        md += [f"{L[j]}) {s}" for j, s in enumerate(q['secenekler'])]
        md += ['', f"**Cevap: {q['cevap']}.** {q['cozum']}", '']
        md += [f"- {a}: {b}" for a, b in sorted(q['celdiriciler'].items())] + ['']
    md += ['# OYSS (açık uçlu)', '']
    for q in oy:
        md += [f"## O{q['no']}. ({q['gorev']} · {q['zorluk']} · {q['puan']} puan{' · ' + os.path.basename(q['gorsel']) if q['gorsel'] else ''})", '',
               re.sub('<[^>]+>', '', q['kok'].replace('<br>', '\n\n')), '']
        for j, p in enumerate(q['parts'], 1):
            md += [f"{j}) {p['soru']} ({p['puan']} p)", f"   - Beklenen: {p['cevap']}", f"   - Ölçüt: {p['olcut']}"]
        md.append('')
    open(f'{d}/SORULAR_ONIZLEME.md', 'w').write('\n'.join(md))
    print(kod, 'tamam · görselli', g, '· kalıp', dict(k), '· cevap', dict(Counter(q['cevap'] for q in cikis)))
