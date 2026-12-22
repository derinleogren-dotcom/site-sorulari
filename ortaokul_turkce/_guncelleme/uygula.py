"""Düzeltme dosyasını sete uygular.  python3 uygula.py <set_klasoru> ... [--kontrol] [--basma]
<set>/duzeltme.json biçimi: BRIEF.md. --kontrol yalnız denetler, yazmaz.
Doğru şıkkın harfini betik seçer (harf dengesi). Görsel istemi bekleyen soru <set>/bekleyen.json'da durur, PNG gelince uygulanır."""
import sys,os,json,re,glob,collections,copy
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
import belge
ZIP=os.environ.get('SAHNE','/home/user/sahneler')   # açılmış Gemini PNG'leri
EK={'A':"A'dır",'B':"B'dir",'C':"C'dir",'D':"D'dir"}
duz=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',str(s or ''))).strip()
def sahne(kod):
    for e in ('png','jpg','jpeg','webp'):
        p=f'{ZIP}/{kod}.{e}'
        if os.path.exists(p): return p
def denetle(q,r):
    h=[]; t=duz(q['kok']); k=r['karar']
    if k=='birak': return h
    if q.get('secenekler'):
        s=[duz(x) for x in q['secenekler']]; c='ABCD'.find(q['cevap'])
        if len(s)!=4 or len(set(s))<4: h.append('4 farklı şık yok')
        y=[len(x) for i,x in enumerate(s) if i!=c]
        if len(s[c])>25 and len(s[c])>1.3*max(y): h.append(f'doğru şık çok uzun ({len(s[c])}/{max(y)})')
        if len(s[c])>25 and len(s[c])*2<min(y): h.append('doğru şık çok kısa')
        if any(re.search(r'^(hepsi|hiçbiri)\.?$|haklıdır',x.lower()) for x in s): h.append('hepsi/hiçbiri şıkkı')
        g=q.get('celdiriciler') or {}
        if len(g)!=3 or any(len(duz(v).split())<5 for v in g.values()): h.append('çeldirici gerekçesi eksik/kısa')
        if len(duz(q.get('ilke','')+' '+q.get('sonuc','')).split())<18: h.append('çözüm kısa')
        if '<b>' not in q['kok']: h.append('kalın kök yok')
    for p in q.get('parts') or []:
        if not p.get('beklenen') or len(duz(p['beklenen']).split())<5: h.append('beklenen cevap kısa')
    if re.search(r'inceleyiniz\.|^Görsel:',t): h.append('kalıp giriş')
    if re.search(r'(tutumu|yolu|izlemesi gereken) hangisidir',t): h.append('ezber/“en uygun tutum” kökü')
    if q.get('gorsel') or r.get('belge') or r.get('istem'):
        if re.search(r'aşağıda|yukarıda',duz(re.sub(r'<b>.*?</b>','',q['kok'],flags=re.S)).lower()): h.append('görsel için “aşağıdaki/yukarıdaki” denmiş (sayfada görsel metnin üstünde basılır; türüyle an: “Mektupta…”)')
    return h
def kur(e,r):
    q=copy.deepcopy(e)
    for a in ('kok','ilke','veri','sonuc','kurgu','baglam_alani','gorsel_islev','mantik','kalip','zorluk','uyaran','secenekler','cevap','celdiriciler','beceri','beklenen','puanlama_anahtari'):
        if a in r: q[a]=r[a]
    if r['karar']=='yenile' and 'veri' not in r and 'veri' in q: q.pop('veri')
    if 'parts' in r:
        q['parts']=[]
        for i,p in enumerate(r['parts']):
            b=p['beklenen']+(f" Kısmi puan: {p['kismi']}" if p.get('kismi') else ' Kısmi puan yoktur.')
            q['parts'].append({'label':'abcd'[i],'kok':p['kok'],'beklenen':b,'puan':p['puan'],'puanlama':{'tam_cevap':p['beklenen'],'kismi':p.get('kismi') or 'Kısmi puan yoktur.','sifir':'Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır.'}})
        q.pop('beklenen',None); q.pop('puanlama_anahtari',None)
    if r['karar']!='birak': q['surum']=2 if e.get('duzeltme') else int(e.get('surum') or 1)+1
    q['duzeltme']=r['karar']; return q
