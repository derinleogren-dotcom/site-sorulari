#!/usr/bin/env python3
"""Çok sayıda etkinliği tek açık tarayıcıyla basar: python3 bas.py <json> [<json> …]
etkinlik.py ile aynı kodu kullanır; ayrıca öğretmen sayfasının taşıp taşmadığını da söyler."""
import subprocess as sp
import sys
from pathlib import Path

import etkinlik as e

SUNUCU = sp.Popen(["node", str(Path(__file__).with_name("sunucu.mjs"))], stdin=sp.PIPE, stdout=sp.PIPE, text=True, bufsize=1)
assert SUNUCU.stdout.readline().strip() == "READY"


class Kabuk:
    """etkinlik.py'deki tarayıcı çağrısını açık sunucuya yönlendirir."""
    def __getattr__(self, ad):
        return getattr(sp, ad)

    def run(self, komut, **k):
        cikti = [x for x in komut if str(x).startswith("--print-to-pdf=")]
        if not cikti:
            return sp.run(komut, **k)
        SUNUCU.stdin.write(f"{komut[-1]}\t{cikti[0][15:]}\n")
        yanit = SUNUCU.stdout.readline().strip()
        if yanit != "OK":
            raise RuntimeError(yanit)


e.subprocess = Kabuk()
asil_pdf = e.pdf


def pdf(h, out, *a, **k):
    pdf.son = (out, asil_pdf(h, out, *a, **k), h.count('class="sayfa'))
    return pdf.son[1]


e.pdf = pdf
for yol in sys.argv[1:]:
    sys.argv = ["etkinlik.py", yol]
    try:
        e.main()
        out, tasan, n = pdf.son
        if n - 1 in tasan:
            print(f"UYARI öğretmen sayfası taşıyor: {Path(out).name}", file=sys.stderr)
    except Exception as x:
        print("HATA", yol, x, file=sys.stderr)
