import sys,os
D=sys.argv[1]; M="#7d140f"; L="#b5574f"; BG="#fffaf7"; F='font-family="DejaVu Sans, Arial, sans-serif"'
def w(n,s): open(os.path.join(D,n),'w').write(s)
# 2 zihin haritası
cx,cy=200,140
br=[("Aile","ağabey",95,45),("5/B sınıfı","sınıf başkanı",305,45),("Basketbol takımı","kaptan",95,235),("Okul korosu","solist",305,235)]
s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 280" width="400" height="280" {F}>'
for g,r,x,y in br:
    s+=f'<line x1="{cx}" y1="{cy}" x2="{x}" y2="{y}" stroke="{L}" stroke-width="2"/>'
s+=f'<circle cx="{cx}" cy="{cy}" r="40" fill="{M}"/><text x="{cx}" y="{cy+6}" text-anchor="middle" font-size="18" fill="#fff" font-weight="bold">Kerem</text>'
for g,r,x,y in br:
    s+=f'<rect x="{x-92}" y="{y-32}" width="184" height="64" rx="10" fill="{BG}" stroke="{L}" stroke-width="2"/>'
    s+=f'<text x="{x}" y="{y-6}" text-anchor="middle" font-size="16" font-weight="bold" fill="{M}">{g}</text>'
    s+=f'<text x="{x}" y="{y+15}" text-anchor="middle" font-size="15" fill="#333">Rol: {r}</text>'
w("2.svg",s+'</svg>')
# 4 yaka kartları
cards=[("Kütüphane Görevlisi","Okul Kütüphanesi","book"),("Takım Kaptanı","Mahalle Futbol Takımı","ball"),("Gönüllü","Yeşil Doğa Derneği","tree"),("Koro Üyesi","Okul Korosu","note")]
s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 190" width="560" height="190" {F}>'
for i,(r,g,ic) in enumerate(cards):
    x=10+i*138
    s+=f'<rect x="{x}" y="20" width="128" height="160" rx="10" fill="#fff" stroke="{L}" stroke-width="2"/>'
    s+=f'<rect x="{x+49}" y="8" width="30" height="16" rx="4" fill="#999"/>'
    s+=f'<circle cx="{x+20}" cy="40" r="12" fill="{M}"/><text x="{x+20}" y="45" text-anchor="middle" font-size="14" fill="#fff" font-weight="bold">{i+1}</text>'
    ix,iy=x+64,85
    if ic=="book": s+=f'<path d="M{ix-26},{iy-18} h24 v36 h-24 z M{ix+2},{iy-18} h24 v36 h-24 z" fill="{BG}" stroke="{M}" stroke-width="2"/><line x1="{ix}" y1="{iy-18}" x2="{ix}" y2="{iy+18}" stroke="{M}" stroke-width="2"/>'
    if ic=="ball": s+=f'<circle cx="{ix}" cy="{iy}" r="22" fill="#fff" stroke="{M}" stroke-width="2"/><polygon points="{ix},{iy-8} {ix+8},{iy-2} {ix+5},{iy+7} {ix-5},{iy+7} {ix-8},{iy-2}" fill="{M}"/>'
    if ic=="tree": s+=f'<rect x="{ix-3}" y="{iy}" width="6" height="22" fill="#7a5230"/><circle cx="{ix}" cy="{iy-6}" r="18" fill="#5a9a4a"/>'
    if ic=="note": s+=f'<circle cx="{ix-10}" cy="{iy+14}" r="8" fill="{M}"/><circle cx="{ix+14}" cy="{iy+8}" r="8" fill="{M}"/><path d="M{ix-2},{iy+14} V{iy-18} L{ix+22},{iy-24} V{iy+8}" fill="none" stroke="{M}" stroke-width="3"/>'
    s+=f'<text x="{x+64}" y="138" text-anchor="middle" font-size="12.5" font-weight="bold" fill="{M}">{r}</text>'
    s+=f'<text x="{x+64}" y="160" text-anchor="middle" font-size="10.5" fill="#333">{g}</text>'
w("4.svg",s+'</svg>')
# 8 zaman şeridi
ev=[("2022","İlkokula başladı","öğrenci"),("2024","Kardeşi doğdu","abla"),("Eylül 2026","Ortaokula başladı","5/C öğrencisi"),("Ekim 2026","Okul gazetesi kulübüne girdi","muhabir")]
s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 200" width="600" height="200" {F}>'
s+=f'<line x1="20" y1="70" x2="575" y2="70" stroke="{M}" stroke-width="3"/><polygon points="575,62 592,70 575,78" fill="{M}"/>'
for i,(t,o,r) in enumerate(ev):
    x=85+i*145
    s+=f'<circle cx="{x}" cy="70" r="8" fill="{L}"/><text x="{x}" y="45" text-anchor="middle" font-size="14" font-weight="bold" fill="{M}">{t}</text>'
    s+=f'<rect x="{x-68}" y="92" width="136" height="88" rx="8" fill="{BG}" stroke="{L}"/>'
    words=o.split(); l1=" ".join(words[:2]); l2=" ".join(words[2:])
    s+=f'<text x="{x}" y="115" text-anchor="middle" font-size="12" fill="#333">{l1}</text>'
    if l2: s+=f'<text x="{x}" y="131" text-anchor="middle" font-size="12" fill="#333">{l2}</text>'
    s+=f'<text x="{x}" y="164" text-anchor="middle" font-size="12.5" font-weight="bold" fill="{M}">Rol: {r}</text>'
