#!/usr/bin/env python3
"""Konu metnini KM kurallarına göre denetler (Konu_Motoru_Katalogu.md §3, §4, §6).
Kullanım: python3 konu_denetle.py metin.md      (dosya verilmezse standart girdi okunur)
✗ düzeltilir, ! bir kez daha bakılır. ✗ varsa çıkış kodu 1.
Bilimsel doğruluğu ve "önce öğret" kuralını (KM3) denetlemez; onlar okunarak denetlenir."""
import re, sys

ELEMENT = set("""H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr
Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce W Pt Au Hg Tl Pb Bi Rn Ra U""".split())
MADDE = re.compile(r'^\s*(?:⌬|✓|[-•*]\s)\s*')
KISALTMA = re.compile(r'\b(?:vb|vs|örn|yy|Dr|Prof|bkz|No|St)\.', re.I)
CEKINCE = re.compile(r'\b(?:kabul edil\w*|varsay\w+|yaklaşık\w*|den(?:il)?ebilir\w*|söylenebilir\w*)\b', re.I)
BULDURMA = re.compile(r'\b(?:sizce|acaba|hadi|haydi|bildiğiniz gibi|bildiğimiz gibi|hiç düşündünüz mü|merak ettiniz mi)\b', re.I)
OTEKI_SOZ = {'molar kütle': 'mol kütlesi', 'sürat': 'hız', 'referans hâl': 'en kararlı hâl', 'referans hal': 'en kararlı hâl', '273,15': '273',
             'ısı veren tepkime': 'ekzotermik tepkime', 'ısı alan tepkime': 'endotermik tepkime'}
ONSOZ = re.compile(r'^(?:işte|elbette|tabii|tabi|memnuniyetle|harika|umarım|isterseniz|istersen|hazırladım|kaynak:|aşağıda (?:sizin|istediğiniz))', re.I)
TEKLIF = re.compile(r'(?:ister misin(?:iz)?|devam edeyim mi|hazırlayayım mı|hangisini (?:yapayım|yazayım))\s*\??\s*$', re.I)
ACIK_UC = re.compile(r'\b(?:açıklayınız|yorumlayınız|nedenini yazınız|tartışınız|gerekçelendiriniz)\b', re.I)


def cumle_sayisi(t):
    t = re.sub(r'\([^)]*\)', '', re.sub(r'\*\*|__|\*', '', t))
    t = KISALTMA.sub('', t)
    return 1 + len(re.findall(r'(?<!\d)[.!?]\s+(?=[A-ZÇĞİÖŞÜ0-9“"])', t.strip()))


def formul_mu(s):
    """H2O, CaCO3 gibi düz rakamlı formül mü?"""
    p = re.findall(r'([A-Z][a-z]?)(\d*)', s)
    return ''.join(a + b for a, b in p) == s and any(b for _, b in p) and all(a in ELEMENT for a, _ in p) and len(p) + sum(b != '' for _, b in p) > 1


