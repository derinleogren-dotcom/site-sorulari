
import re
def blok(path, n, yeni):
    s = open(path).read()
    m = re.search(r'\n# %d ·[^\n]*\n' % n, s)
    assert m, (path, n)
    m2 = re.search(r'\n(# \d+ ·|set_yaz)', s[m.end():])
    s = s[:m.start()] + '\n' + yeni.strip('\n') + '\n' + s[m.end() + m2.start():]
    open(path, 'w').write(s)
def tip(path, n, eski, yeni):
    s = open(path).read()
    m = re.search(r'\n# %d ·[^\n]*\n' % n, s); m2 = re.search(r'\n(# \d+ ·|set_yaz)', s[m.end():])
    seg = s[m.start(): m.end() + m2.start()]
    assert seg.count(eski) == 1, (path, n, eski)
    s = s.replace(seg, seg.replace(eski, yeni)); open(path, 'w').write(s)
