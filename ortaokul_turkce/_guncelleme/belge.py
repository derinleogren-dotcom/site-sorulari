"""Okunaklı Türkçe belge, tablo ve grafik görselleri (HTML -> Chromium -> PNG).
Kullanım: python3 belge.py <belgeler.json> <cikti_klasoru>
belgeler.json: {"<kod>": {"tur": "...", ...}, ...}  ->  <cikti_klasoru>/<kod>.png
Sütun genişliği (85 mm) için 440 px'lik sayfada çizilir, 3 kat çözünürlükle kaydedilir.

Türler ve alanları (metinlerde <b>, <i>, <u> kullanılabilir):
 gazete    gazete, tarih, baslik, spot, metin[ ], sahne?
 kitap     ust, baslik?, metin[ ], sayfa          (öykü, roman, deneme sayfası)
 siir      baslik, dizeler[ ] ("" = kıta arası), sair?
 defter    baslik?, satirlar[ ]                   (el notu, günlük, taslak)
 mesaj     kisi, mesajlar[[kim, metin, saat]]     (kim "ben" ise sağda)
 eposta    kimden, kime, konu, metin[ ]
 yorum     baslik, yorumlar[[ad, metin]]          (I, II, III... numaralanır)
 afis      baslik, alt?, satirlar[ ], dip?, sahne?
 web       adres, baslik, metin[ ], sahne?
 sozluk    madde, tur_bilgisi?, anlamlar[ ] ("anlam|örnek cümle")
 kartlar   baslik?, kartlar[[baslik, metin]], sutun? (1 ya da 2), numara? ("1"|"I"|"A"|"")
 diyalog   konusmalar[[ad, metin]]
 tablo     baslik?, basliklar[ ], satirlar[[ ]]
 akis      baslik?, adimlar[[baslik, metin]]
 ag        merkez, dallar[[baslik, metin]]        (kavram haritası)
 kunye     baslik, alanlar[[ad, deger]]           (kitap künyesi, bilet, form, etiket)
 levha     satirlar[ ]                            (tabela, uyarı levhası)
 grafik    cins (sutun|yatay|cizgi|pasta), baslik, etiketler[ ], seriler[[ad, [değerler]]], eksen?, birim?
 sahne     dosya, etiketler[[metin, x%, y%]]      (Gemini sahnesi üzerine numara/etiket)
"sahne" alanı Gemini PNG yoludur. İsteğe bağlı "renk": kirmizi|mavi|yesil|turuncu|mor|gri|kahve.
"""
import sys,json,os,base64,hashlib,math,html,subprocess,tempfile
R={'kirmizi':('#b3261e','#fdecea'),'mavi':('#1f5fa8','#e8f1fb'),'yesil':('#2c7a4b','#e8f5ec'),'turuncu':('#b85c00','#fdf0e1'),'mor':('#6a3d9a','#f2ebf9'),'gri':('#46515c','#eef1f4'),'kahve':('#7a5230','#f7efe4')}
PAL=['#1f5fa8','#e08a1e','#2c7a4b','#b3261e','#6a3d9a','#7a8794']
def img(p,stil=''):
    m='jpeg' if p.lower().endswith(('jpg','jpeg')) else 'png'
    return f'<img src="data:image/{m};base64,{base64.b64encode(open(p,"rb").read()).decode()}" style="width:100%;display:block;{stil}">'
