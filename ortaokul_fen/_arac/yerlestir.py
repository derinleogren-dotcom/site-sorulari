# Gelen görselleri kazanım klasörlerine koyar: python3 _arac/yerlestir.py <açılmış zip klasörü>
# <KOD>_<Pnn>.png -> <sınıf>/<KOD>_*/ham/<Pnn>.jpg (en çok 1600 px). İptal edilmiş (sorularda kullanılmayan) anahtarları atlar.
import sys, os, glob, re
from PIL import Image
sayac = {}
for f in sorted(glob.glob(sys.argv[1] + "/**/*.*", recursive=True)):
    m = re.match(r"(F[B]?\.[\d.]+)_(P\d+)\.(png|jpe?g|webp)$", os.path.basename(f), re.I)
    if not m: print("atlandı (ad):", f); continue
    d = glob.glob(f"*_sinif/{m[1]}_*")
    if not d or f'"{m[2]}"' not in open(d[0] + "/sorular.py").read().replace("'", '"'): print("atlandı (kullanılmıyor):", m[0]); continue
    os.makedirs(d[0] + "/ham", exist_ok=True); im = Image.open(f).convert("RGB"); im.thumbnail((1600, 1600)); im.save(f"{d[0]}/ham/{m[2]}.jpg", quality=90)
    sayac[d[0]] = sayac.get(d[0], 0) + 1
for k, v in sayac.items(): print(k, v)
