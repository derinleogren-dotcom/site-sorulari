"""PDF içindeki büyük RGB görselleri 256 renk paletli (Indexed, Flate) olarak yeniden gömer.
İsteğe bağlı 3. argüman: en büyük genişlik (px); daha genişse küçültülür (baskıda yazı boyu değişmez)."""
import sys, zlib, io
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, NumberObject, ArrayObject, ByteStringObject, DecodedStreamObject
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
MAXW = int(sys.argv[3]) if len(sys.argv) > 3 else 0
w = PdfWriter(clone_from=src)
gorulen = set()
for page in w.pages:
    xo = page["/Resources"].get("/XObject")
    if not xo: continue
    xo = xo.get_object()
    for ad in list(xo.keys()):
        ref = xo.raw_get(ad); obj = ref.get_object()
        if obj.get("/Subtype") != "/Image": continue
        key = getattr(ref, "idnum", id(obj))
        if key in gorulen: continue
        gorulen.add(key)
        if int(obj.get("/Width", 0)) < 600: continue
        W, H = int(obj["/Width"]), int(obj["/Height"])
        ham = obj.get_data()
        if len(ham) != W * H * 3: continue
        im = Image.frombytes("RGB", (W, H), ham)
        if MAXW and W > MAXW:
            im = im.resize((MAXW, round(H * MAXW / W)), Image.LANCZOS); W, H = im.size
            obj[NameObject("/Width")] = NumberObject(W); obj[NameObject("/Height")] = NumberObject(H)
        q = im.quantize(int(__import__("os").environ.get("RENK", "256")), method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        pal = bytes(q.getpalette()[:768]); n = len(pal) // 3
        veri = zlib.compress(q.tobytes(), 9)
        for k in ("/SMask", "/DecodeParms", "/Decode", "/Mask"):
            if k in obj: del obj[k]
        obj[NameObject("/ColorSpace")] = ArrayObject([NameObject("/Indexed"), NameObject("/DeviceRGB"), NumberObject(n - 1), ByteStringObject(pal)])
        obj[NameObject("/BitsPerComponent")] = NumberObject(8)
        obj[NameObject("/Filter")] = NameObject("/FlateDecode")
        obj._data = veri
        obj[NameObject("/Length")] = NumberObject(len(veri))
w.write(dst)
