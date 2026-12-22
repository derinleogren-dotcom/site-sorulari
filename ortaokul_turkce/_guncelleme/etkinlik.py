"""Maarif etkinlik sayfası basar: python3 etkinlik.py <etkinlik.json> ...
Her JSON'un yanına <ad>_ogrenci.pdf ve <ad>_ogretmen.pdf yazar (A4, kör kopyada da okunur).
Alanlar: no, ad, sinif, amac, cikti, sure, bicim, etiket, renk?, giris, uyaran?, gorevler[ ], olcek?, ogretmen{ad: metin|liste}
dinleme? {baslik, metin[ ]}: metin yalnız öğretmen kâğıdında basılır.
--denet: yalnız denetler ve sayfa sayılarını yazar.
Görev: harf?, bilesen?, yonerge, uyaran? (belge.py türü; liste olabilir), sutun? (uyaranları yan yana dizer),
       satir? (yanıt çizgisi), tablo? {basliklar, satirlar, cevaplar, en?}, cevap (öğretmen kâğıdında kırmızı)
tablo.satirlar içinde "" boş hücredir; tablo.cevaplar aynı ölçüde cevap hücreleridir."""
import sys,os,re,json,subprocess,tempfile
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import belge
CSS='''@page{size:A4;margin:12mm 13mm 14mm}*{box-sizing:border-box}body{margin:0;font:10.6pt/1.42 Inter,"Noto Sans",sans-serif;color:#1c2126}
header{display:flex;border:1.6px solid var(--c);border-radius:7px;overflow:hidden;margin-bottom:8px}
header .s{background:var(--c);color:#fff;padding:8px 14px;font-weight:700;text-align:center;font-size:10pt}header .s b{display:block;font-size:15pt}
header .t{flex:1;padding:7px 14px}header h1{margin:0;font-size:15.5pt;line-height:1.2;color:var(--c)}header small{font-size:8.7pt;color:#46515c}
header .a{width:47mm;padding:9px 12px;font-size:9pt;border-left:1px dashed #9aa4ae}header .a div{border-bottom:1px solid #777;margin-bottom:7px}
.ks{font-size:9pt;border-left:4px solid var(--c);background:var(--a);padding:5px 10px;margin-bottom:9px}
.gi{margin:0 0 9px}.g{margin:0 0 11px;break-inside:avoid}.y{display:flex;gap:8px;font-weight:600;break-after:avoid}.y i{flex:none;font-style:normal;width:21px;height:21px;border-radius:50%;background:var(--c);color:#fff;text-align:center;line-height:21px;font-size:10pt}
.b{font-size:8.6pt;color:var(--c);font-weight:700;margin:0 0 2px 29px}.u{display:grid;gap:9px;margin:7px 0 7px 29px;break-inside:avoid}.u>div{align-self:start}
.ic{font-size:10pt}.ic p{margin:0 0 5px}.ic h2{margin:0 0 5px;font-size:12pt}.ic .k{font-size:9pt}
table{border-collapse:collapse;width:100%}.gt{margin:6px 0 0 29px;width:calc(100% - 29px);font-size:9.8pt}.gt th{background:var(--c);color:#fff;font-weight:600;padding:5px 7px;border:1px solid var(--c)}.gt td{border:1px solid #87919b;padding:5px 7px;height:9.4mm;vertical-align:middle}.gt tr{break-inside:avoid}
.ic th,.ic td{border:1px solid #87919b;padding:4px 7px}.l{height:8.2mm;border-bottom:1px solid #87919b;margin-left:29px}.cv{color:#b3261e;margin:4px 0 0 29px;font-weight:500}td.cv{margin:0}
h3{color:var(--c);font-size:11.5pt;margin:12px 0 4px;border-bottom:1.5px solid var(--c)}ul{margin:3px 0;padding-left:18px}.yk{break-before:page}'''
def yaz(d,og):
    c,a=belge.R[d.get('renk','mavi')]; o=f'<style>{belge.CSS}{CSS}{"body{font-size:9.9pt;line-height:1.34}" if og else ""}:root{{--c:{c};--a:{a}}}</style>'
    o+=f'<header><div class="s">{d["sinif"]}. SINIF<b>{d["no"]}</b>ETKİNLİK</div><div class="t"><h1>{d["ad"]}</h1><small>Türkçe · {d["sure"]} · {d["bicim"]}'+(' · <b style="color:#b3261e">ÖĞRETMEN SÜRÜMÜ</b>' if og else '')+'</small></div>'+('' if og else '<div class="a">Ad Soyad<div>&nbsp;</div>Sınıf / No<div style="margin:0">&nbsp;</div></div>')+'</header>'
    o+=f'<div class="ks"><b>{d["cikti"]}</b>'+(f'<br>{d["etiket"]}' if og else '')+'</div>'+f'<div class="gi">{belge.P(d["giris"])}</div>'
    def uy(u,s):
        u=u if isinstance(u,list) else [u]
        return f'<div class="u" style="grid-template-columns:repeat({s},1fr)">'+''.join(f'<div class="ic">{getattr(belge,"t_"+x["tur"])(x,*belge.R[x.get("renk",d.get("renk","mavi"))])}</div>' for x in u)+'</div>'
    if d.get('dinleme'):
        n=d['dinleme']; o+=f'<div class="ks"><b>Dinleme metni{" (yalnız öğretmende)" if og else ""}: {n["baslik"]}</b><br>'+(belge.P(n['metin']) if og else 'Bu metni öğretmeniniz iki kez okuyacaktır.')+'</div>'
    if d.get('uyaran'): o+=uy(d['uyaran'],d.get('sutun',1))
    for i,g in enumerate(d['gorevler']):
        o+='<div class="g">'+(f'<div class="b">{g["bilesen"]}</div>' if g.get('bilesen') else '')+f'<div class="y"><i>{i+1}</i><span>{g["yonerge"]}</span></div>'
        if g.get('uyaran'): o+=uy(g['uyaran'],g.get('sutun',1))
        t=g.get('tablo')
        if t:
            o+='<table class="gt">'+('<colgroup>'+''.join(f'<col style="width:{x}%">' for x in t['en'])+'</colgroup>' if t.get('en') else '')+'<tr>'+''.join(f'<th>{x}</th>' for x in t['basliklar'])+'</tr>'
            for r,k in zip(t['satirlar'],t['cevaplar']): o+='<tr>'+''.join(f'<td class="cv">{y}</td>' if og and not x else f'<td>{x}</td>' for x,y in zip(r,k))+'</tr>'
            o+='</table>'
        if og and g.get('cevap'): o+=f'<div class="cv">{g["cevap"]}</div>'
        if not og: o+='<div class="l"></div>'*g.get('satir',0)
        o+='</div>'
    if og and d.get('olcek'):
        o+='<h3>Dereceli puanlama</h3><table class="gt" style="margin:0;width:100%"><tr>'+''.join(f'<th>{x}</th>' for x in ('Ölçüt','Geliştirilmeli (1)','Kısmen yeterli (2)','Yeterli (3)'))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in d['olcek'])+'</table>'
    if og:
        for h,m in d['ogretmen'].items(): o+=f'<h3>{h}</h3>'+(belge.P(m) if isinstance(m,str) else '<ul>'+''.join(f'<li>{x}</li>' for x in m)+'</ul>')
    return o
