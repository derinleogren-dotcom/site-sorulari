# 4. sınıf Türkçe için yazılı görsel (afiş, not, şiir kartı, tablo, kelime kartları, mesaj ekranı, grafik) çizici. Yalnız PNG.
# Kullanım: ciz(yol, bloklar, stil='beyaz', w=1400)
# Satır içi biçim: **kalın**  __altı çizili__  ==vurgulu==  //eğik//
import re, os
from PIL import Image, ImageDraw, ImageFont
FD = '/usr/share/fonts/truetype/'
FONT = dict(
    sans=FD + 'dejavu/DejaVuSans.ttf', sansb=FD + 'dejavu/DejaVuSans-Bold.ttf',
    serif=FD + 'dejavu/DejaVuSerif.ttf', serifb=FD + 'dejavu/DejaVuSerif-Bold.ttf',
    italik=FD + 'freefont/FreeSerifItalic.ttf', italikb=FD + 'freefont/FreeSerifBoldItalic.ttf',
    egik=FD + 'freefont/FreeSansOblique.ttf', mono=FD + 'freefont/FreeMono.ttf', monob=FD + 'freefont/FreeMonoBold.ttf',
    yuvarlak=FD + 'crosextra/Carlito-Regular.ttf', yuvarlakb=FD + 'crosextra/Carlito-Bold.ttf',
    kitap=FD + 'crosextra/Caladea-Regular.ttf', kitapb=FD + 'crosextra/Caladea-Bold.ttf', kitapi=FD + 'crosextra/Caladea-Italic.ttf')
_fc = {}
def F(k, s):
    if (k, s) not in _fc: _fc[(k, s)] = ImageFont.truetype(FONT[k], s)
    return _fc[(k, s)]
STIL = dict(beyaz=('#FFFFFF', '#5B6B7B'), not_=('#FFF8D6', '#C9A227'), afis=('#FFFFFF', '#E0663A'), kitap=('#FFFDF6', '#8A6D3B'),
            pano=('#F3E2C3', '#9C6B30'), ekran=('#F4F7FB', '#333F4F'), mavi=('#EEF6FF', '#2F6DB5'), yesil=('#F0FAEF', '#3C8D40'), mor=('#F6F0FF', '#6B4FA8'))
BOLD = {'sans': 'sansb', 'serif': 'serifb', 'italik': 'italikb', 'yuvarlak': 'yuvarlakb', 'kitap': 'kitapb', 'mono': 'monob', 'egik': 'sansb'}

def _runs(t):
    out = []; b = u = h = i = False
    for p in re.split(r'(\*\*|__|==|//)', t):
        if p == '**': b = not b
        elif p == '__': u = not u
        elif p == '==': h = not h
        elif p == '//': i = not i
        elif p: out.append((p, b, u, h, i))
    return out

def _wrap(t, w, font, size):
    """-> satırlar: [[(kelime, b,u,h,i), ...], ...]"""
    if '\n' in t: return [l for part in t.split('\n') for l in _wrap(part, w, font, size)]
    words = []
    for txt, b, u, h, i in _runs(t):
        for j, tok in enumerate(re.split(r'( )', txt)):
            if tok: words.append((tok, b, u, h, i))
    lines, cur, cw = [], [], 0
    for tok in words:
        f = _f(font, size, tok[1], tok[4]); tw = f.getlength(tok[0])
        if tok[0] == ' ' and not cur: continue
        if cw + tw > w and cur and tok[0] != ' ':
            while cur and cur[-1][0] == ' ': cur.pop()
            lines.append(cur); cur, cw = [], 0
        cur.append(tok); cw += tw
    if cur: lines.append(cur)
    return lines

def _f(font, size, b, i):
    if i: return F('italikb' if b else 'italik', size)
    return F(BOLD.get(font, font) if b else font, size)

