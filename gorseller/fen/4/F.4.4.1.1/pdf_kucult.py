"""PDF içindeki büyük RGB görselleri 256 renk paletli (Indexed, Flate) olarak yeniden gömer; çözünürlük aynı kalır."""
import sys, zlib, io
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, NumberObject, ArrayObject, ByteStringObject, DecodedStreamObject
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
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
        q = im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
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