def P(L): return ''.join(f'<p>{x}</p>' for x in ([L] if isinstance(L,str) else L))
def num(i,t='1'): return {'1':str(i+1),'I':['I','II','III','IV','V','VI','VII'][i],'A':'ABCDEFG'[i],'':''}[t]
def rozet(s,c): return f'<span class="rz" style="border-color:{c};color:{c}">{s}</span>' if s else ''
def sahne(d,stil=''): return img(d['sahne'],stil) if d.get('sahne') else ''
def t_gazete(d,c,a): return f'<div style="border:1px solid #777;padding:12px 14px;background:#fbfaf5;font-family:Liberation Serif"><div style="text-align:center;font-weight:700;font-size:22px;border-bottom:3px double #333;padding-bottom:4px">{d["gazete"]}</div><div class="k" style="display:flex;justify-content:space-between;border-bottom:1px solid #999;margin-bottom:8px"><span>{d.get("tarih","")}</span><span>{d.get("sayfa","")}</span></div><h2 style="font-size:20px">{d["baslik"]}</h2>'+(f'<div style="font-weight:700;margin:4px 0 6px">{d["spot"]}</div>' if d.get('spot') else '')+sahne(d,'margin:6px 0')+f'<div style="text-align:justify">{P(d["metin"])}</div></div>'
def t_kitap(d,c,a): return f'<div style="background:#fffdf7;border:1px solid #cbbf9f;border-left:9px solid {c};padding:14px 20px 8px 18px;font-family:Liberation Serif;font-size:17px"><div class="k" style="text-align:center;font-style:italic;margin-bottom:6px">{d.get("ust","")}</div>'+(f'<h2 style="text-align:center">{d["baslik"]}</h2>' if d.get('baslik') else '')+f'<div class="gir" style="text-align:justify">{P(d["metin"])}</div><div class="k" style="text-align:center">{d.get("sayfa","")}</div></div>'
def t_siir(d,c,a): return f'<div style="border:1.5px solid {c};padding:14px 22px;background:#fff;font-family:Liberation Serif;font-size:18px;line-height:1.5"><h2 style="color:{c};margin-bottom:8px">{d.get("baslik","")}</h2>'+''.join(f'<div>{x or "&nbsp;"}</div>' for x in d['dizeler'])+(f'<div style="text-align:right;font-style:italic;margin-top:6px">{d["sair"]}</div>' if d.get('sair') else '')+'</div>'
def t_defter(d,c,a): return f'<div style="border:1px solid #9ab;border-radius:4px;padding:10px 14px 12px 44px;background:linear-gradient(90deg,transparent 33px,#e58 33px,#e58 34.5px,transparent 34.5px),repeating-linear-gradient(#fff 0 27px,#cfdceb 27px 28px);line-height:28px;font-family:Caladea;font-style:italic;font-size:17px"><div style="font-weight:700;color:{c};height:{28 if d.get("baslik") else 0}px">{d.get("baslik","")}</div>'+''.join(f'<div>{x or "&nbsp;"}</div>' for x in d['satirlar'])+'</div>'
def t_mesaj(d,c,a):
    o=f'<div style="border:7px solid #2b2f36;border-radius:24px;overflow:hidden;background:#eef0ea;width:400px;margin:auto"><div style="background:{c};color:#fff;font-weight:700;padding:8px 14px">{d["kisi"]}</div><div style="padding:10px">'
    for m in d['mesajlar']:
        k,x,s=(m+[''])[:3]; b=k=='ben'
        o+=f'<div style="display:flex;justify-content:{"flex-end" if b else "flex-start"};margin:5px 0"><div style="max-width:80%;background:{"#d8f0c8" if b else "#fff"};border:1px solid #c5cbbf;border-radius:10px;padding:5px 10px">'+('' if b or not k else f'<b style="color:{c};font-size:14px">{k}</b><br>')+f'{x}<div class="k" style="text-align:right;font-size:12px">{s}</div></div></div>'
    return o+'</div></div>'