def main(k,kontrol):
    k=os.path.abspath(k); S=json.load(open(f'{k}/sorular.json')); R=json.load(open(f'{k}/duzeltme.json'))['sorular']; by={r['no']:r for r in R}; hata=[]
    if len(by)<len(R): hata.append('aynı no iki kez')
    eksik=[q['no'] for q in S['sorular'] if q['no'] not in by]
    if eksik: hata.append(f'karar verilmemiş: {eksik}')
    yeni=[]; bel={}; ist={}; bekle={}
    for q in S['sorular']:
        r=by.get(q['no'])
        if not r: yeni.append((q,None)); continue
        n=kur(q,r)
        if 'dogru' in r: n['_d']=(r['dogru'],r['yanlis'])
        yeni.append((n,r))
    # harf dağıtımı
    sab=collections.Counter(n.get('cevap') for n,_ in yeni if n.get('secenekler') and '_d' not in n)
    top=sum(1 for n,_ in yeni if n.get('secenekler') or '_d' in n); hed=top/4; dizi=[n.get('cevap') if '_d' not in n else None for n,_ in yeni]
    for i,(n,r) in enumerate(yeni):
        if '_d' not in n: continue
        d,y=n.pop('_d'); y=list(y.items()); kom=[dizi[j] for j in (i-2,i-1,i+1,i+2) if 0<=j<len(dizi)]
        def ceza(h):
            a=[dizi[j] if 0<=j<len(dizi) else 0 for j in range(i-2,i+3)]; a[2]=h
            return (any(a[x]==a[x+1]==a[x+2]==h for x in range(3)),sab[h]-hed,a[1]==h,(int(q['no'])*7+i*3+'ABCD'.index(h))%4)
        h=min('ABCD',key=ceza); dizi[i]=h; sab[h]+=1; ix='ABCD'.index(h); y=[(a,b) for a,b in y]
        L=[a for a,_ in y]; L.insert(ix,d); n['secenekler']=L; n['cevap']=h; n['celdiriciler']={'ABCD'[L.index(a)]:b for a,b in y}
    for n,r in yeni:
        if not r: continue
        if n.get('secenekler') and r['karar']!='birak' and ('sonuc' in r or 'dogru' in r):
            n['sonuc']=re.sub(r"\s*(Doğru cevap|Cevap)[^.]*\b[ABCD]\b[^.]*\.\s*$",'',n.get('sonuc','')).rstrip()+f" Doğru cevap {EK[n['cevap']]}."
        if n.get('kod'): kod=n['kod']
        else: kod=n.get('soru_kodu') or f"{n['no']}"
        if r.get('istem'): ist[kod]=r['istem']
        if r.get('belge') or r.get('istem'):
            b=dict(r.get('belge') or {'tur':'sahne','dosya':'@'}); yol=f'gorseller/{kod}_v2.png'; n['gorsel']=yol
            n['cizim']={'tur':b['tur'],'durum':'cizildi','cizen':'Gemini/ChatGPT + belge.py' if r.get('istem') else 'belge.py'}
            if r.get('istem'):
                a='dosya' if b['tur']=='sahne' else 'sahne'; p=sahne(kod); b[a]=p or '@'
                if not p: bekle[kod]={'no':n['no'],'soru':n,'belge':b}; 
            if kod not in bekle: bel[kod+'_v2']=b
        elif 'gorsel' in r: n['gorsel']=r['gorsel']
        elif r['karar']=='yenile' and n.get('gorsel'): n['gorsel']=None; n['uyaran']='metin'
        if n.get('gorsel') is None and re.search(r'görsel|grafikte|grafiğe göre|tabloya göre|afişte',duz(n['kok']).lower()) and r['karar']!='birak': hata.append(f"S{n['no']}: görselden söz ediyor, görsel yok")
        hata+= [f"S{n['no']}: {x}" for x in denetle(n,r)]
    g=sum(1 for n,_ in yeni if n.get('gorsel')); T='OYSS' not in k
    if g<.6*len(yeni): hata.append(f'görselli {g}/{len(yeni)} (%60 altı)')
    kg=collections.Counter(n.get('kurgu') for n,r in yeni if r and n.get('kurgu'))
    if T and kg and kg.most_common(1)[0][1]>.2*len(yeni)+.01: hata.append(f'kurgu tekrarı {kg.most_common(1)}')
    kk=collections.Counter(re.findall(r'<b>(.*?)</b>',n['kok'],re.S)[-1] for n,_ in yeni if '<b>' in n['kok'])
    hata+=[f'aynı kök x{c}: {a[:60]}' for a,c in kk.items() if c>1 and 'ifadelerinden hangileri' not in a]
    gg=collections.Counter(n.get('gorsel') for n,_ in yeni if n.get('gorsel')); hata+=[f'aynı görsel x{c}: {a}' for a,c in gg.items() if c>1]
    if T:
        c=collections.Counter(n['cevap'] for n,_ in yeni); 
        if max(c.values())-min(c.get(x,0) for x in 'ABCD')>4: hata.append(f'harf dengesi {dict(c)}')
    kar=collections.Counter(r['karar'] for r in R)
    print(('✗ ' if hata else '✓ ')+k.split('_sinif/')[-1],dict(kar),f'görsel {g}/{len(yeni)} istem {len(ist)} bekleyen {len(bekle)} belge {len(bel)}'); [print('   ',x) for x in hata]
    if kontrol: return
    if bel: 
        for x in belge.ciz(bel,f'{k}/gorseller'): print('   çizim:',x)
    esk={q['no']:q for q in S['sorular']}; bek={b['no'] for b in bekle.values()}
    S['sorular']=[esk[n['no']] if n['no'] in bek else n for n,_ in yeni]
    json.dump(S,open(f'{k}/sorular.json','w'),ensure_ascii=False,indent=1)
    os.rename(f'{k}/duzeltme.json',f'{k}/duzeltme_uygulandi.json')
    if bekle: json.dump({'istem':ist,'bekleyen':bekle},open(f'{k}/bekleyen.json','w'),ensure_ascii=False,indent=1)
