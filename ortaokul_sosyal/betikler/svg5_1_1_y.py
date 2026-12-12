import sys
M="#7d140f"; L="#b5574f"; BG="#fffaf7"; F='font-family="DejaVu Sans, Arial, sans-serif"'
s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 210" width="400" height="210" {F}>'
def box(x,title,lines):
    r=f'<rect x="{x}" y="10" width="165" height="190" rx="10" fill="{BG}" stroke="{L}" stroke-width="2"/>'
    r+=f'<rect x="{x}" y="10" width="165" height="36" rx="10" fill="{M}"/><text x="{x+82}" y="34" text-anchor="middle" font-size="14.5" fill="#fff" font-weight="bold">{title}</text>'
    y=70
    for t,b in lines:
        r+=f'<text x="{x+10}" y="{y}" font-size="13.5" fill="{M}" font-weight="{"bold" if b else "normal"}">{t}</text>'; y+=21
    return r
s+=box(8,"İlkokulda (4. sınıf)",[("Grup:",1),("• 4/A sınıfı",0),("",0),("Rol:",1),("• nöbetçi öğrenci",0)])
s+=f'<path d="M178,105 H214" stroke="{M}" stroke-width="3"/><polygon points="212,97 226,105 212,113" fill="{M}"/>'
s+=box(228,"Ortaokulda (5. sınıf)",[("Gruplar:",1),("• 5/C sınıfı",0),("• satranç kulübü",0),("Roller:",1),("• sınıf temsilcisi",0),("• kulüp üyesi",0)])
open(sys.argv[1],'w').write(s+'</svg>')