def t_eposta(d,c,a): return f'<div style="border:1px solid #9aa4ae;border-radius:8px;overflow:hidden;background:#fff"><div style="background:{a};padding:8px 14px;border-bottom:1px solid #c5ccd3;font-size:15px"><b>Kimden:</b> {d["kimden"]}<br><b>Kime:</b> {d["kime"]}<br><b>Konu:</b> {d["konu"]}</div><div style="padding:10px 14px">{P(d["metin"])}</div></div>'
def t_yorum(d,c,a): return f'<div style="border:1px solid #b9c0c7;border-radius:8px;background:#fff;padding:10px 12px"><h2 style="font-size:17px">{d["baslik"]}</h2>'+''.join(f'<div style="display:flex;gap:9px;border-top:1px solid #dde1e5;padding:7px 0">{rozet(num(i,"I"),c)}<div><b style="font-size:15px">{n}</b><br>{x}</div></div>' for i,(n,x) in enumerate(d['yorumlar']))+'</div>'
def t_afis(d,c,a): return f'<div style="border:4px solid {c};background:{a};padding:14px;text-align:center">{sahne(d,"margin-bottom:10px")}<div style="font-size:26px;font-weight:800;color:{c};line-height:1.15">{d["baslik"]}</div><div style="font-size:18px;font-weight:600;margin:5px 0 8px">{d.get("alt","")}</div>'+P(d.get('satirlar',[]))+(f'<div style="background:{c};color:#fff;font-weight:700;padding:5px;margin-top:8px">{d["dip"]}</div>' if d.get('dip') else '')+'</div>'
def t_web(d,c,a): return f'<div style="border:1px solid #8b949e;border-radius:9px;overflow:hidden;background:#fff"><div style="background:#dfe3e8;padding:6px 10px;display:flex;gap:6px;align-items:center"><i class="n"></i><i class="n"></i><i class="n"></i><span style="flex:1;background:#fff;border-radius:10px;padding:1px 10px;font-size:14px">{d["adres"]}</span></div>{sahne(d)}<div style="padding:10px 14px"><h2 style="color:{c}">{d["baslik"]}</h2>{P(d["metin"])}</div></div>'
def t_sozluk(d,c,a): return f'<div style="border-top:4px solid {c};border-bottom:4px solid {c};background:#fff;padding:10px 14px;font-family:Liberation Serif;font-size:17px"><b style="font-size:23px;color:{c}">{d["madde"]}</b> <i>{d.get("tur_bilgisi","")}</i>'+''.join('<div style="margin-top:5px"><b>%d.</b> %s%s</div>'%(i+1,x.split('|')[0],f' <i>“{x.split("|")[1]}”</i>' if '|' in x else '') for i,x in enumerate(d['anlamlar']))+'</div>'
def t_kartlar(d,c,a):
    s=d.get('sutun',1); return (f'<h2 style="text-align:center;margin-bottom:8px">{d["baslik"]}</h2>' if d.get('baslik') else '')+f'<div style="display:grid;grid-template-columns:repeat({s},1fr);gap:9px">'+''.join(f'<div style="border:1.5px solid {c};border-radius:8px;background:{a};padding:8px 11px"><div style="display:flex;gap:8px;align-items:center;{"font-weight:700" if b else ""}">{rozet(num(i,d.get("numara","1")),c)}<span>{b or x}</span></div>{P(x) if x and b else ""}</div>' for i,(b,x) in enumerate(d['kartlar']))+'</div>'
def t_diyalog(d,c,a):
    ad=[]; o=''
    for n,x in d['konusmalar']:
        if n not in ad: ad.append(n)
        i=ad.index(n); r=PAL[i%6]; b=i%2
        o+=f'<div style="display:flex;flex-direction:{"row-reverse" if b else "row"};gap:9px;margin:7px 0;align-items:flex-start"><div style="min-width:58px;text-align:center;font-weight:700;font-size:14px;color:{r}"><div style="width:32px;height:32px;border-radius:50%;background:{r};color:#fff;line-height:32px;margin:auto;font-size:17px">{n[0]}</div>{n}</div><div style="border:1.5px solid {r};border-radius:12px;padding:6px 11px;background:#fff">{x}</div></div>'
    return o
def t_tablo(d,c,a): return (f'<h2 style="text-align:center;margin-bottom:7px;font-size:17px">{d["baslik"]}</h2>' if d.get('baslik') else '')+f'<table><tr>'+''.join(f'<th style="background:{c};color:#fff">{x}</th>' for x in d['basliklar'])+'</tr>'+''.join(f'<tr style="background:{a if i%2 else "#fff"}">'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for i,r in enumerate(d['satirlar']))+'</table>'
def t_akis(d,c,a): return (f'<h2 style="text-align:center;margin-bottom:7px">{d["baslik"]}</h2>' if d.get('baslik') else '')+'<div style="text-align:center;font-size:20px;line-height:20px;color:#555">↓</div>'.join(f'<div style="border:1.5px solid {c};border-radius:8px;background:{a};padding:6px 12px"><b>{b}</b>{" " if b and x else ""}{x}</div>' for b,x in d['adimlar'])
def t_ag(d,c,a): return f'<div style="text-align:center"><span style="display:inline-block;background:{c};color:#fff;font-weight:700;border-radius:20px;padding:8px 20px;font-size:18px">{d["merkez"]}</span></div><div style="height:14px;border-left:2px solid {c};margin-left:50%"></div><div style="border-top:2px solid {c};padding-top:0;display:grid;grid-template-columns:repeat({min(2,len(d["dallar"]))},1fr);gap:0 12px">'+''.join(f'<div><div style="height:12px;border-left:2px solid {c};margin-left:50%"></div><div style="border:1.5px solid {c};border-radius:8px;padding:6px 10px;background:{a};text-align:center"><b>{b}</b><br>{x}</div></div>' for b,x in d['dallar'])+'</div>'
def t_kunye(d,c,a): return f'<div style="border:2px solid {c};border-radius:8px;overflow:hidden;background:#fff"><div style="background:{c};color:#fff;font-weight:700;padding:7px 14px;font-size:18px">{d["baslik"]}</div>'+''.join(f'<div style="display:flex;border-top:1px dashed #b5bcc4;padding:5px 14px"><b style="width:130px;flex:none">{x}</b><span>{y}</span></div>' for x,y in d['alanlar'])+'</div>'
def t_levha(d,c,a): return f'<div style="background:{c};border:4px solid #fff;outline:3px solid {c};border-radius:10px;color:#fff;text-align:center;padding:14px;font-weight:700;font-size:20px;margin:4px">{"<br>".join(d["satirlar"])}</div>'
def t_sahne(d,c,a): return f'<div style="position:relative">{img(d["dosya"])}'+''.join(f'<span style="position:absolute;left:{x}%;top:{y}%;transform:translate(-50%,-50%);background:#fff;border:2px solid #222;border-radius:14px;padding:1px 9px;font-weight:700">{t}</span>' for t,x,y in d.get('etiketler',[]))+'</div>'
def sar(x,w,X,y,T):
    n=['']
    for k in str(x).split():
        if n[-1] and (len(n[-1])+len(k)+1)*7.3>w: n.append('')
        n[-1]=(n[-1]+' '+k).strip()
    return ''.join(T(X,y+(i-(len(n)-1)/2)*15,k,'end',13) for i,k in enumerate(n))