def _drawline(d, x, y, line, font, size, renk, hiz='sol', W=0):
    tw = sum(_f(font, size, t[1], t[4]).getlength(t[0]) for t in line)
    if hiz == 'orta': x = x + (W - tw) / 2
    for tok, b, u, h, i in line:
        f = _f(font, size, b, i); lw = f.getlength(tok)
        if h: d.rectangle([x - 1, y + 2, x + lw + 1, y + size * 1.25], fill='#FFE873')
        d.text((x, y), tok, font=f, fill=renk)
        if u and tok.strip(): d.line([x, y + size * 1.18, x + lw, y + size * 1.18], fill=renk, width=max(2, size // 14))
        x += lw

def _h(size): return int(size * 1.45)

class _Tuval:
    def __init__(s, w): s.w = w; s.ops = []; s.y = 0
    def add(s, h, fn): s.ops.append((s.y, fn)); s.y += h

def ciz(yol, bloklar, stil='beyaz', w=1400, pad=60, cizgili=False):
    zemin, cer = STIL[stil]
    iw = w - 2 * pad; T = _Tuval(w)
    T.y = pad
    for bl in bloklar:
        tur = bl[0]
        if tur == 'baslik':
            txt = bl[1]; size = bl[2] if len(bl) > 2 else 54; renk = bl[3] if len(bl) > 3 else cer
            L = _wrap('**' + txt + '**', iw, 'sans', size)
            def fn(d, y, L=L, size=size, renk=renk):
                for k, l in enumerate(L): _drawline(d, pad, y + k * _h(size), l, 'sans', size, renk, 'orta', iw)
            T.add(len(L) * _h(size) + 20, fn)
        elif tur in ('p', 'yazi', 'orta'):
            txt = bl[1]; font = bl[2] if len(bl) > 2 else 'sans'; size = bl[3] if len(bl) > 3 else 38
            renk = bl[4] if len(bl) > 4 else '#222222'; hiz = 'orta' if tur == 'orta' else 'sol'
            L = _wrap(txt, iw, font, size)
            def fn(d, y, L=L, font=font, size=size, renk=renk, hiz=hiz):
                for k, l in enumerate(L): _drawline(d, pad, y + k * _h(size), l, font, size, renk, hiz, iw)
            T.add(len(L) * _h(size) + 18, fn)
        elif tur == 'siir':
            sat = bl[1]; size = bl[2] if len(bl) > 2 else 40; font = bl[3] if len(bl) > 3 else 'serif'
            def fn(d, y, sat=sat, size=size, font=font):
                yy = y
                for s_ in sat:
                    if s_ == '': yy += _h(size) // 2; continue
                    for l in _wrap(s_, iw, font, size): _drawline(d, pad, yy, l, font, size, '#222', 'orta', iw); yy += _h(size)
            hh = sum(_h(size) // 2 if s_ == '' else _h(size) * len(_wrap(s_, iw, font, size)) for s_ in sat)
            T.add(hh + 18, fn)
        elif tur == 'bosluk':
            T.add(bl[1], lambda d, y: None)
        elif tur == 'cizgi':
            T.add(30, lambda d, y: d.line([pad, y + 12, w - pad, y + 12], fill=cer, width=3))
        elif tur == 'tablo':
            bas, satir = bl[1], bl[2]; size = bl[3] if len(bl) > 3 else 34; oran = bl[4] if len(bl) > 4 else None
            n = len(bas); oran = oran or [1] * n; tot = sum(oran); cws = [iw * o / tot for o in oran]
            def rowh(r):
                return max(len(_wrap(str(c), cws[j] - 24, 'sans', size)) for j, c in enumerate(r)) * _h(size) + 20
            hs = [rowh(bas)] + [rowh(r) for r in satir]
            def fn(d, y, bas=bas, satir=satir, size=size, cws=cws, hs=hs):
                yy = y
                for ri, r in enumerate([bas] + satir):
                    xx = pad
                    for j, c in enumerate(r):
                        d.rectangle([xx, yy, xx + cws[j], yy + hs[ri]], fill=(cer if ri == 0 else ('#FFFFFF' if ri % 2 else '#F2F4F7')), outline='#666', width=2)
                        for k, l in enumerate(_wrap(('**%s**' % c) if ri == 0 else str(c), cws[j] - 24, 'sans', size)):
                            _drawline(d, xx + 12, yy + 10 + k * _h(size), l, 'sans', size, '#FFFFFF' if ri == 0 else '#222', 'orta', cws[j] - 24)
                        xx += cws[j]
                    yy += hs[ri]
            T.add(sum(hs) + 24, fn)
        elif tur == 'kartlar':
            ks = bl[1]; cols = bl[2] if len(bl) > 2 else 2; size = bl[3] if len(bl) > 3 else 36; etiket = bl[4] if len(bl) > 4 else None
            gap = 24; cw = (iw - gap * (cols - 1)) / cols
            rows = [ks[i:i + cols] for i in range(0, len(ks), cols)]
            rh = [max(len(_wrap(k, cw - 40, 'sans', size)) for k in r) * _h(size) + 40 + (_h(30) if etiket else 0) for r in rows]
            def fn(d, y, rows=rows, rh=rh, cw=cw, size=size, etiket=etiket, cols=cols):
                yy = y; idx = 0
                for r, hgt in zip(rows, rh):
                    for j, k in enumerate(r):
                        xx = pad + j * (cw + gap)
                        d.rounded_rectangle([xx, yy, xx + cw, yy + hgt], 18, fill='#FFFFFF', outline=cer, width=4)
                        ty = yy + 20
                        if etiket:
                            d.text((xx + 18, yy + 10), etiket[idx], font=F('sansb', 30), fill=cer); ty += _h(30)
                        for q, l in enumerate(_wrap(k, cw - 40, 'sans', size)): _drawline(d, xx + 20, ty + q * _h(size), l, 'sans', size, '#222', 'orta', cw - 40)
                        idx += 1
                    yy += hgt + gap
            T.add(sum(rh) + gap * len(rows), fn)
        elif tur == 'resim':
            p = bl[1]; frac = bl[2] if len(bl) > 2 else 1.0
            im = Image.open(p).convert('RGB'); tw = int(iw * frac); th = int(im.height * tw / im.width)
            im = im.resize((tw, th), Image.LANCZOS)
            def fn(d, y, im=im, tw=tw):
                d._image.paste(im, (int(pad + (iw - tw) / 2), int(y))); d.rectangle([pad + (iw - tw) / 2, y, pad + (iw + tw) / 2, y + im.height], outline='#888', width=2)
            T.add(th + 24, fn)
        elif tur == 'mesaj':
            ms = bl[1]; size = bl[2] if len(bl) > 2 else 34; bw = iw * 0.72
            hs = [len(_wrap(t, bw - 40, 'sans', size)) * _h(size) + 30 + _h(26) for _, t, _s in ms]
            def fn(d, y, ms=ms, hs=hs, size=size, bw=bw):
                yy = y
                for (kim, t, sag), hh in zip(ms, hs):
                    L = _wrap(t, bw - 40, 'sans', size)
                    ww = max(_f('sans', size, 0, 0).getlength(''.join(x[0] for x in l)) for l in L) + 60
                    ww = max(ww, F('sansb', 26).getlength(kim) + 50)
                    x0 = pad + iw - ww if sag else pad
                    d.rounded_rectangle([x0, yy, x0 + ww, yy + hh - 10], 22, fill='#D6F5D0' if sag else '#FFFFFF', outline='#9AA7B5', width=2)
                    d.text((x0 + 22, yy + 8), kim, font=F('sansb', 26), fill='#2F6DB5')
                    for q, l in enumerate(L): _drawline(d, x0 + 22, yy + 8 + _h(26) + q * _h(size), l, 'sans', size, '#222')
                    yy += hh + 6
            T.add(sum(hs) + 6 * len(ms) + 10, fn)
        elif tur == 'cubuk':
            veri = bl[1]; ylab = bl[2] if len(bl) > 2 else ''; H = 520; vmax = bl[3] if len(bl) > 3 else max(v for _, v in veri)
            adim = bl[4] if len(bl) > 4 else max(1, vmax // 5)
            def fn(d, y, veri=veri, ylab=ylab, H=H, vmax=vmax, adim=adim):
                x0 = pad + 110; y0 = y + H; gw = iw - 130
                d.text((pad, y - 6), ylab, font=F('sans', 26), fill='#333')
                v = 0
                while v <= vmax:
                    yy = y0 - (H - 40) * v / vmax; d.line([x0, yy, x0 + gw, yy], fill='#DDD', width=2)
                    d.text((x0 - 14 - F('sans', 28).getlength(str(v)), yy - 16), str(v), font=F('sans', 28), fill='#333'); v += adim
                d.line([x0, y + 20, x0, y0], fill='#333', width=3); d.line([x0, y0, x0 + gw, y0], fill='#333', width=3)
                n = len(veri); bw = gw / n
                renk = ['#4F8FD6', '#E0663A', '#3C8D40', '#C9A227', '#8E5BB8', '#D64F7A']
                for k, (lab, val) in enumerate(veri):
                    bx = x0 + k * bw + bw * 0.2; hh = (H - 40) * val / vmax
                    d.rectangle([bx, y0 - hh, bx + bw * 0.6, y0], fill=renk[k % 6], outline='#333', width=2)
                    for q, l in enumerate(_wrap(lab, bw - 10, 'sans', 28)): _drawline(d, x0 + k * bw + 5, y0 + 10 + q * 36, l, 'sans', 28, '#222', 'orta', bw - 10)
            T.add(H + 110, fn)
        elif tur == 'konusma':  # [(ad, renk, metin)]
            ks = bl[1]; size = bl[2] if len(bl) > 2 else 36; r = 46
            hs = [max(2 * r + 10, len(_wrap(t, iw - 2 * r - 70, 'sans', size)) * _h(size) + 34) for _, _, t in ks]
            def fn(d, y, ks=ks, hs=hs, size=size):
                yy = y
                for (ad, rk, t), hh in zip(ks, hs):
                    d.ellipse([pad, yy, pad + 2 * r, yy + 2 * r], fill=rk, outline='#333', width=3)
                    f = F('sansb', 30); ini = ad[:2] if len(ad) > 0 else ''
                    d.text((pad + r - f.getlength(ad[0]) / 2, yy + r - 20), ad[0], font=f, fill='white')
                    d.text((pad + r - F('sans', 22).getlength(ad) / 2, yy + 2 * r + 2), ad, font=F('sans', 22), fill='#333')
                    bx = pad + 2 * r + 40
                    d.rounded_rectangle([bx, yy, pad + iw, yy + hh - 14], 24, fill='#FFFFFF', outline='#7A8794', width=3)
                    d.polygon([(bx, yy + 30), (bx - 26, yy + 44), (bx, yy + 58)], fill='#FFFFFF', outline='#7A8794')
                    d.line([bx, yy + 33, bx, yy + 55], fill='#FFFFFF', width=4)
                    for q, l in enumerate(_wrap(t, iw - 2 * r - 90, 'sans', size)): _drawline(d, bx + 24, yy + 14 + q * _h(size), l, 'sans', size, '#222')
                    yy += hh + 22
            T.add(sum(hs) + 22 * len(ks), fn)
        else:
            raise ValueError(tur)
    H = int(T.y + pad)
    im = Image.new('RGB', (w, H), zemin); d = ImageDraw.Draw(im)
    if cizgili or stil == 'not_':
        for yy in range(pad + 58, H - 20, 55): d.line([30, yy, w - 30, yy], fill='#E9D9A0', width=2)
        d.line([pad - 20, 0, pad - 20, H], fill='#E8A0A0', width=3)
    bw_ = 10 if stil in ('afis', 'pano') else 5
    d.rounded_rectangle([bw_ // 2, bw_ // 2, w - bw_ // 2 - 1, H - bw_ // 2 - 1], 26, outline=cer, width=bw_)
    for y, fn in T.ops: fn(d, y)
    os.makedirs(os.path.dirname(yol), exist_ok=True); im.save(yol, optimize=True)
    return yol