def denetle(metin):
    hata, uyari = [], []
    satirlar = metin.split('\n')
    say, blok_bas, notta = 0, 1, False

    def blok_bitir(n):
        if say > 6: uyari.append((blok_bas, f'arka arkaya {say} madde: araya UYGULA koy ya da kısalt (blok 3–6 madde)'))

    for n, ham in enumerate(satirlar, 1):
        s = re.sub(r'^\s*>\s?', '', ham).strip()
        if not s: continue
        tablo, gorsel = s.startswith('|'), s.strip('*_').startswith('[')
        duz = re.sub(r'\*\*|__', '', s)
        madde = bool(MADDE.match(s)) and not tablo and not re.match(r'^\*[^*\s].*\*$', s) and not s.startswith('**')
        if not madde: notta = bool(re.match(r'^[*_\[]*\[.*\bnot\b', s, re.I))
        if madde:
            if not notta:
                if not say: blok_bas = n
                say += 1
            ic = MADDE.sub('', s)
            c = cumle_sayisi(ic)
            if c > 1: hata.append((n, f'KM5: maddede {c} cümle; ikiye böl'))
            k = len(ic.split())
            if k > 25: uyari.append((n, f'KM5: madde {k} sözcük; kısalt'))
            if ic.rstrip('*_ ').endswith('?'): hata.append((n, 'KM4: madde soru soruyor; bilgiyi söyle'))
        elif re.match(r'^(?:#|UYGULA|BAĞLAM KUR|HATIRLA|\d+\.\s)', duz):
            blok_bitir(n); say = 0
        if re.match(r'^#{3,}\s', s): hata.append((n, 'Başlık ikiden çok düzey'))
        m = CEKINCE.search(duz)
        if m: (hata if madde else uyari).append((n, f'KM4: çekince “{m.group(0)}”'))
        m = BULDURMA.search(duz)
        if m: hata.append((n, f'KM4: buldurma/sohbet sözü “{m.group(0)}”'))
        for a, b in OTEKI_SOZ.items():
            if re.search(r'(?<!\w)' + a, duz, re.I): uyari.append((n, f'KM7: “{a}” yerine “{b}”'))
        if re.match(r'^(?:\d+\.\s*)?Bir öğrenci\b', duz): hata.append((n, 'Soru “Bir öğrenci” diye başlıyor'))
        if ACIK_UC.search(duz): hata.append((n, 'Serbest açık uçlu soru; tablo, eşleştirme ya da seçenekli yap'))
        if ONSOZ.match(duz): hata.append((n, 'Önsöz ya da kapanış cümlesi'))
        if TEKLIF.search(duz): hata.append((n, 'Kullanıcıya soru soruyor'))
        if re.search(r'K[İI]M\.\d', s): hata.append((n, 'Öğrenme çıktısı kodu metinde'))
        if re.search(r'https?://|\]\(', s): hata.append((n, 'Bağlantı'))
        if re.search(r'\$|\\(?:frac|ce|text|mathrm|rightarrow|times|cdot|Delta)|[_^]\{|\\\(|\\\[', s): hata.append((n, 'LaTeX; Unicode yaz'))
        if re.search(r'<?-+>|=>', s) and not re.match(r'^[|\s:-]+$', s): hata.append((n, 'Düz ok; → ya da ⇄ yaz'))
        for w in re.findall(r'\b[A-Z][A-Za-z]*\d[A-Za-z0-9]*\b', duz):
            if formul_mu(w): (uyari if re.fullmatch(r'[A-Z]\d{1,2}', w) else hata).append((n, f'Düz rakamlı formül “{w}”'))
        m = re.search(r'(?<![A-Za-zÇĞİÖŞÜçğıöşü⁰-⁹₀-₉-])((?:[A-Z][a-z]?)+\d?[+-])(?=[\s,.;:)]|$)', duz)
        if m and all(a in ELEMENT | {'X', 'Y', 'Z'} for a in re.findall(r'[A-Z][a-z]?', m.group(1))): hata.append((n, f'Düz yazılmış iyon “{m.group(1)}”'))
        if re.search(r'\b[1-7][spdf]\d{1,2}\b', duz): hata.append((n, 'Elektron dizilimi üst simgesiz'))
        m = re.search(r'(?<![\d.A-Za-zİ])(\d+)\.(\d+)(?![\d.])', duz)
        if m and not (len(m.group(2)) == 3 and m.group(1) != '0') and not re.match(r'^\d+\.\d+', duz): hata.append((n, f'Ondalık nokta “{m.group(0)}”; virgül yaz'))
        if gorsel and re.search(r'Görsel', s):
            mm = re.search(r'(\d{2,3})\s*mm', s)
            if mm and not 86 <= int(mm.group(1)) <= 95: uyari.append((n, f'KM9: görsel {mm.group(1)} mm; tek sütun 86–95 mm'))
    blok_bitir(len(satirlar))

    # Seçenekler ve cevaplar
    duz = re.sub(r'\*\*|__', '', re.sub(r'^\s*>\s?', '', metin, flags=re.M))
    parca = re.split(r'(?=(?<!\w)A\)\s)', duz)
    konum = len(parca[0])
    for p in parca[1:]:
        n = duz.count('\n', 0, konum) + 1
        konum += len(p)
        sec = re.findall(r'(?<!\w)([A-E])\)\s*(.*?)(?=\s*(?<!\w)[A-E]\)|\n\s*\n|\n\s*(?:Cevap|UYGULA|BAĞLAM)|\Z)', p, re.S)
        harf = ''.join(h for h, _ in sec)[:5]
        if harf != 'ABCDE': hata.append((n, f'Seçenekler A–E değil ({harf or "yok"})')); continue
        ic = [' '.join(x.split()).lower() for _, x in sec[:5]]
        if len(set(ic)) < 5: hata.append((n, 'Aynı seçenek iki kez'))
        if any(re.match(r'(?:hepsi|hiçbiri)\b', x) for x in ic): hata.append((n, '“Hepsi/Hiçbiri” seçeneği'))
        m = re.search(r'^\s*Cevap\b\s*:?\s*(.*)$', p, re.M)
        if m and not re.fullmatch(r'[A-E]\.?', m.group(1).strip()): hata.append((n, f'Cevap yalnız harf olmalı: “{m.group(1).strip()[:40]}”'))
    return hata, uyari


if __name__ == '__main__':
    metin = open(sys.argv[1], encoding='utf-8').read() if len(sys.argv) > 1 else sys.stdin.read()
    h, u = denetle(metin)
    for n, x in sorted(h): print(f'✗ {n}. satır: {x}')
    for n, x in sorted(u): print(f'! {n}. satır: {x}')
    print('✓ temiz' if not h and not u else f'{len(h)} hata, {len(u)} uyarı')
    sys.exit(bool(h))