def fmt(v): return str(v).replace('.',',')
def t_grafik(d,c,a):
    W,H=440,270; E=d['etiketler']; S=d['seriler']; b=d.get('birim',''); f=lambda v:('%'+fmt(v) if b=='%' else fmt(v)); o=''
    T=lambda x,y,s,an='middle',z=14,w=400,cl='#222':f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{an}" font-size="{z}" font-weight="{w}" fill="{cl}">{html.escape(str(s))}</text>'
    if d['cins']=='pasta':
        V=S[0][1]; t=sum(V); an=-math.pi/2; cx,cy,r=125,130,112
        for i,v in enumerate(V):
            e=an+2*math.pi*v/t; l=int(e-an>math.pi)
            o+=f'<path d="M{cx},{cy} L{cx+r*math.cos(an):.2f},{cy+r*math.sin(an):.2f} A{r},{r} 0 {l} 1 {cx+r*math.cos(e):.2f},{cy+r*math.sin(e):.2f} Z" fill="{PAL[i%6]}" stroke="#fff" stroke-width="2"/>'
            m=(an+e)/2; o+=T(cx+r*.64*math.cos(m),cy+r*.64*math.sin(m)+5,f(v),z=15,w=700,cl='#fff'); an=e
            y=60+i*30; o+=f'<rect x="258" y="{y-12}" width="15" height="15" fill="{PAL[i%6]}"/>'+T(280,y+1,E[i],'start',14)
    elif d['cins']=='yatay':
        V=S[0][1]; m=max(V); h=(H-20)/len(V); L=min(180,24+max(len(x) for x in E)*7.6)
        for i,v in enumerate(V):
            y=10+i*h; o+=f'<rect x="{L}" y="{y+h*.18:.1f}" width="{(W-L-52)*v/m:.1f}" height="{h*.64:.1f}" fill="{PAL[i%6]}"/>'+sar(E[i],L-12,L-7,y+h/2+5,T)+T(L+(W-L-52)*v/m+6,y+h/2+5,f(v),'start',14,700)
        o+=f'<line x1="{L}" y1="8" x2="{L}" y2="{H-10}" stroke="#444"/>'
    else:
        L,B,U=44,H-52,30; m=max(max(v) for _,v in S); g=10**math.floor(math.log10(m)); ad=next(k*g/2 for k in (1,2,4,5,10) if m/(k*g/2)<=5); tp=ad*math.ceil(m/ad); Y=lambda v:B-(B-U)*v/tp; w=(W-L-8)/len(E)
        k=0
        while k<=tp+1e-9: o+=f'<line x1="{L}" y1="{Y(k):.1f}" x2="{W-8}" y2="{Y(k):.1f}" stroke="#d5dadf"/>'+T(L-6,Y(k)+5,fmt(round(k,2)).removesuffix(',0'),'end',12); k+=ad
        for i,e in enumerate(E):
            ws=str(e).split(' '); n=[''] 
            for x in ws:
                if len(n[-1])+1+len(x)>w/7.2 and n[-1]: n.append('')
                n[-1]=(n[-1]+' '+x).strip()
            for j,x in enumerate(n[:3]): o+=T(L+w*(i+.5),B+17+j*14,x,z=13)
        for s,(nm,V) in enumerate(S):
            cl=PAL[s%6]
            if d['cins']=='cizgi':
                pt=[(L+w*(i+.5),Y(v)) for i,v in enumerate(V)]; o+='<polyline fill="none" stroke="%s" stroke-width="3" %s points="%s"/>'%(cl,'stroke-dasharray="7 4"' if s else '',' '.join(f'{x:.1f},{y:.1f}' for x,y in pt))
                for i,((x,y),v) in enumerate(zip(pt,V)): ust=s==[u[1][i] for u in S].index(max(u[1][i] for u in S)) if len(S)>1 else not (0<i<len(V)-1 and V[i-1]>v<V[i+1]); yan=not ust and y+23>B; o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{cl}"/>'+T(x-17 if yan else x,y+5 if yan else y-10 if ust else y+21,f(v),z=13,w=700,cl=cl)
            else:
                bw=w*.72/len(S)
                for i,v in enumerate(V): x=L+w*(i+.14)+s*bw; q=PAL[i%6] if len(S)==1 and d.get('renkli') else cl; o+=f'<rect x="{x:.1f}" y="{Y(v):.1f}" width="{bw-2:.1f}" height="{B-Y(v):.1f}" fill="{q}"/>'+T(x+bw/2,Y(v)-5,f(v),z=13,w=700)
        o+=f'<line x1="{L}" y1="{B}" x2="{W-8}" y2="{B}" stroke="#444"/>'+T(4,14,d.get('eksen',''),'start',13,600,'#444')
        if len(S)>1:
            x=W-8
            for s in range(len(S)-1,-1,-1): x-=len(S[s][0])*7.4+4; o+=T(x,14,S[s][0],'start',13); x-=17; o+=f'<rect x="{x:.0f}" y="3" width="13" height="13" fill="{PAL[s]}"/>'; x-=10
    return (f'<h2 style="text-align:center;font-size:17px;margin-bottom:6px">{d["baslik"]}</h2>' if d.get('baslik') else '')+f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter">{o}</svg>'
