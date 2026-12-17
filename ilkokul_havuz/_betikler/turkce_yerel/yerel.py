# Proje alanı dolu (17.12): çıktılar yerel depoya (/home/user/site-sorulari) yazılır; proje görselleri okunur ve depoya kopyalanır.
import os, sys, json, shutil
sys.path.insert(0, '/home/user/tr4_betik'); sys.path.insert(1, '/mnt/project-files/ilkokul_havuz/_betikler')
REPO = '/home/user/site-sorulari'
PROJE = '/mnt/project-files'
import sozel3
sozel3.KOK = REPO + '/ilkokul_havuz'
_ex = os.path.exists
def _exists(p):
    p = str(p)
    if p.startswith(PROJE + '/gorseller/'):
        return _ex(p) or _ex(REPO + p[len(PROJE):])
    return _ex(p)
os.path.exists = _exists

def gorselleri_kopyala(kod, sinif=4, ders='turkce'):
    d = f'{REPO}/ilkokul_havuz/{ders}/{sinif}_sinif/{kod}'
    n = 0
    for t in ('test', 'OYSS'):
        for q in json.load(open(f'{d}/{t}/sorular.json'))['sorular']:
            g = q.get('gorsel')
            if not g: continue
            hedef = os.path.normpath(os.path.join(d, t, g))
            if _ex(hedef): continue
            kaynak = PROJE + hedef[len(REPO):]
            os.makedirs(os.path.dirname(hedef), exist_ok=True); shutil.copy2(kaynak, hedef); n += 1
    print(kod, 'görsel kopyalandı:', n)

def derle(**kw):
    sozel3.derle(**kw)
    gorselleri_kopyala(kw['kod'], kw.get('sinif', 4), kw.get('ders_kod', 'turkce'))
