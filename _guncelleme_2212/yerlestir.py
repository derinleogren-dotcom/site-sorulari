"""python3 yerlestir.py GELEN_KLASÖR [--dene]  — üretilen görselleri, etiketlerini basıp bekleyen sorulara yerleştirir.
Etiket yerleri etiket_konum.json'dadır: {kod: [[x, y, yazı], …]} (x, y görsele oranla 0-1; tek harf/rakam daire, öteki yazılar kutu olur).
Kırpılacak görsel {"kirp": [x0, y0, x1, y1], "etiket": […]} diye yazılır; etiket yerleri kırpılmış görsele göredir.
Etiketi istenen ama konumu yazılmamış görseller yerleştirilmez, listelenir. "ATLA" yazılanlar yerleştirilmez."""
import sys, os, json, glob
from PIL import Image, ImageDraw, ImageFont
from ortak import *
from denet import SOS, INK
YAZI = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

def bas(im, L):
    d = ImageDraw.Draw(im); W, H = im.size
    for x, y, t, *b in L:
        x, y = x * W, y * H; tek = len(t) == 1; f = ImageFont.truetype(YAZI, int(W * (b[0] if b else (.034 if tek else .025))))
        l, u, r, a = d.textbbox((0, 0), t, font=f); w, h = r - l, a - u
        if tek:
            R = W * .027; d.ellipse((x - R, y - R, x + R, y + R), fill="#fff", outline="#1d1d1f", width=4)
        else:
            p = W * .008; x = min(max(x, w / 2 + p + 4), W - w / 2 - p - 4)
            d.rounded_rectangle((x - w / 2 - p, y - h / 2 - p, x + w / 2 + p, y + h / 2 + p), 6, fill="#fff", outline="#1d1d1f", width=2)
        d.text((x - w / 2 - l, y - h / 2 - u), t, font=f, fill="#1d1d1f")
    return im

def hazirla(im, k):
    if isinstance(k, dict):
        x0, y0, x1, y1 = k["kirp"]; W, H = im.size; im = im.crop((int(x0*W), int(y0*H), int(x1*W), int(y1*H))); k = k.get("etiket", [])
    return bas(im, k)

def main():
    G = {os.path.splitext(os.path.basename(f))[0]: f for f in glob.glob(sys.argv[1] + "/*") if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))}
    K = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "etiket_konum.json"), encoding="utf-8")); dene = "--dene" in sys.argv
    kalan = set(G); n = 0; eksik = []; atla = []
    for k in SOS + INK:
        for ad, y in setler(k):
            d = oku(y); deg = False
            for no, s in sorular(d):
                c = s.get("gorsel_bekleyen")
                if c not in G: continue
                kalan.discard(c)
                if K.get(c) == "ATLA": atla.append(c); continue
                if s.get("gorsel_etiketleri") and c not in K: eksik.append(c); continue
                yol = f"gorseller/{c}.jpg"; n += 1
                if dene: continue
                os.makedirs(os.path.join(os.path.dirname(y), "gorseller"), exist_ok=True)
                hazirla(Image.open(G[c]).convert("RGB"), K.get(c, [])).save(os.path.join(os.path.dirname(y), yol), quality=88)
                s["gorsel"] = yol; s.pop("gorsel_bekleyen"); deg = True
            if deg: json.dump(d, open(y, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("yerleşen", n, "· etiketi eksik", eksik, "· atlanan", atla, "· sorusu bulunmayan", sorted(kalan))

if __name__ == "__main__": main()