CSS='''*{box-sizing:border-box}body{margin:0;background:#fff}#b{width:460px;padding:10px;font:16px/1.38 Inter,Carlito;color:#1d2126;background:#fff}h2{margin:0 0 4px;font-size:19px;line-height:1.2}p{margin:0 0 6px}p:last-child{margin-bottom:0}.gir p{text-indent:18px}.k{font-size:13px;color:#555}.rz{display:inline-block;flex:none;min-width:27px;height:27px;border:2px solid;border-radius:14px;background:#fff;text-align:center;line-height:23px;font-weight:700;font-size:15px;padding:0 4px}.n{width:10px;height:10px;border-radius:5px;background:#9aa4ae}table{border-collapse:collapse;width:100%;font-size:15px}td,th{border:1px solid #9aa4ae;padding:5px 7px;text-align:center}'''
JS="""const {chromium}=require('playwright'),fs=require('fs');(async()=>{const L=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();const pg=await b.newPage({viewport:{width:460,height:400},deviceScaleFactor:2.5});
for(const [p,h] of L){await pg.setContent(h);await pg.locator('#b').screenshot({path:p});if(await pg.evaluate("document.querySelector('#b').scrollWidth>462"))console.log(p+': taşma')}await b.close()})()"""
def ciz(belgeler,cik):
    cik=os.path.abspath(cik); os.makedirs(cik,exist_ok=True); hata=[]; L=[]
    for kod,d in belgeler.items():
        try:
            rk=d.get('renk') or list(R)[int(hashlib.md5(kod.encode()).hexdigest(),16)%7]; c,a=R[rk]
            L.append([f'{cik}/{kod}.png',f'<style>{CSS}</style><div id="b">{globals()["t_"+d["tur"]](d,c,a)}</div>'])
        except Exception as e: hata.append(f'{kod}: {type(e).__name__} {str(e)[:150]}')
    with tempfile.TemporaryDirectory() as t:
        open(t+'/l.json','w').write(json.dumps(L)); open(t+'/c.js','w').write(JS)
        r=subprocess.run(['node',t+'/c.js',t+'/l.json'],capture_output=True,text=True); hata+=r.stdout.split('\n')[:-1]+([r.stderr[-500:]] if r.returncode else [])
    return hata
if __name__=='__main__':
    for h in ciz(json.load(open(sys.argv[1])),sys.argv[2]) or ['tamam']: print(h)