JS='''const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();for(const[y,h]of JSON.parse(require('fs').readFileSync(process.argv[2]))){await p.setContent(h);await p.evaluate(()=>document.fonts.ready);await p.pdf({path:y,format:'A4',printBackground:true,margin:{top:'12mm',bottom:'14mm',left:'13mm',right:'13mm'},displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="width:100%;text-align:center;font-size:8px;color:#555"><span class="pageNumber"></span> / <span class="totalPages"></span></div>'})}await b.close()})()'''
def denetle(d):
    h=[]; G=d['gorevler']; t=json.dumps(d,ensure_ascii=False); ES=re.search(r'ESınıf(\d)',d['etiket'])
    if not 2<=len(G)<=6: h.append(f'görev sayısı {len(G)}')
    for i,g in enumerate(G):
        n=f'G{i+1}: '
        if not g.get('cevap') and not g.get('tablo'): h.append(n+'cevap yok')
        if not g.get('satir') and not g.get('tablo'): h.append(n+'yanıt alanı yok')
        if g.get('satir',0)>8: h.append(n+'satır çok')
        T=g.get('tablo')
        if T:
            k=len(T['basliklar'])
            if len(T['satirlar'])!=len(T['cevaplar']) or any(len(r)!=k for r in T['satirlar']+T['cevaplar']) or (T.get('en') and len(T['en'])!=k): h.append(n+'tablo ölçüsü')
            if any((not a)==(not b) for r,c in zip(T['satirlar'],T['cevaplar']) for a,b in zip(r,c)): h.append(n+'tablo: boş hücrenin cevabı yok ya da dolu hücreye cevap yazılmış')
        if re.search(r'\bA\) |aşağıdakilerden hangisi',g['yonerge']): h.append(n+'çoktan seçmeli')
    if ES and ES[1] in '456' and not d.get('olcek'): h.append('ölçek yok')
    if 'Olası yanılgılar' not in d['ogretmen']: h.append('yanılgı yok')
    if not (d.get('uyaran') or d.get('dinleme') or any(g.get('uyaran') for g in G)): h.append('uyaran yok')
    if re.search(r'okul kulübü|bilim şenliği|aşağıdaki görsel',t.lower()): h.append('yasak bağlam/ifade')
    return h
if __name__=='__main__':
    for f in [x for x in sys.argv[1:] if x.endswith('.json')]:
        for x in denetle(json.load(open(f))): print('✗',os.path.basename(f),x)
    if '--denet' in sys.argv: sys.exit()
    L=[]
    for f in sys.argv[1:]:
        d=json.load(open(f)); L+=[[os.path.abspath(f)[:-5]+s+'.pdf',yaz(d,o)] for s,o in (('_ogrenci',0),('_ogretmen',1))]
    with tempfile.TemporaryDirectory() as t:
        open(t+'/l.json','w').write(json.dumps(L)); open(t+'/c.js','w').write(JS)
        r=subprocess.run(['node',t+'/c.js',t+'/l.json'],capture_output=True,text=True); print(r.stderr[-800:])
    for y,_ in L:
        n=int(re.search(r'Pages:\s*(\d+)',subprocess.run(['pdfinfo',y],capture_output=True,text=True).stdout)[1]); print(n,'sayfa',y+('  ✗ UZUN' if n>(3 if 'ogretmen' in y else 2) else ''))
