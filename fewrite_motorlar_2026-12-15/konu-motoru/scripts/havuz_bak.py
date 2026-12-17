#!/usr/bin/env python3
"""Soru havuzunda bir konunun UYGULA'ya uyan sorularını yazar (yalnız okur).
Kullanım (FeWrite klasöründe): python3 havuz_bak.py 10-5-1 [sözcük ...]
Görsel, grafik ya da bağlam isteyen sorular gelmez. Kolaydan zora, kısadan uzuna en çok 8 soru."""
import json, re, sys
from pathlib import Path

OS = {'S1': ['Yalnız I', 'Yalnız II', 'I ve II', 'I ve III', 'II ve III'], 'S2': ['Yalnız I', 'Yalnız II', 'I ve II', 'I ve III', 'I, II ve III'],
      'S3': ['Yalnız I', 'Yalnız III', 'I ve II', 'II ve III', 'I, II ve III'], 'S4': ['Yalnız II', 'Yalnız III', 'I ve II', 'I ve III', 'II ve III'],
      'S5': ['Yalnız I', 'Yalnız II', 'Yalnız III', 'I ve III', 'II ve III'], 'S6': ['Yalnız III', 'I ve II', 'I ve III', 'II ve III', 'I, II ve III']}
ALT, UST = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉'), str.maketrans('0123456789+-−', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻')


def formul(m):
    govde, _, yuk = m.group(1).partition('^')
    return re.sub(r'(?<=[A-Za-z)\]])\d+', lambda x: x.group().translate(ALT), govde) + yuk.translate(UST)


def duz(t):
    t = re.sub(r'\{([^{}]*)\}', formul, str(t))
    t = re.sub(r'(?<=\d)\^([-−]?\d+)', lambda m: m.group(1).translate(UST), t)
    return re.sub(r'\s*<br>\s*', '\n', t).replace('__', '')


def tablo(h, r):
    satir = lambda x: '| ' + ' | '.join(duz(y).replace('\n', ' ') for y in x) + ' |'
    return '\n'.join(([satir(h), '|' + '---|' * len(h)] if h else []) + [satir(x) for x in r])


def soru(q):
    s = [duz(q['on'])] if q.get('on') else []
    if q.get('tb'): s.append(tablo(q['tb'].get('h') or [], q['tb'].get('r', [])))
    if q.get('ks2'): s.append(duz(q['ks2']))
    s += [f'{a}. {duz(o)}' for a, o in zip(('I', 'II', 'III', 'IV'), q.get('onc') or [])]
    if q.get('sab'): s.append('Verilen: ' + duz(q['sab']))
    s.append(f"**{duz(q['ks'])}**")
    if q.get('iki'):
        s.append(tablo([''] + q['iki']['h'], [[f'{a})'] + x for a, x in zip('ABCDE', q['iki']['r'])]))
    else:
        sec = [f'{a}) {duz(x)}' for a, x in zip('ABCDE', q.get('sec') or OS[q['os']])]
        s.append(('  ' if sum(map(len, sec)) < 90 else '\n').join(sec))
    return '\n'.join(s + [f"Cevap: {q['c']}"])


kucuk = lambda t: t.replace('İ', 'i').replace('I', 'ı').lower()
if len(sys.argv) < 2: sys.exit(__doc__)
kod, ara = sys.argv[1], [kucuk(a) for a in sys.argv[2:]]
havuz = next((d / 'soru-havuzu/taslak/konu' for d in [Path.cwd(), *Path.cwd().parents] if (d / 'soru-havuzu/taslak/konu').is_dir()), None)
if not havuz: sys.exit('Soru havuzu bu bilgisayarda yok; soruyu yaz.')
p = havuz / kod / 'sorular.json'
if not p.exists(): sys.exit(f'Havuzda {kod} sorusu yok; soruyu yaz.')
uygun = [(q, soru(q)) for q in json.loads(p.read_text(encoding='utf-8')) if not any(q.get(a) for a in ('gs', 'gr', 'cizim', 'bg'))]
uygun = [(q, t) for q, t in uygun if all(a in kucuk(t) for a in ara)]
uygun.sort(key=lambda x: (('Kolay', 'Orta', 'Zor').index(x[0]['zr']) if x[0].get('zr') in ('Kolay', 'Orta', 'Zor') else 1, len(x[1])))
print(f'{kod}: {len(uygun)} uygun soru' + (f', ilk {min(8, len(uygun))}' if uygun else '; soruyu yaz.'))
for q, t in uygun[:8]: print(f"\n=== {kod}/{q['id']} · {q.get('zr')} · {q.get('kk')}\n{t}")
