# 4. sınıf Türkçe (T.4.3.x) ortak kısayollar: soru kısayolu, görsel yolu, derleme + son işlem.
import sys, subprocess
sys.path.insert(0, '/home/user/tr4_betikler')
from sozel3 import S, O, derle
from kart4 import ciz
P = '/mnt/project-files/'
B5 = 'gorseller/turkce/5/'
def gd(kod, v): return f'/home/user/site-sorulari/gorseller/turkce/4/{kod}/{kod}_{v}.png'
KAL = {'K2': 'K2 · tek doğru', 'K3': 'K3 · olumsuz kök', 'K6': 'K6 · eşleştirme', 'K7': 'K7 · sıralama', 'K8': 'K8 · boşluk doldurma',
       'K9': 'K9 · doğru-yanlış', 'K10': 'K10 · hata bulma', 'K13': 'K13 · görüş', 'BG': 'BG · bağlam', 'US': 'US · uzun şıklı',
       'GR': 'GR · tablo/grafik okuma', 'T3k': 'T3k · karar', 'GS': 'GS · resim okuma', 'K5': 'K5 · çok sütunlu', 'K11': 'K11 · süreç'}
ZZ = {'k': 'kolay', 'o': 'orta', 'z': 'zor'}
def Q(k, z, kok, dogru, yanlis, cozum, g=None):
    """yanlis: 'şık|neden;;şık|neden;;şık|neden' ya da liste"""
    if isinstance(yanlis, str): yanlis = [tuple(x.split('|', 1)) for x in yanlis.split(';;')]
    if not kok.rstrip().endswith('</b>'):
        i = kok.rfind('<br>')
        kok = (kok[:i + 4] + '<b>' + kok[i + 4:] + '</b>') if i >= 0 else '<b>' + kok + '</b>'
    return S(KAL[k], ZZ[z], 'görsel' if g else 'sözel', kok, dogru, yanlis, cozum, gorsel=g)
def OY(gorev, z, kok, parts, g=None): return O(gorev, ZZ[z], kok, parts, gorsel=g)
def bitir(kod, cikti, konu, T, O_, seed):
    derle(kod=kod, cikti=cikti, ders='Türkçe', ders_kod='turkce', ders_klasor='turkce', konu=konu, T=T, O_=O_, seed=seed,
          gorsel_hedef=0.6, sinif=4, not_='4. sınıf, 2019 programı; 4 şık.')
    subprocess.run(['python3', '/home/user/tr4_betikler/son_isle.py', f'/home/user/site-sorulari/ilkokul_havuz/turkce/4_sinif/{kod}'], check=True)
