"""Kör çözüm: baştan yazılan soruları cevabı göstermeden çözdürür.
python3 kor.py hazirla <iş klasörü> <ders/n_sinif/kod>…   → soru.txt + temas sayfaları (cevap yok)
python3 kor.py karsilastir <iş klasörü>                   → bütün cevaplar yazıldıktan sonra anahtarla karşılaştırır"""
import json,os,re,sys,unicodedata
from PIL import Image,ImageDraw,ImageFont
B=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'));kip,K=sys.argv[1:3]
sade=lambda s:re.sub(r'\s+',' ',re.sub(r'<br\s*/?>',' / ',re.sub(r'<(?!br)[^>]+>','',s or ''))).strip()
def sorular(yol):
    kod=yol.strip('/').split('/')[-1]
    for t in('test','OYSS'):
        f=f'{B}/{yol}/{t}/sorular.json'
        if not os.path.exists(f): continue
        for q in json.load(open(f,encoding='utf-8'))['sorular']:
            if q.get('duzeltme')=='yenile': yield f"{kod}_{'T' if t=='test' else 'O'}{q['no']:02d}",kod,t,f,q
if kip=='hazirla':
    os.makedirs(K,exist_ok=True);Y=sys.argv[3:];json.dump(Y,open(K+'/kapsam.json','w'));res=[];sat=[];n=0;ist={}
    for y in Y:
        for i,kod,t,f,q in sorular(y):
            n+=1;g='görselsiz'
            if q.get('gorsel'):
                p=os.path.normpath(os.path.join(os.path.dirname(f),q['gorsel']));res.append((i,p));g=f'sayfa_{(len(res)-1)//6+1:02d}.jpg içinde "{i}"'
            elif q.get('gorsel_cizilecek'): g='(görsel tarifi) '+sade(q['gorsel_cizilecek'])
            elif q.get('gorsel_bekleyen'):
                if kod not in ist:
                    p=f'{B}/_gorsel_istem/{kod}.json';ist[kod]={x['kod']:x for x in json.load(open(p,encoding='utf-8'))} if os.path.exists(p) else {}
                g='(görsel tarifi) '+ist[kod].get(q['gorsel_bekleyen'],{}).get('istem','?')
            if q.get('gorsel_etiket'): g+=' | ETİKET: '+str(q['gorsel_etiket'])
            tb=' TABLO: '+json.dumps(q['tablo'],ensure_ascii=False) if q.get('tablo') else ''
            s=f"## {i}\nGÖRSEL: {g}{tb}\nSORU: {sade(q['kok'])}"
            s+='\n'+'  '.join(f'{h}) {sade(x)}' for h,x in zip('ABCD',q['secenekler'])) if t=='test' else ''.join(f"\n{p['label']} {sade(p.get('kok') or p.get('soru'))} [{p['puan']} p]" for p in q['parts'])
            sat.append(s)
    open(K+'/soru.txt','w',encoding='utf-8').write('\n\n'.join(sat));W,H=640,500
    fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
    for a in range(0,len(res),6):
        S=Image.new('RGB',(W*3,H*2),'white');d=ImageDraw.Draw(S)
        for j,(i,p) in enumerate(res[a:a+6]):
            x,y=j%3*W,j//3*H;d.text((x+6,y+3),i,fill='red',font=fo);d.rectangle((x,y,x+W-1,y+H-1),outline='#999')
            try: im=Image.open(p).convert('RGBA');z=Image.new('RGBA',im.size,'white');z.alpha_composite(im);im=z.convert('RGB');im.thumbnail((W-12,H-34));S.paste(im,(x+6,y+28))
            except FileNotFoundError: d.text((x+6,y+60),'DOSYA YOK',fill='red',font=fo)
        S.save(f'{K}/sayfa_{a//6+1:02d}.jpg',quality=82)
    print(n,'soru',(len(res)+5)//6,'temas sayfası →',K)
else:
    C=json.load(open(K+'/cevap.json',encoding='utf-8'));Y=json.load(open(K+'/kapsam.json'));S=[z for y in Y for z in sorular(y)]
    e=[i for i,*_ in S if i not in C]
    if e: sys.exit(f'Önce hepsini çöz. Eksik {len(e)}: '+' '.join(e[:20]))
    ay=fark=0
    for i,kod,t,f,q in S:
        c=C[i];nt=c.get('not','')
        if t=='test':
            if c['c']==q['cevap'] and not nt: ay+=1;continue
            if c['c']!=q['cevap']: fark+=1
            print(f"\n## {i} {'FARKLI' if c['c']!=q['cevap'] else 'aynı'} sen={c['c']} anahtar={q['cevap']} | not: {nt}\nçözüm: {sade(q.get('cozum'))[:400]}")
        else: print(f"\n## {i} OYSS | not: {nt}\nsen: {json.dumps(c['c'],ensure_ascii=False)}\nbeklenen: "+' || '.join(p['label']+' '+sade(p.get('beklenen') or p.get('cevap')) for p in q['parts']))
    print(f'\ntest aynı (notsuz) {ay}, farklı {fark}, toplam {len(S)}')
