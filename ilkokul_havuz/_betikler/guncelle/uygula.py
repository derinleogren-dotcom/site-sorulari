"""Düzeltme yamasını uygular: python3 uygula.py <ders>/<n>_sinif/<kod> yama.json [--dene]
Yama biçimi BRIEF.md'de. Hata varsa hiçbir şey yazmaz."""
import json,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import denet as D
from is_listesi import B,yukle
SIFIR='Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır.'
def nokta(s): s=s.strip(); return s if s[-1:] in '.!?”"' else s+'.'
def say(x):
    m=re.fullmatch(r'(\d{1,3}(?:\.\d{3})+|\d+)(,\d+)?\s*(\D{0,12})',D.duz(x)); return (float(m[1].replace('.','')+(m[2] or '').replace(',','.')),m[3]) if m else None
def main(kz,yf,dene):
    sinif=int(kz.split('/')[1][0]);kod=kz.split('/')[-1];ns=3 if sinif<4 else 4;H=[];Y=json.load(open(yf,encoding='utf-8'));S={}
    for t in ('test','OYSS'): f=f'{B}/{kz}/{t}/sorular.json';o,L=yukle(f);S[t]=(f,o,{q['no']:q for q in L})
    ist=[];n={'onar':0,'yenile':0}
    for y in Y:
        t,no=y['tur'],y['no'];ad=f'{t} {no}'
        if no not in S[t][2]: H.append(ad+': yok');continue
        q=S[t][2][no];kr=y.get('karar')
        if kr not in n: H.append(ad+': karar onar/yenile olmalı');continue
        n[kr]+=1
        for a in ('kok','zorluk','kalip','gorev','kurgu','baglam_alani','uyaran','gorsel_islev'):
            if y.get(a): q[a]=y[a]
        if y.get('ilke'): q['ilke']=q['cozum']=nokta(y['ilke'])
        if t=='test':
            if y.get('dogru') is not None:
                w=y.get('yanlis') or []
                if len(w)!=ns-1 or any(len(z)!=2 for z in w): H.append(ad+f': yanlis {ns-1} adet [şık, gerekçe] olmalı');continue
                hep=[(str(y['dogru']),None)]+[(str(a),g) for a,g in w];v=[say(a) for a,_ in hep]
                if all(v) and len({z[1] for z in v})==1: hep=[z for _,z in sorted(zip([z[0] for z in v],hep),key=lambda z:z[0])]
                elif y.get('sira'): hep=[next(z for z in hep if z[0]==a) for a in y['sira']]
                else:
                    c='ABCD'.index(q['cevap']);d=hep.pop(0);hep.insert(c,d)
                q['secenekler']=[a for a,_ in hep];q['cevap']='ABCD'[[g is None for _,g in hep].index(True)]
                q['celdiriciler']={'ABCD'[i]:nokta(g) for i,(_,g) in enumerate(hep) if g}
            for h,g in (y.get('gerekce') or {}).items(): q['celdiriciler'][h]=nokta(g)
            c=q['cevap'];ds=q['secenekler']['ABCD'.index(c)]
            q['sonuc']=f'Doğru cevap {c}) {nokta(ds)} '+' '.join(f'{h} şıkkı olmaz: {g}' for h,g in sorted(q['celdiriciler'].items()))
            if '<b>' not in q['kok']: H.append(ad+': soru cümlesi <b>…</b> içinde değil')
        elif y.get('parts'):
            P=[]
            for i,p in enumerate(y['parts']):
                m='%d.%d.'%(no,i+1)
                P.append(dict(label='abcd'[i]+')',kok=p['kok'],soru=p['kok'],puan=p['puan'],cevap=nokta(p['beklenen']),olcut=p.get('kismi',''),beklenen=nokta(p['beklenen']),oy_no=m,puanlama=dict(tam=f"{m} TAM PUAN ({p['puan']} PUAN)",tam_cevap=nokta(p['beklenen']),kismi='KISMİ PUAN · '+nokta(p['kismi']),sifir=SIFIR)))
            q['parts']=P;q['puan']=sum(p['puan'] for p in P)
        g=y.get('gorsel')
        if kr=='yenile' and g not in ('koru','yok') and not y.get('gorsel_istem') and not y.get('gorsel_cizilecek'): H.append(ad+': yenile için gorsel koru/yok, gorsel_istem ya da gorsel_cizilecek gerekli')
        if g=='yok': q['gorsel']=None;q['uyaran']='sözel'
        if y.get('gorsel_istem') or y.get('gorsel_cizilecek'):
            gk=f"{kod}_{'T' if t=='test' else 'O'}{no:02d}_y";q['gorsel']=None
            for a in ('gorsel_bekleyen','gorsel_cizilecek'): q.pop(a,None)
            if y.get('gorsel_istem'): q['gorsel_bekleyen']=gk;ist.append(dict(kod=gk,istem=y['gorsel_istem'],etiket=y.get('etiket')))
            else: q['gorsel_cizilecek']=y['gorsel_cizilecek']
            if y.get('etiket'): q['gorsel_etiket']=y['etiket']
        q['surum']=int(q.get('surum') or 1)+1;q['duzeltme']=kr
        if t=='test' and q.get('etiket'): q['etiket']=re.sub(r'· (kolay|orta|zor) ·',f"· {q['zorluk']} ·",q['etiket'])
        k=[x for x in D.soru(q,sinif)]
        if k: H.append(f'{ad}: hâlâ kusurlu {k}')
        w=len(D.duz(q['kok']).split())
        if kr=='yenile' and sinif==1 and w>32: H.append(f'{ad}: kök {w} sözcük, 1. sınıf için uzun')
    print(n,'görsel istemi',len(ist))
    if H: print('YAZILMADI:\n'+'\n'.join(H));sys.exit(1)
    if dene: return
    for f,o,_ in S.values(): open(f,'w',encoding='utf-8').write(json.dumps(o,ensure_ascii=False,indent=1))
    if ist:
        d=B+'/_gorsel_istem';os.makedirs(d,exist_ok=True);p=f'{d}/{kod}.json'
        e={z['kod']:z for z in (json.load(open(p)) if os.path.exists(p) else [])};e.update({z['kod']:z for z in ist})
        json.dump([e[a] for a in sorted(e)],open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
if __name__=='__main__': main(sys.argv[1].strip('/'),sys.argv[2],'--dene' in sys.argv)
