"""İlkokul denetimi: soru-yazim-motoru §4-7 ölçütlerinin ilkokul uyarlaması (1-2. sınıfta kısa kök kusur değildir)."""
import re,html,collections
def duz(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>|\*\*',' ',str(s or '')))).strip()
def kucuk(s): return duz(s).replace('İ','i').replace('I','ı').lower()
EMIR=re.compile(r'\w+(?:ınız|iniz|unuz|ünüz)\b',re.I)
def soru(q,sinif):
    k=[];s=q.get('secenekler')
    if s:
        c='ABCD'.find(str(q.get('cevap'))[:1]); cel=q.get('celdiriciler') or {}
        g=[kucuk(v) for v in cel.values()]
        if len(s)!=(3 if sinif<4 else 4): k.append('SIK_SAYISI')
        if not 0<=c<len(s): k.append('CEVAP')
        if len({kucuk(x) for x in s})<len(s) and len({duz(x) for x in s})<len(s): k.append('AYNI_SIK')
        if len(g)<len(s)-1 or len(set(g))<len(g) or any(len(x.split())<4 for x in g): k.append('GEREKCE')
        u=[len(duz(x)) for x in s]
        if 0<=c<len(u) and u[c]>25 and u[c]>1.5*max(x for i,x in enumerate(u) if i!=c): k.append('DOGRU_UZUN')
        if any(re.search(r'\bhaklıdır\b|^hiçbiri\.?$|^hepsi\.?$|yanlış yok',kucuk(x)) for x in s): k.append('ZAYIF_SIK')
        if len((q.get('ilke') or q.get('cozum') or '').split())<6: k.append('COZUM_KISA')
        if duz(q['kok']).count('?')>1: k.append('IKI_SORU')
    for p in q.get('parts') or []:
        x=duz(p.get('kok'))
        if not EMIR.search(x): k.append('EMIR_YOK')
        ks=str((p.get('puanlama') or {}).get('kismi') or '')
        if re.search(r'Kısmen doğru ya da eksik cevap|İstenen öğelerin bir kısmını|gerekçesini/açıklamasını',ks) or not ks: k.append('KISMI_GENEL')
    return sorted(set(k))
def tekrar(L,esik=.6):
    S=[]
    for q in L:
        w=re.findall(r'\w+',re.sub(r'\d+','0',' '.join([kucuk(q.get('kok'))]+[kucuk(x) for x in q.get('secenekler') or []]+[kucuk(p.get('kok')) for p in q.get('parts') or []])))
        S.append(set(zip(w,w[1:],w[2:])))
    o={}
    for i in range(len(S)):
        for j in range(i):
            if len(S[i])>5 and S[j] and len(S[i]&S[j])/len(S[i]|S[j])>=esik:
                o[i]=('OYSS ' if L[j].get('parts') else 'test ',L[j]['no']); break
    return o
