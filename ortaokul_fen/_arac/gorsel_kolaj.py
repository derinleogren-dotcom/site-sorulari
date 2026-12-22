"""python3 _arac/gorsel_kolaj.py <çıktı.jpg> <png> <png> ...  : bakmak için ikili kolaj (en çok 6 görsel verin)."""
import sys
from PIL import Image, ImageDraw
I = []
for f in sys.argv[2:]:
    m = Image.open(f).convert("RGB"); m = m.resize((900, int(m.height * 900 / m.width))); ImageDraw.Draw(m).text((6, 4), f[-12:], fill="red"); I.append(m)
S = [I[i:i + 2] for i in range(0, len(I), 2)]; h = [max(m.height for m in s) + 14 for s in S]
W = Image.new("RGB", (1816, sum(h)), "#888"); y = 0
for s, k in zip(S, h):
    for j, m in enumerate(s): W.paste(m, (j * 912, y))
    y += k
W.save(sys.argv[1], quality=88)