w("8.svg",s+'</svg>')
# 11 sütun grafiği
data=[("Spor kulübü",12),("Okul korosu",8),("İzci grubu",6),("Gönüllü grubu",4)]
s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 290" width="400" height="290" {F}>'
s+=f'<text x="215" y="20" text-anchor="middle" font-size="15" font-weight="bold" fill="{M}">5/A sınıfında gruplara üye öğrenci sayısı</text>'
x0,y0,h=62,245,196
for v in range(0,15,2):
    y=y0-v*h/14
    s+=f'<line x1="{x0}" y1="{y}" x2="392" y2="{y}" stroke="#e7dcda"/><text x="{x0-7}" y="{y+5}" text-anchor="end" font-size="14">{v}</text>'
s+=f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-h-6}" stroke="#333"/><line x1="{x0}" y1="{y0}" x2="392" y2="{y0}" stroke="#333"/>'
s+=f'<text x="20" y="150" font-size="14" transform="rotate(-90 20 150)" text-anchor="middle">Öğrenci sayısı</text>'
for i,(n,v) in enumerate(data):
    x=x0+14+i*80; bh=v*h/14
    s+=f'<rect x="{x}" y="{y0-bh}" width="50" height="{bh}" fill="{L}"/>'
    w1,w2=n.split()
    s+=f'<text x="{x+25}" y="{y0+18}" text-anchor="middle" font-size="14">{w1}</text><text x="{x+25}" y="{y0+35}" text-anchor="middle" font-size="14">{w2}</text>'
w("11.svg",s+'</svg>')
# --- yeniden: 4 (2x2) ve 8 (dikey)
s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 330" width="380" height="330" {F}>'
for i,(r,g,ic) in enumerate(cards):
    x=10+(i%2)*186; y0=12+(i//2)*162
    s+=f'<rect x="{x}" y="{y0+10}" width="176" height="146" rx="10" fill="#fff" stroke="{L}" stroke-width="2"/>'
    s+=f'<rect x="{x+73}" y="{y0}" width="30" height="16" rx="4" fill="#999"/>'
    s+=f'<circle cx="{x+22}" cy="{y0+32}" r="13" fill="{M}"/><text x="{x+22}" y="{y0+38}" text-anchor="middle" font-size="16" fill="#fff" font-weight="bold">{i+1}</text>'
    ix,iy=x+88,y0+62
    if ic=="book": s+=f'<path d="M{ix-26},{iy-18} h24 v36 h-24 z M{ix+2},{iy-18} h24 v36 h-24 z" fill="{BG}" stroke="{M}" stroke-width="2"/>'
    if ic=="ball": s+=f'<circle cx="{ix}" cy="{iy}" r="22" fill="#fff" stroke="{M}" stroke-width="2"/><polygon points="{ix},{iy-8} {ix+8},{iy-2} {ix+5},{iy+7} {ix-5},{iy+7} {ix-8},{iy-2}" fill="{M}"/>'
    if ic=="tree": s+=f'<rect x="{ix-3}" y="{iy}" width="6" height="22" fill="#7a5230"/><circle cx="{ix}" cy="{iy-6}" r="18" fill="#5a9a4a"/>'
    if ic=="note": s+=f'<circle cx="{ix-10}" cy="{iy+14}" r="8" fill="{M}"/><circle cx="{ix+14}" cy="{iy+8}" r="8" fill="{M}"/><path d="M{ix-2},{iy+14} V{iy-18} L{ix+22},{iy-24} V{iy+8}" fill="none" stroke="{M}" stroke-width="3"/>'
    s+=f'<text x="{x+88}" y="{y0+115}" text-anchor="middle" font-size="15" font-weight="bold" fill="{M}">{r}</text>'
    s+=f'<text x="{x+88}" y="{y0+138}" text-anchor="middle" font-size="14" fill="#333">{g}</text>'
w("4.svg",s+'</svg>')
s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 300" width="380" height="300" {F}>'
s+=f'<line x1="40" y1="15" x2="40" y2="285" stroke="{M}" stroke-width="3"/><polygon points="32,282 40,298 48,282" fill="{M}"/>'
for i,(t,o,r) in enumerate(ev):
    y=40+i*68
    s+=f'<circle cx="40" cy="{y}" r="8" fill="{L}"/>'
    s+=f'<rect x="60" y="{y-26}" width="310" height="56" rx="8" fill="{BG}" stroke="{L}"/>'
    s+=f'<text x="72" y="{y-4}" font-size="13.5" fill="#333"><tspan font-weight="bold" fill="{M}">{t}:</tspan> {o}</text>'
    s+=f'<text x="72" y="{y+19}" font-size="15" font-weight="bold" fill="{M}">Rol: {r}</text>'
w("8.svg",s+'</svg>')