def sahne_uygula(kok):
    """Gelen PNG'leri bekleyen sorulara uygular, değişen setleri döndürür."""
    deg=[]
    for f in sorted(glob.glob(f'{kok}/**/bekleyen.json',recursive=True)):
        k=os.path.dirname(f); B=json.load(open(f)); S=json.load(open(f'{k}/sorular.json')); bel={}
        for kod in list(B['bekleyen']):
            p=sahne(kod)
            if not p: continue
            b=B['bekleyen'].pop(kod); x=b['belge']; x['dosya' if x['tur']=='sahne' else 'sahne']=p; bel[kod+'_v2']=x
            S['sorular']=[b['soru'] if q['no']==b['no'] else q for q in S['sorular']]
        if not bel: continue
        for x in belge.ciz(bel,f'{k}/gorseller'): print(k,x)
        json.dump(S,open(f'{k}/sorular.json','w'),ensure_ascii=False,indent=1); deg.append(k)
        if B['bekleyen']: json.dump(B,open(f,'w'),ensure_ascii=False,indent=1)
        else: os.remove(f)
    return deg
if __name__=='__main__':
    if sys.argv[1]=='--sahne':
        import bas
        for k in sahne_uygula(sys.argv[2]): print(bas.bas(k),end='')
    else:
        for k in [a for a in sys.argv[1:] if not a.startswith('--')]:
            try: main(k,'--kontrol' in sys.argv)
            except Exception as e: print('HATA',k,type(e).__name__,e)
