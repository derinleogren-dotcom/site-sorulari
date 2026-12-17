#!/usr/bin/env python3
"""Ferrum dizgi motoru: test, deneme, yazılı ya da etkinlik JSON'u -> Ferrum şablonlu HTML ve PDF (A4).

Kullanım:  python3 ferrum_dizgi.py test.json [cikti.pdf]
JSON'da "ogretmen" varsa öğretmen sayfaları ayrı dosyaya basılır: cikti_Ogretmen.pdf
Resim dosyaları JSON ile aynı klasörden okunur ve sayfanın içine gömülür.
Kurallar ve JSON biçimi: Dizgi_Standardi.md. PDF için Google Chrome/Chromium gerekir;
bulunamazsa yalnız HTML yazılır. Sütun taşarsa çıkış kodu 1.
"""
import base64,glob,json,math,mimetypes,os,re,shutil,subprocess,sys,tempfile,time
from urllib.parse import unquote
# ---- moleküller (gerçek iskelet formülleri) ----
H=[(0,-1),(.866,-.5),(.866,.5),(0,1),(-.866,.5),(-.866,-.5)]
AR=[(0,1,1),(1,2,2),(2,3,1),(3,4,2),(4,5,1),(5,0,2)]       # benzen (Kekulé)
IN=[(0,1,1),(1,2,2),(2,3,1),(3,4,2),(4,5,1),(5,0,2)]
# ad: (atom koordinatları, bağlar (i,j,mertebe), {atom: etiket})
M={}
M["Dopamin"]=(H+[(1.732,-1),(2.598,-.5),(3.464,-1),(-1.732,1),(-1.732,-1)],AR+[(1,6,1),(6,7,1),(7,8,1),(4,9,1),(5,10,1)],{8:"NH2",9:"HO",10:"HO"})
M["Adrenalin"]=(H+[(1.732,-1),(2.598,-.5),(3.464,-1),(4.330,-.5),(1.732,-2),(-1.732,1),(-1.732,-1)],AR+[(1,6,1),(6,7,1),(7,8,1),(8,9,1),(6,10,1),(4,11,1),(5,12,1)],{8:"NH",10:"OH",11:"HO",12:"HO"})
M["Aspirin"]=(H+[(0,-2),(-.866,-2.5),(.866,-2.5),(1.732,-1),(2.598,-.5),(2.598,.5),(3.464,-1)],AR+[(0,6,1),(6,7,2),(6,8,1),(1,9,1),(9,10,1),(10,11,2),(10,12,1)],{7:"O",8:"OH",9:"O",11:"O"})
M["Parasetamol"]=(H+[(1.732,-1),(2.598,-.5),(2.598,.5),(3.464,-1),(-1.732,1)],AR+[(1,6,1),(6,7,1),(7,8,2),(7,9,1),(4,10,1)],{6:"NH",8:"O",10:"HO"})
M["Vanilin"]=(H+[(1.732,-1),(2.598,-.5),(-1.732,1),(-1.732,-1),(-1.732,-2)],AR+[(1,6,1),(6,7,2),(4,8,1),(5,9,1),(9,10,1)],{7:"O",8:"HO",9:"O"})
P=[(1.817,-.809),(2.405,0),(1.817,.809)]
M["Serotonin"]=(H+P+[(2.126,-1.76),(3.104,-1.968),(3.413,-2.919),(-1.732,-1)],IN+[(1,6,1),(6,7,2),(7,8,1),(8,2,1),(6,9,1),(9,10,1),(10,11,1),(5,12,1)],{8:"NH",11:"NH2",12:"HO"})
M["Kafein"]=(H+P+[(0,-2),(-1.732,-1),(-1.732,1),(0,2),(2.126,-1.76)],[(0,1,1),(1,2,2),(2,3,1),(3,4,1),(4,5,1),(5,0,1),(1,6,1),(6,7,1),(7,8,2),(8,2,1),(0,9,2),(5,10,1),(4,11,2),(3,12,1),(6,13,1)],{3:"N",5:"N",6:"N",8:"N",9:"O",11:"O"})
M["Mentol"]=(H+[(0,-2),(1.732,-1),(2.598,-.5),(1.732,-2),(-1.732,1)],[(i,(i+1)%6,1) for i in range(6)]+[(0,6,1),(1,7,1),(7,8,1),(7,9,1),(4,10,1)],{6:"OH"})
def ciz(ad,cx,cy,b=3.1,etiket=True,c1="#d08a84",c2="#b71f18"):
    A,B,L=M[ad]; xs=[a[0] for a in A];ys=[a[1] for a in A]
    ox=cx-b*(min(xs)+max(xs))/2; oy=cy-b*(min(ys)+max(ys))/2
    X=lambda i:(ox+b*A[i][0],oy+b*A[i][1])
    o=""
    halka=[(range(6))]+([(1,6,7,8,2)] if len(A)>8 and A[6]==P[0] else [])
    for i,j,m in B:
        (x1,y1),(x2,y2)=X(i),X(j); o+=f'<path d="M{x1:.2f} {y1:.2f}L{x2:.2f} {y2:.2f}"/>'
        if m==2:
            nx,ny=-(y2-y1)/b,(x2-x1)/b; mx,my=(x1+x2)/2,(y1+y2)/2; k=.5
            r=next((r for r in halka if i in r and j in r),None)
            if r:
                gx=sum(X(q)[0] for q in r)/len(r); gy=sum(X(q)[1] for q in r)/len(r)
                if (gx-mx)*nx+(gy-my)*ny<0: nx,ny=-nx,-ny
            f=.16
            o+=f'<path d="M{x1+(x2-x1)*f+nx*k:.2f} {y1+(y2-y1)*f+ny*k:.2f}L{x2-(x2-x1)*f+nx*k:.2f} {y2-(y2-y1)*f+ny*k:.2f}"/>'
    o=f'<g stroke="{c1}" stroke-width=".32" stroke-linecap="round" fill="none">{o}</g>'
    for i,s in L.items():
        x,y=X(i)
        if s=="NH":
            ky=[X(j if q==i else q)[1] for q,j,_ in B if i in (q,j)]; d=1.95 if sum(ky)/len(ky)<y else -1.75
            o+=f'<rect x="{x-.85:.2f}" y="{y-1.05:.2f}" width="1.7" height="2.1" rx=".8" fill="#fff"/><g font-size="2.05" font-weight="bold" fill="{c2}" text-anchor="middle"><text x="{x:.2f}" y="{y+.72:.2f}">N</text><text x="{x:.2f}" y="{y+.72+d:.2f}">H</text></g>'
            continue
        ters=s.startswith("H"); w=1.5*len(s.replace("2",""))
        anc,tx=("end",x+.75) if ters else ("start",x-.75)
        rx=x-(w-.75)-.1 if ters else x-.85
        o+=f'<rect x="{rx:.2f}" y="{y-1.1:.2f}" width="{w+.2:.2f}" height="2.2" rx=".9" fill="#fff"/>'
        t=s.replace("2",'<tspan font-size="1.4" dy=".5">2</tspan>')
        o+=f'<text x="{tx:.2f}" y="{y+.72:.2f}" text-anchor="{anc}" font-size="2.05" font-weight="bold" fill="{c2}">{t}</text>'
    if etiket:
        o+=f'<text x="{cx}" y="{oy+b*max(ys)+(4.2 if any(v=="NH" and A[q][1]>.5 for q,v in L.items()) else 3.1):.2f}" text-anchor="middle" font-size="1.9" font-style="italic" fill="#b98f8b">{ad}</text>'
    return o

# ---- tipografi ----
Vw="aeıioöuüAEIİOÖUÜâ"
def hece(m):
    w=m.group(0)
    if len(w)<7: return w
    k=[0]+[i for i in range(1,len(w)-1) if (w[i] not in Vw and w[i+1] in Vw) or (w[i] in Vw and w[i-1] in Vw)]
    k=[i for i in k if 3<=i<=len(w)-4]
    return "".join(("\u00ad" if i in k else "")+c for i,c in enumerate(w))
def tirnak(P):
    """Çift tırnak paragraf içinde sırayla açılır, kapanır; arada <b> ya da <sub> olsa da."""
    B=[[]]; svg=False
    for i,p in enumerate(P):
        if p.startswith("<"):
            svg=p.startswith("<svg") or svg and p!="</svg>"
            if re.match(r"</?(?:p|div|li|ul|ol|t[dhr]|table|h\d|section|svg)\b",p): B.append([])
        elif not svg: B[-1].append(i)
    for b in B:
        n=sum(P[i].count('"') for i in b); k=iter("“”"*n)
        if n%2==0:
            for i in b: P[i]=re.sub('"',lambda m:next(k),P[i])
    return P
def tip(h):
    """Tipografi: kesme, tırnak, birim boşluğu, heceleme (etiket ve svg dışı)."""
    out=[];ins=False;th=False
    for p in tirnak(re.split(r'(<[^>]+>)',h)):
        if p.startswith("<"):
            if p.startswith("<svg"):ins=True
            if p=="</svg>":ins=False
            th=bool(re.match(r"<th\b",p)); out.append(p);continue
        if not ins:
            p=p.replace("'","’"); p=re.sub(r'"([^"]*)"',r'“\1”',p)
            if th: p=re.sub(r"(?<=\w{4})/(?=\w{4})","/\u200b",p)      # başlık kelimesi yalnız bölü çizgisinden bölünür
            p=re.sub(r'(\d) (°C|atm|bar|kPa|mmHg|cm³|dm³|m³|mL|L|M|mol|mmol|g|kg|mg|K|m|cm|mm|nm|pm|s|dk|J|kJ|V|A|akb|ppm|kat)\b','\\1\u00a0\\2',p)
            p=re.sub(r'\b(K|L|M|X|Y) (kab|gaz)','\\1\u00a0\\2',p)
            p=re.sub(r'[A-Za-zÇĞİÖŞÜçğıöşüâ]+',hece,p)
            p=re.sub(r'\S+\s*$',lambda m:m.group(0).replace('\u00ad',''),p)
        out.append(p)
    return "".join(out)

# ---- sayfa süsleri: kenar, kapsül, erlenmayer, alt bilgi ----
WEB="www.ferrumone.com"; URL="https://www.ferrumone.com"
QR="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAUQAAAFECAYAAABf6kfGAAAAAXNSR0IArs4c6QAAADhlWElmTU0AKgAAAAgAAYdpAAQAAAABAAAAGgAAAAAAAqACAAQAAAABAAABRKADAAQAAAABAAABRAAAAADHH4TBAAAOhklEQVR4Ae3dwY5jyQ0EwG1j//+XxwO4bwIaSOuxq5gKH2dpigxqEroU5uvP3//9438ECBAg8M9/GBAgQIDA/wQEom8CAQIEvgUEoq8CAQIEvgUEoq8CAQIEvgUEoq8CAQIEvgUEoq8CAQIEvgUEoq8CAQIEvgUEoq8CAQIEvgUEoq8CAQIEvgUEoq8CAQIEvgUEoq8CAQIEvgX+TSW+vr7S/4v6HwTSp+TT/uk8P6x25D+lPrftm85/BHnRh6b39Qtx0XGNSoDArIBAnPXVnQCBRQICcdGxjEqAwKyAQJz11Z0AgUUCAnHRsYxKgMCsgECc9dWdAIFFAgJx0bGMSoDArIBAnPXVnQCBRQICcdGxjEqAwKyAQJz11Z0AgUUCAnHRsYxKgMCsQPyWOR0nfUuY9r+t3lvUny8y7TP9fUvnn55nuv/P1/z9/5r6pxP6hZiKqSdAoFZAINae1mIECKQCAjEVU0+AQK2AQKw9rcUIEEgFBGIqpp4AgVoBgVh7WosRIJAKCMRUTD0BArUCArH2tBYjQCAVEIipmHoCBGoFBGLtaS1GgEAqIBBTMfUECNQKjL9lTuWm3yqm82x/K5rOn/qn/VP/tD6dP+1/277p/NM+6Ty3efqFmF5QPQECtQICsfa0FiNAIBUQiKmYegIEagUEYu1pLUaAQCogEFMx9QQI1AoIxNrTWowAgVRAIKZi6gkQqBUQiLWntRgBAqmAQEzF1BMgUCsgEGtPazECBFIBgZiKqSdAoFbgurfMtdIPLXbb28/0bWw6/3T/h86iTYmAX4glh7QGAQLvCwjE9w11IECgREAglhzSGgQIvC8gEN831IEAgRIBgVhySGsQIPC+gEB831AHAgRKBARiySGtQYDA+wIC8X1DHQgQKBEQiCWHtAYBAu8LCMT3DXUgQKBEQCCWHNIaBAi8L+At8/uGv9rB296fuad9pvv/vJ3/Oi3gF+K0sP4ECKwREIhrTmVQAgSmBQTitLD+BAisERCIa05lUAIEpgUE4rSw/gQIrBEQiGtOZVACBKYFBOK0sP4ECKwREIhrTmVQAgSmBQTitLD+BAisERCIa05lUAIEpgUE4rSw/gQIrBG47i1z+u/2rpF+aNDUJ317+9CY2lwqkH5/Ll1jbCy/EMdoNSZAYJuAQNx2MfMSIDAmIBDHaDUmQGCbgEDcdjHzEiAwJiAQx2g1JkBgm4BA3HYx8xIgMCYgEMdoNSZAYJuAQNx2MfMSIDAmIBDHaDUmQGCbgEDcdjHzEiAwJiAQx2g1JkBgm8D4W2ZvaZ/9SqSe6dvVT+v/7HV+v1t6r9+fcNcn+oW4616mJUBgUEAgDuJqTYDALgGBuOtepiVAYFBAIA7iak2AwC4BgbjrXqYlQGBQQCAO4mpNgMAuAYG4616mJUBgUEAgDuJqTYDALgGBuOtepiVAYFBAIA7iak2AwC4BgbjrXqYlQGBQ4OvvW9c/g/21PiyQvnWd/jqk86R86fzpPGn/dH71ZwX8Qjzr79MJELhIQCBedAyjECBwVkAgnvX36QQIXCQgEC86hlEIEDgrIBDP+vt0AgQuEhCIFx3DKAQInBUQiGf9fToBAhcJCMSLjmEUAgTOCgjEs/4+nQCBiwQE4kXHMAoBAmcFBOJZf59OgMBFAvG/y3zb2890novsf2WU9O1t6pn2T5dO+6fzp/Ok9ek86b63zZPum86f1qeefiGmwuoJEKgVEIi1p7UYAQKpgEBMxdQTIFArIBBrT2sxAgRSAYGYiqknQKBWQCDWntZiBAikAgIxFVNPgECtgECsPa3FCBBIBQRiKqaeAIFaAYFYe1qLESCQCgjEVEw9AQK1AvFb5mmJ9C1k+lZxev60f7rvdP/U87b5U5/t9Z/mn34/0/v6hZiKqSdAoFZAINae1mIECKQCAjEVU0+AQK2AQKw9rcUIEEgFBGIqpp4AgVoBgVh7WosRIJAKCMRUTD0BArUCArH2tBYjQCAVEIipmHoCBGoFBGLtaS1GgEAqIBBTMfUECNQKXPeWOX2rOP2Wc/ry0/tu75/6T+9rnp8FUv+fu73+1/TvezqPX4iv5v6EAIEPFRCIH3p4axMg8CogEF9N/AkBAh8qIBA/9PDWJkDgVUAgvpr4EwIEPlRAIH7o4a1NgMCrgEB8NfEnBAh8qIBA/NDDW5sAgVcBgfhq4k8IEPhQAYH4oYe3NgECrwIC8dXEnxAg8KEC8Vvm9G1g6pq+VUz7T9enPtP7TvdPPVOftP90feqZ7pvWp/Pc5jM9T9rfL8RUTD0BArUCArH2tBYjQCAVEIipmHoCBGoFBGLtaS1GgEAqIBBTMfUECNQKCMTa01qMAIFUQCCmYuoJEKgVEIi1p7UYAQKpgEBMxdQTIFArIBBrT2sxAgRSAYGYiqknQKBWIH7LnEpMv7VM336m86f10/um86Q+0/On/dP5U5+0fnqe23ym9039U5+0v1+IqZh6AgRqBQRi7WktRoBAKiAQUzH1BAjUCgjE2tNajACBVEAgpmLqCRCoFRCItae1GAECqYBATMXUEyBQKyAQa09rMQIEUgGBmIqpJ0CgVkAg1p7WYgQIpAICMRVTT4BArcDX37eKf5Lt0reEYftklP+rNp0//ZDpfafnt28q8Gz9bd+fT5vHL8Rnv8+6ESCwWEAgLj6e0QkQeFZAID7rqRsBAosFBOLi4xmdAIFnBQTis566ESCwWEAgLj6e0QkQeFZAID7rqRsBAosFBOLi4xmdAIFnBQTis566ESCwWEAgLj6e0QkQeFZAID7rqRsBAosFxt8yT9ukby1vewuc+qT7pv3T+u2e6b6p/7TPbfOkntP1qY9fiNMX0Z8AgTUCAnHNqQxKgMC0gECcFtafAIE1AgJxzakMSoDAtIBAnBbWnwCBNQICcc2pDEqAwLSAQJwW1p8AgTUCAnHNqQxKgMC0gECcFtafAIE1AgJxzakMSoDAtIBAnBbWnwCBNQL/Tk+aviWcnme6f7rv9FvXdN/peVKfdP7t9alPeq/p/qn/bfP4hZheUD0BArUCArH2tBYjQCAVEIipmHoCBGoFBGLtaS1GgEAqIBBTMfUECNQKCMTa01qMAIFUQCCmYuoJEKgVEIi1p7UYAQKpgEBMxdQTIFArIBBrT2sxAgRSAYGYiqknQKBWYPzfZU7fKt4mnb4VvW3+1D/dd7r/bZ6fNs9t903nSe/lF2Iqpp4AgVoBgVh7WosRIJAKCMRUTD0BArUCArH2tBYjQCAVEIipmHoCBGoFBGLtaS1GgEAqIBBTMfUECNQKCMTa01qMAIFUQCCmYuoJEKgVEIi1p7UYAQKpgEBMxdQTIFArEP+7zNNvCW+Tvm3f9K1xWp/um/afvm86fzpPuu/0PNPzp/231/uFuP2C5idA4DEBgfgYpUYECGwXEIjbL2h+AgQeExCIj1FqRIDAdgGBuP2C5idA4DEBgfgYpUYECGwXEIjbL2h+AgQeExCIj1FqRIDAdgGBuP2C5idA4DEBgfgYpUYECGwXEIjbL2h+AgQeE4jfMqdvOR+btLTRp711vW3f275W6d+v2zyn55n28Qvxtr8R5iFA4JiAQDxG74MJELhNQCDedhHzECBwTEAgHqP3wQQI3CYgEG+7iHkIEDgmIBCP0ftgAgRuExCIt13EPAQIHBMQiMfofTABArcJCMTbLmIeAgSOCQjEY/Q+mACB2wQE4m0XMQ8BAscE4rfM6aTTbxvTeabr07eW0/Ok/un8af9033SetP9t9dOet+172339QrztG2IeAgSOCQjEY/Q+mACB2wQE4m0XMQ8BAscEBOIxeh9MgMBtAgLxtouYhwCBYwIC8Ri9DyZA4DYBgXjbRcxDgMAxAYF4jN4HEyBwm4BAvO0i5iFA4JiAQDxG74MJELhNQCDedhHzECBwTGD8LXO62W1vG7e/LU09033T/un34bZ50vmnfdJ5bqtP7zs9v1+I08L6EyCwRkAgrjmVQQkQmBYQiNPC+hMgsEZAIK45lUEJEJgWEIjTwvoTILBGQCCuOZVBCRCYFhCI08L6EyCwRkAgrjmVQQkQmBYQiNPC+hMgsEZAIK45lUEJEJgWEIjTwvoTILBG4Lq3zGvkSgedfnt729vV2+ZJ/W+bP/1rke6b9k99/EJMhdUTIFArIBBrT2sxAgRSAYGYiqknQKBWQCDWntZiBAikAgIxFVNPgECtgECsPa3FCBBIBQRiKqaeAIFaAYFYe1qLESCQCgjEVEw9AQK1AgKx9rQWI0AgFRCIqZh6AgRqBbxlXnba9G1mut7029Lt80zP/2n3TT2n6/1CnBbWnwCBNQICcc2pDEqAwLSAQJwW1p8AgTUCAnHNqQxKgMC0gECcFtafAIE1AgJxzakMSoDAtIBAnBbWnwCBNQICcc2pDEqAwLSAQJwW1p8AgTUCAnHNqQxKgMC0gECcFtafAIE1Ate9ZZ5+y7nmMocGvc0/nee2t9jp/OnZp/dN55+eJ/VJ6/1CTMXUEyBQKyAQa09rMQIEUgGBmIqpJ0CgVkAg1p7WYgQIpAICMRVTT4BArYBArD2txQgQSAUEYiqmngCBWgGBWHtaixEgkAoIxFRMPQECtQICsfa0FiNAIBUQiKmYegIEagXG3zJvf9t42+VTz+m3qLf1T+dJ75v6p/3T+dP6dJ5039vmSff1CzEVU0+AQK2AQKw9rcUIEEgFBGIqpp4AgVoBgVh7WosRIJAKCMRUTD0BArUCArH2tBYjQCAVEIipmHoCBGoFBGLtaS1GgEAqIBBTMfUECNQKCMTa01qMAIFUQCCmYuoJEKgV+Pr79vBP7XYWI0CAQCDgF2KApZQAgW4Bgdh9X9sRIBAICMQASykBAt0CArH7vrYjQCAQEIgBllICBLoFBGL3fW1HgEAgIBADLKUECHQLCMTu+9qOAIFAQCAGWEoJEOgWEIjd97UdAQKBgEAMsJQSINAt8F/EsXantH6UoAAAAABJRU5ErkJggg=="
DEFS='<svg width="0" height="0" style="position:absolute"><defs>\n<radialGradient id="top" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#9ad8f2"/><stop offset=".5" stop-color="#1f8fc4"/><stop offset="1" stop-color="#0b5a86"/></radialGradient>\n<linearGradient id="cam"><stop offset="0" stop-color="#b9dcea"/><stop offset=".18" stop-color="#f3fafd"/><stop offset=".8" stop-color="#e6f4f9"/><stop offset="1" stop-color="#a9d0e0"/></linearGradient>\n<linearGradient id="met"><stop offset="0" stop-color="#6f7478"/><stop offset=".35" stop-color="#d5d8da"/><stop offset="1" stop-color="#5d6165"/></linearGradient>\n<linearGradient id="su" x2="0" y2="1"><stop offset="0" stop-color="#cdebf7"/><stop offset="1" stop-color="#8fcbe6"/></linearGradient>\n<linearGradient id="den" x2="0" y2="1"><stop offset="0" stop-color="#bfe6f5"/><stop offset="1" stop-color="#3f9cc9"/></linearGradient>\n</defs></svg>'
TUR=dict(TTür1="Öğrenme Testi",TTür2="Beceri Testi",TTür3="Bölüm Testi",TTür4="Sarmal Test",TTür5="Üst Düzey Test",
         DTür1="Konu Denemesi",DTür2="Gelişim İzleme Sınavı",DTür3="Yazılıya Hazırlık",DTür4="Deneme Sınavı",
         ESınıf1="Keşif Etkinliği",ESınıf2="Yapılandırma Etkinliği",ESınıf3="Pekiştirme Etkinliği",ESınıf4="Deney Etkinliği",
         ESınıf5="Karar Etkinliği",ESınıf5a="Karar Etkinliği",ESınıf5b="Performans Görevi",ESınıf6="Bütünleştirme Etkinliği")
cz='<div class="cz"><i></i><span>Ferrum Yayınları</span><i></i></div>'
cols=lambda a,b:f'<div class="gv"><div class="col">{"".join(a)}</div>{cz}<div class="col">{"".join(b)}</div></div>'
def mini(qs,sinif="mini",en=99):
    """Cevap anahtarı tablosu; en: bir satıra sığan soru sayısı."""
    s=lambda p:"<tr>"+"".join(f"<td>{n}</td>" for n,_ in p)+"</tr><tr>"+"".join(f"<td>{c}</td>" for _,c in p)+"</tr>"
    return f'<table class="{sinif}">'+"".join(s(qs[i:i+en]) for i in range(0,len(qs),en))+"</table>"
def altanahtar(qs):
    """Alt bilgideki anahtar: 10 soruya kadar tek satır, 12'ye kadar dar, 24'e kadar iki satır."""
    n=len(qs); return mini(qs) if n<=10 else mini(qs,"mini dar") if n<=12 else mini(qs,"mini cok",(n+1)//2)
UST=[["Kafein","Serotonin"],["Serotonin","Adrenalin"],["Aspirin","Kafein"],["Adrenalin","Aspirin"]]
SOLUK=["Dopamin","Vanilin","Mentol","Parasetamol","Kafein","Serotonin","Aspirin"]
ALT=[("Dopamin","Vanilin"),("Parasetamol","Mentol")]
def kenar(n,k,bosluk=999):
    """Üst ve alt banda molekül formülleri; tek sayfada sağa, çift sayfada sola."""
    xs=(160,190) if n%2 else (22,53)
    xs=[x for x in xs if (x if n%2 else 210-x)-22>bosluk]
    u="".join(ciz(a,x,11) for a,x in zip(UST[(n-1)%len(UST)],xs))
    sk=lambda q,x,y:ciz(SOLUK[(q+n)%7],x,y,3.4,False,"#f3dfdc","#ebc7c3")
    u="".join(sk(q,x,2) for q,x in enumerate(range(8,212,29)) if min([abs(x-v) for v in xs]+[99])>19)+u
    a,b=ALT[n%2]
    l=ciz(a,90,8.500,2.5)+("" if k else ciz(b,126,8.500,2.5))
    l="".join(sk(q+3,x,18.500) for q,x in enumerate((6,36,66,154)))+l
    sv=lambda c,h,o:f'<svg class="ptk {c}" style="height:{h}mm" viewBox="0 0 210 {h}" font-family="Arial">{o}</svg>'
    return sv("u",26,u)+sv("a",19,l)
def top(i,x,y,q): return f'<circle cx="{x}" cy="{y}" r="{q}" fill="url(#kt{i})"/>'
HARF={c:w for w,l in ((.28," ,./Iİıijl’"),(.33,"-f()t:"),(.39,"r"),(.72,"ABCDHKNRUÇÜ"),(.78,"GOQĞÖw"),(.89,"mMW")) for c in l}
def kapsul_en(a,b):
    """Kapsülün iki yarısının eni (mm) ve başlığın küçülme oranı; başlık topçuklara değmez."""
    m=min(1,38/len(b)); return 19.5+2.65*len(a),max(24+2.45*len(b)*m,21.8+4.8*m*sum(HARF.get(c,.6) for c in b)),m
def kapsul(a,b,i):
    """Cam demir (Fe) kapsülü; ölçüler mm."""
    w1,w2,m=kapsul_en(a,b); W=w1+w2
    return f'''<svg class="fek" style="width:{W+1:.1f}mm;height:14mm" viewBox="-.5 -.5 {W+1:.1f} 14" font-family="Arial"><defs>
<linearGradient id="kk{i}" x2="0" y2="1"><stop offset="0" stop-color="#e8645a"/><stop offset=".3" stop-color="#cf3229"/><stop offset="1" stop-color="#930f0a"/></linearGradient>
<linearGradient id="kc{i}" x2="0" y2="1"><stop offset="0" stop-color="#fbe3dd"/><stop offset=".35" stop-color="#fffaf8"/><stop offset=".75" stop-color="#fdece7"/><stop offset="1" stop-color="#f3c4ba"/></linearGradient>
<radialGradient id="kt{i}" cx=".42" cy=".35" r=".7"><stop offset="0" stop-color="#ffe9d6"/><stop offset=".28" stop-color="#f58a4c"/><stop offset=".7" stop-color="#e2431f"/><stop offset="1" stop-color="#b92a12"/></radialGradient></defs>
<path d="M{w1-1.5:.1f} 0 H{W-6.5:.1f} A6.5 6.5 0 0 1 {W-6.5:.1f} 13 H{w1-1.5:.1f} Q{w1-2.4:.1f} 6.5 {w1-1.5:.1f} 0z" fill="url(#kc{i})" stroke="#cf6a5f" stroke-width=".35"/>
<path d="M6.500 .6 H{w1-1.3:.1f} Q{w1+.5:.1f} 6.5 {w1-1.3:.1f} 12.400 H6.500 A5.900 5.900 0 0 1 6.500 .6z" fill="url(#kk{i})" stroke="#8f130e" stroke-width=".3"/>
<path d="M{w1-1.2:.1f} .3 Q{w1+.8:.1f} 6.5 {w1-1.2:.1f} 12.700" fill="none" stroke="#fff" stroke-width=".45" opacity=".8"/>
{top(i,7.6,6.5,4.9)}{top(i,13.2,3.3,1)}{top(i,13.3,9.8,.7)}<text x="7.6" y="8.500" text-anchor="middle" font-size="5.600" font-weight="bold" fill="#fff">Fe</text>
{top(i,W-14.500,4.4,1.5)}{top(i,W-10,8.600,2.5)}{top(i,W-8,5.6,.8)}{top(i,W-4.400,5.4,1.3)}{top(i,W-15.500,9.4,.8)}{top(i,W-5.200,9.7,.7)}
<rect x="7" y="1.500" width="{w1-11:.1f}" height="1.200" rx=".6" fill="#fff" opacity=".4"/><rect x="{w1+2:.1f}" y="1.200" width="{w2-10:.1f}" height="1.500" rx=".75" fill="#fff" opacity=".85"/><path d="M{w1+4:.1f} 12 H{W-8:.1f}" stroke="#fff" stroke-width=".4" opacity=".8"/>
<text x="15.500" y="8.200" font-size="4.800" font-weight="bold" fill="#fff">{a}</text><text x="{w1+4:.1f}" y="8.200" font-size="{4.8*m:.2f}" font-weight="bold" fill="#b71f18">{b}</text></svg>'''
def erlen(n):
    i=f"er{n}"
    return f'''<svg class="erl" viewBox="0 0 60 66" font-family="Arial"><defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e5534a"/><stop offset="1" stop-color="#9c1610"/></linearGradient></defs>
<path d="M23 5 V22 L4.500 54 Q1.500 62 10 62 H50 Q58.500 62 55.500 54 L37 22 V5z" fill="#fff"/>
<path d="M16.800 34 Q23 30.500 30 34 T43.200 34 L54 53 Q57 60.500 50 60.500 H10 Q3 60.500 6 53z" fill="url(#{i})"/>
<path d="M23 5 V22 L4.500 54 Q1.500 62 10 62 H50 Q58.500 62 55.500 54 L37 22 V5" fill="none" stroke="#b71f18" stroke-width="2.2" stroke-linejoin="round"/>
<rect x="19" y="2" width="22" height="4.500" rx="2.2" fill="#fff" stroke="#b71f18" stroke-width="1.8"/>
<circle cx="28" cy="26" r="1.900" fill="#e5534a"/><circle cx="33" cy="19" r="1.400" fill="#e5534a"/><circle cx="30" cy="12.500" r="1" fill="#e5534a"/><path d="M12 52 L18.500 41" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".55"/>
<text x="30" y="55.500" text-anchor="middle" font-size="{19 if n<100 else 15}" font-weight="bold" fill="#fff">{n}</text></svg>'''
def alt(n,k=""):
    return f'<div class="f"><a href="{URL}" class="url"><b>{WEB}</b>’dan ücretsiz üretilmiştir.</a><span class="no2">{erlen(n)}</span><div class="sagalt">{k}<a class="qr" href="{URL}"><span>Daha fazlası için<br><b>dokun</b> ya da okut</span><img src="{QR}"></a></div></div>'
def ust(n,a,b,t1,t2,k=False):
    y="" if n%2 else " ters"
    W=sum(kapsul_en(a,b)[:2]); son=11+W+2+max(2.3*len(t1),1.8*len(t2))
    return f'{kenar(n,k,son)}<div class="h{y}">{kapsul(a,b,n)}<div class="iki2"><b>{t1}</b><br>{t2}</div></div>'

CSS='@page{size:A4;margin:0}*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}\nbody{margin:0;background:#ddd;font:9pt/1.31 Arial;color:#111}sub,sup{line-height:0;font-size:72%}\n.p{position:relative;width:210mm;height:297mm;margin:0 auto;background:#fff;overflow:hidden;break-after:page;padding:23.5mm 12mm 19mm;display:flex;flex-direction:column}.p:last-child{break-after:auto}\n.nk{position:absolute;left:0;width:210mm;height:15mm}.nk.u{top:4mm}.nk.a{bottom:3mm}\n.ust{position:absolute;top:0;left:0;right:0;height:26mm}.kn{position:absolute;top:7.5mm;font-weight:bold;font-size:11pt;background:#fff;padding:0 2mm;border-radius:1mm}.tek .kn{left:12mm}.cift .kn{right:12mm}\n.sek{position:absolute;top:8.5mm;min-width:43mm;height:10mm;background:#b71f18;display:flex;align-items:center}.tek .sek{right:0;border-radius:1mm 0 0 1mm;padding-left:10mm}.cift .sek{left:0;border-radius:0 1mm 1mm 0;justify-content:flex-end;padding-right:10mm}\n.tek .sek{padding-right:8mm}.sek b{background:#fff;border-radius:1.6mm;font:12pt \'Arial Black\';padding:.5mm 4mm;border:.5mm solid #ffc9a0;white-space:nowrap}\n.alt{position:absolute;bottom:6mm;left:0;right:0;height:9mm;display:flex;align-items:center;gap:3mm}.tek .alt{padding-left:13mm}.cift .alt{flex-direction:row-reverse;padding-right:13mm}\n.alt img{height:8.6mm;mix-blend-mode:multiply}.alt .ad{display:flex;gap:1mm;align-items:center;font:bold 9pt \'Arial Narrow\'}.alt .ad i{font-style:normal;background:#b71f18;color:#fff;border-radius:.8mm;padding:.2mm 1mm}\n.sn{background:#b71f18;color:#fff;width:17mm;height:5.4mm;display:grid;place-items:center;font-size:9pt}.tek .sn{margin-left:auto;border-radius:.8mm 0 0 .8mm}.cift .sn{margin-right:auto;border-radius:0 .8mm .8mm 0}\n.kun{display:flex;align-items:center;gap:2mm;margin-bottom:4mm;font-size:8.5pt}.kun>b{background:#fdeed3;border-left:1mm solid #f0a04b;padding:.9mm 3mm;border-radius:.6mm;font-size:9.5pt}.kun>span{border:.25mm solid #d3958e;border-radius:2mm;padding:.2mm 2mm;color:#14698c}.kun em{font-style:normal;display:flex;gap:1mm;align-items:end;flex:1}.kun em u{flex:1;border-bottom:.25mm dotted #555;text-decoration:none}.kun .kis{flex:none}.kis u{flex:none;width:6mm}\n.gv{flex:1;min-height:0;display:grid;grid-template-columns:1fr 8mm 1fr;grid-template-rows:minmax(0,1fr)}.col{display:flex;flex-direction:column;justify-content:space-between;min-height:0;min-width:0}\n.cz{display:flex;flex-direction:column;align-items:center}.cz i{flex:1;width:.25mm;background:#b71f18}.cz span{writing-mode:vertical-rl;transform:rotate(180deg);font:8pt \'Arial Narrow\';color:#888;padding:1.5mm 0;letter-spacing:.3px}\n.q{display:grid;grid-template-columns:6.5mm minmax(0,1fr)}.no,.kok{font-weight:bold}p{margin:0 0 1.5mm;text-align:justify;hyphens:manual}.n{font-weight:normal;font-size:8.5pt}\n.g{display:block;width:100%;margin:1mm auto 2mm}.on{margin:0 0 1.5mm}.on>div,.s>div{display:grid;grid-template-columns:5.5mm 1fr;margin-bottom:.6mm}.on b,.s b,.r b{font-weight:normal}.on span{text-align:justify}\n.r{display:flex;justify-content:space-between;margin-top:2mm}.r div{display:flex;gap:1.2mm}.r.iki{justify-content:space-evenly}\n.t{width:100%;border-collapse:separate;border-spacing:0;border:.35mm solid #b5574f;border-radius:1.4mm;overflow:hidden;margin:1mm 0 2.5mm}.t td,.t th{padding:.9mm 2mm;text-align:left;border-top:.25mm solid #d3958e}.t th{background:#fae3df;color:#7d140f;border-top:0;text-align:center}.t td+td{border-left:.25mm solid #d3958e}.t td:first-child{width:7mm;text-align:center}\n.s2{border-spacing:0}.s2 td{padding:.35mm 9mm .35mm 0}.s2 td:first-child{padding-right:5mm}\n.et{display:flex;align-items:center;gap:1.5mm;margin-bottom:2mm}.et img{height:6mm}.et b{background:#fdeed3;border-left:.5mm solid #f5c98b;border-radius:.6mm;padding:.5mm 4mm;min-width:38mm}.bi{padding-left:6.5mm}.bi p:last-child{margin:0}.bi .g{margin:1mm auto 1.5mm}\n.key{margin-top:3mm;display:flex;border:.3mm solid #b71f18;border-radius:1.4mm;overflow:hidden;font-size:8.5pt}.key>b{background:#b71f18;color:#fff;padding:1mm 3mm}.key span{flex:1;display:flex;justify-content:center;gap:1.4mm;align-items:center;border-left:.25mm solid #f0c4c4;font-weight:bold}.key span i{font-style:normal;color:#b71f18}.key span i:after{content:"."}\nh2{font-size:11pt;color:#b71f18;margin:0 0 2mm}h2 small{color:#555;font-weight:normal;font-size:8.5pt;margin-left:2mm}.d{width:100%;border-collapse:collapse;margin-bottom:6mm;font-size:8.5pt}.d td,.d th{border:.25mm solid #d3958e;padding:1.2mm 1.6mm;text-align:center}.d th{background:#fae3df;color:#7d140f;white-space:nowrap}.d .l{text-align:left}.cv{color:#b71f18;font-size:10pt}\n.p{isolation:isolate}.fil{position:absolute;z-index:-1;inset:0;display:grid;place-items:center;font:bold 74pt Arial;color:#f4f5f7;transform:rotate(-52deg);white-space:nowrap}\n.cz i{background:var(--c);opacity:.75}\n.sb1{padding:22mm 14mm 19mm}.cer{position:absolute;z-index:-1;top:13mm;bottom:12mm;left:8mm;right:8mm;border:.4mm solid var(--c);border-radius:5mm}\n.h{position:absolute;top:8mm;left:14mm;right:14mm;height:10mm;display:flex;align-items:center}.h s{flex:1}.h span{background:#fff;padding:0 2.5mm;color:var(--c);font-weight:bold}.h .konu{font-size:12.5pt;letter-spacing:.3px}.h .tur{font-size:12pt}.h .kod{font-size:9pt;font-weight:normal;padding-left:0;color:#555}\n.tab{background:var(--c);color:#fff;font:13pt/10mm \'Arial Black\';padding:0 6mm 0 5mm;clip-path:polygon(0 0,100% 0,calc(100% - 3mm) 100%,0 100%);border-radius:1.5mm 0 0 1.5mm}\n.sb1 .gv{margin:-8.6mm 0 -6.6mm}.sb1 .gv .col{padding:8.6mm 0 8mm}.sb1.ust2 .gv{margin-top:0}\n.sb1 .gv{grid-template-columns:1fr 14mm 1fr}\n.f{position:absolute;bottom:6mm;left:12mm;right:12mm;height:12mm;display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:center}.f>div{display:flex;align-items:center}.f>div:last-child{justify-content:flex-end;gap:2mm}.f>b{background:#fff;border:.4mm solid var(--c);border-radius:1.2mm;color:var(--c);min-width:9mm;text-align:center;padding:.6mm 1mm}\n.kim,.web,.lg{background:#fff;padding:0 2mm;display:inline-flex;align-items:center;gap:1.2mm}.kim{font:9.5pt \'Arial Narrow\';color:var(--c)}.kim i{font:bold 9pt \'Arial Narrow\';background:var(--c);color:#fff;border-radius:.8mm;padding:.3mm 1.6mm}.web{font-weight:bold;font-size:9pt;color:var(--c)}.web img{width:10mm;height:10mm;image-rendering:pixelated}.lg img{height:10mm}\n.mini{border-collapse:collapse;background:#fff;font-size:8pt;line-height:1.15}.mini td{padding:.25mm 1.3mm;text-align:center;background:color-mix(in srgb,var(--c) 14%,#fff)}.mini tr+tr td{background:color-mix(in srgb,var(--c) 6%,#fff);font-weight:bold}\n.yon{border:.35mm solid var(--c);border-radius:1mm;background:#fff;text-align:center;font-weight:bold;font-style:italic;padding:1.3mm;margin-bottom:3mm}.bt{margin-bottom:4mm}.bg{display:grid;grid-template-columns:80mm 1fr;gap:5mm;align-items:start}.sahne{width:80mm;border-radius:2mm;display:block}.bg p{margin-bottom:1.8mm}\n.sb2 .gv{margin-top:0!important;border-top:.3mm solid var(--c)}.sb2 .gv .col{padding-top:4mm!important}\n.sb3 .alt .web img{height:9mm;width:9mm;mix-blend-mode:normal}.sb3 .alt .web{margin-left:auto}.tek.sb3 .sn{margin-left:2mm}.sb3 .alt>img{height:10mm;mix-blend-mode:normal}\n.lab{display:flex;margin-bottom:2mm;border-bottom:.25mm dotted #aaa}.lab b{min-width:36mm;text-align:center;padding:.7mm 4mm;border-radius:.8mm .8mm 0 0;border-left:1mm solid}.yes b{background:#e8f1d0;border-color:#8dba3f}.mor b{background:#e6cfdf;border-color:#8b3a7c}.ic{padding-left:5mm}\nh3{margin:0 0 2mm;font-size:10pt;color:#b71f18}ul{margin:0 0 2mm;padding-left:5mm;list-style:none}ul li{position:relative;margin-bottom:1.2mm}ul li:before{content:"⬡";position:absolute;left:-4.500mm;color:#009fdf;font-weight:bold}.tik li:before{content:"✓"}.bos{display:inline-block;width:22mm;border-bottom:.3mm dotted #333}\n.frm{position:relative;background:#e3efcf;border:.3mm solid #8dba3f;border-radius:1mm;text-align:center;width:56mm;margin:1mm auto 4mm;padding:2mm;font-size:10pt;line-height:1.6}.frm em{position:absolute;right:-11mm;bottom:-1mm;background:#f4e45a;padding:.4mm 2.5mm;transform:rotate(-9deg);font-size:8.5pt;font-style:normal}\n.yan{display:flex;gap:4mm;align-items:center;justify-content:space-between}.t.iki{width:38mm}.t.iki td,.t.iki td:first-child{text-align:center;height:6mm;width:50%}.t.iki th{font-size:8pt;padding:1mm;white-space:nowrap}.dy th+th,.dy td+td{width:9mm;text-align:center}.dy td:first-child{width:auto;text-align:left}.dy td{padding:1.4mm 2mm}.dy th+th{border-left:.25mm solid #d3958e}.sb3 .uy{min-height:0}\n.cer{inset:13mm 8mm auto;border:0;border-top:.45mm solid var(--c);border-radius:0}\n.h{left:12mm;right:12mm}.h .tur{font-size:10pt}\n.kps{display:flex;height:10mm;border:.5mm solid var(--c);border-radius:5mm;overflow:hidden;background:#fff;position:relative;font:bold 13pt/9mm Arial}.kps b{background:linear-gradient(#e0483f,#b71f18 45%,#8f130e);color:#fff;padding:0 5mm 0 6mm}.kps span{padding:0 7mm 0 5mm;background:linear-gradient(#fff 40%,#e9e6e6)}.kps:after{content:"";position:absolute;left:4mm;right:4mm;top:.9mm;height:1.3mm;border-radius:1mm;background:#fff;opacity:.38}\n.f{bottom:4mm;left:12mm;right:12mm;height:13mm}.f>.no2{border:0;background:none;font-size:11pt}.f a{color:#222;text-decoration:none}.url{font-size:9pt}.url b{color:var(--c);text-decoration:underline}.qr{display:flex;align-items:center;gap:2mm;text-align:right;font-size:8pt;line-height:1.25}.qr b{color:var(--c);text-decoration:underline}.qr img{width:12.5mm;height:12.5mm;image-rendering:pixelated}.sagalt{gap:5mm!important}\n.sb1 .gv{margin-bottom:0}.sb1 .gv .col{padding-bottom:0}.sb1{padding-bottom:19mm}.s span{text-wrap:pretty}.kok{text-align:left}.qr span{white-space:nowrap}.mini td{padding:.25mm 1mm}.sagalt{gap:3mm!important}.sb2 .gv{border-top:0}.yon{border:0;text-align:left;padding:0}\n.ptk{position:absolute;z-index:-1;left:0;width:210mm;height:24mm}.ptk.u{top:0}.ptk.a{bottom:0}\n.sb1{padding-top:26mm}.h{top:11mm;gap:3mm}.h.ters{flex-direction:row-reverse;text-align:right}.h.ters .kps{flex-direction:row-reverse}.kps{background:#fff}.iki2{color:var(--c);font-size:9pt;line-height:1.25;background:#fff;padding:.6mm 2mm;border-radius:2mm}.iki2 b{font:10.5pt \'Arial Black\'}\n.sb1 .gv{margin-top:0}.sb1 .gv .col{padding-top:0}.sb2 .gv .col{padding-top:2mm!important}\n.cz i{background:#dc8f8a;opacity:1}.cz span{background:var(--c);color:#fff;font:bold 8pt Arial;padding:2mm .7mm;border-radius:.5mm}\n.url,.qr{background:#fff;border-radius:1.5mm;padding:.6mm 1.5mm}.url{margin-left:-1.5mm;justify-self:start}.no2{display:block}.erl{height:13.5mm;display:block}.qr{padding-right:0}\n.sb1{padding-bottom:19.500mm}.g{margin:.5mm auto 1.500mm}\n.h{top:8mm;height:14mm;gap:2mm;left:11mm;right:11mm}.fek{flex:none;display:block}.iki2,.url,.qr{background:none}.sb1{padding-top:30mm;padding-bottom:23.5mm}\n.sut .bg{display:block}.sut .sahne{width:100%;margin-bottom:3mm}\n.yarim{flex:none;display:flex;flex-direction:column;margin-top:7mm}.yarim .gv{flex:none;grid-template-rows:auto}.kucuk .bg{grid-template-columns:66mm 1fr}.kucuk .sahne{width:66mm}.der th,.der td{text-align:center!important}.der th+th{border-left:.25mm solid #d3958e}.der td:first-child{width:34%!important}.yon{font-style:normal;margin-bottom:2.5mm}\n'
CSS+='''.t.cvt tr:nth-child(odd) td{background:#f5f8fa}.ft,.ft *{-webkit-print-color-adjust:exact;print-color-adjust:exact}table.ft{border-spacing:0!important}.ft{width:100%;border-collapse:separate;border-spacing:0;border:.35mm solid #b5574f;border-radius:1.6mm;overflow:hidden;font-size:8.6pt;line-height:1.28;margin:0 0 1mm}
.ft th{background:#fae3df;color:#7d140f;font-weight:bold;text-align:center;vertical-align:middle;padding:1.1mm 1.4mm;border-bottom:.3mm solid #b5574f;border-left:.2mm solid #dcaaa4}
.ft td{text-align:center;vertical-align:middle;padding:1.05mm 1.8mm;border-left:.2mm solid #e3c5c1;border-top:.2mm solid #e3c5c1}
.ft tr>:first-child:not(.ic){border-left:0}.ft tbody tr:first-child td,.ft tbody tr:first-child th{border-top:0}.ft.cvt tbody tr:nth-child(even) td{background:#f5f8fa}
.ft tbody th{background:#fdf2f0;border-bottom:0;border-top:.2mm solid #e3c5c1}.ft td.sol{text-align:left}.ft td.say{font-variant-numeric:tabular-nums}
.ft .v{color:#1f7a34;font-weight:bold;font-size:11pt}.ft .y{color:#b3261e;font-weight:bold;font-size:11pt}.ft sub,.ft sup,.fs sub,.fs sup{font-size:70%;line-height:0}
.fs{width:100%;border-collapse:collapse;font-size:9pt}.fs th{text-align:center;padding:0 2mm .6mm;font-weight:bold}.fs th span{display:block;border-bottom:.3mm solid #1d2a33;padding-bottom:.7mm}.fs td{text-align:center;padding:.9mm}.fs td:first-child{text-align:left;width:7mm}
.t th,.ft th{hyphens:none}.ta{font-size:8pt;color:#48565f;margin:0 0 1mm!important}.sg{flex:1;min-width:0;display:block}'''
# tek sütunlu sayfa (yazılı, etkinlik, öğretmen sayfası), cevap alanları, kapak, optik form
CSS+='''.sb4{font-size:10pt;line-height:1.36}.sb4 .gv{grid-template-columns:1fr!important}.sb4 .gv .col{justify-content:flex-start;gap:3.5mm}.sb4 .t,.sb4 .ft{font-size:9.5pt}.sb4 .bt{margin:0}
.sb4 h2{margin:1mm 0 0}.sb4 h3{margin:0 0 1mm}.sb4 .col>div>h2{margin-bottom:1.6mm}.kar+p{margin-top:1.5mm}.sb4 .d{margin:0}.sb4 ul,.sb4 p:last-child{margin-bottom:0}
.kun{margin-bottom:3mm;font-size:10pt;gap:5mm}.kun em{gap:1.5mm}.kun em.kis u{width:15mm}.kn2{display:flex;flex-wrap:wrap;gap:1mm 6mm;margin-bottom:4mm;padding:1.6mm 3mm;background:#fdf2f0;border-radius:1.6mm;font-size:9.5pt}.kn2 b{color:#b71f18}
.acik .kok{font-weight:normal}.am{display:grid;grid-template-columns:8.5mm minmax(0,1fr);margin-top:1.5mm}.am .am{grid-template-columns:6mm minmax(0,1fr)}.am .am.uc{grid-template-columns:max-content minmax(0,1fr);column-gap:2mm}.am>b{white-space:nowrap}.am p{margin-bottom:1mm}.pu{font-weight:bold;white-space:nowrap;font-size:92%}
.cvz i{display:block;height:8mm;border-bottom:.25mm solid #aab4bb}.cvz{margin-bottom:1.5mm}.cvk{border:.3mm solid #b9c2c9;border-radius:1.5mm;margin:1mm 0 1.5mm}.cvk.kareli{background-image:linear-gradient(#dde3e7 .2mm,transparent .2mm),linear-gradient(90deg,#dde3e7 .2mm,transparent .2mm);background-size:5mm 5mm}
.cvt{table-layout:fixed}.cvt td{height:11mm}.yng{border-left:1mm solid #f0a04b;background:#fdeed3;border-radius:.6mm;padding:1.4mm 3mm}.yng ol,.gvn ol{margin:.6mm 0 0;padding-left:5.5mm}.yng li,.gvn li{margin-bottom:.5mm}.gvn{border-left:1mm solid #b71f18;background:#fdf2f0;border-radius:.6mm;padding:1.4mm 3mm}
.kpk{flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:7mm;text-align:center}.kpk h1{font:30pt/1.15 'Arial Black';color:#b71f18;margin:0}.kpk .st{font-size:14pt;line-height:1.5}.kpk ul{text-align:left;font-size:11pt}.kpk .kun{width:130mm;margin-top:8mm}
.opt{columns:3;column-gap:12mm}.opt div{display:flex;gap:2.4mm;align-items:center;margin-bottom:2.4mm;break-inside:avoid}.opt b{width:8mm;text-align:right}.opt i{width:6.2mm;height:6.2mm;border:.3mm solid #b71f18;border-radius:50%;display:grid;place-items:center;font:8pt Arial;color:#b71f18}
.opt.cok{columns:5;column-gap:4mm}.opt.cok div{gap:1.1mm;margin-bottom:2.2mm}.opt.cok b{width:6.5mm;font-size:8.5pt}.opt.cok i{width:4.1mm;height:4.1mm;font-size:6.5pt}
.mini.dar{font-size:7pt}.mini.dar td{padding:.25mm .6mm}.mini.cok{font-size:6.6pt;line-height:1.12}.mini.cok td{padding:.2mm .45mm;min-width:3.4mm}.mini.cok tr:nth-child(odd) td{background:color-mix(in srgb,var(--c) 14%,#fff);font-weight:normal}
.mini.ogr{font-size:9.5pt}.mini.ogr td{padding:.5mm 1.6mm}.mini.ogr tr:nth-child(odd) td{background:color-mix(in srgb,var(--c) 14%,#fff);font-weight:normal}.kar td:nth-child(n+3){width:20mm}
.r4{display:grid;grid-template-columns:1fr 1fr;gap:1mm 4mm;margin-top:2mm}.r4 div{display:flex;gap:1.2mm}.r4 b{font-weight:normal}.r4 div:has(svg)>span,.r4 div:has(img)>span{flex:1;min-width:0}.s2 td:last-child{padding-right:0}
.ank{margin-top:3mm}.ank .mini{width:100%;table-layout:fixed}.ank .mini tr:nth-child(odd) td{background:color-mix(in srgb,var(--c) 14%,#fff);font-weight:normal}'''
# ÖSYM dizgi uyarlaması (OSYM_Yazim_ve_Dizgi_Kurallari.md §8 sıra 6; esas 2026)
CSS+='''.fs th{font-weight:normal}
.q .ft.cvt th,.q .t.cvt th,.q .ft.cvt tbody th{font-weight:normal;background:#FEF4DA;color:#111}
:is(.q,.bt) :is(.t,.ft):not(.cvt) :is(th,td){background:#fff}:is(.q,.bt) :is(.t,.ft):not(.cvt) th{color:#111}
:is(.q,.bt) :is(.t,.ft):not(.cvt) thead th,:is(.q,.bt) :is(.t,.ft):not(.cvt):not(:has(thead))>tbody:first-of-type>tr:first-child>th{font-weight:normal;background:#FEF4DA}
:is(.q,.bt) :is(.t,.ft):not(.cvt) th{font-weight:normal}
:is(.q,.bt) table:is(.t,.ft):not(.cvt){border:.5pt solid #000;border-radius:0;border-collapse:collapse;overflow:visible}
:is(.q,.bt) table:is(.t,.ft):not(.cvt) :is(th,td){border:.5pt solid #000}
:is(.q,.bt) table:is(.t,.ft):not(.cvt):not(:has(thead)):has(>tbody>tr:first-child>td) tr>th:first-child{background:#FEF4DA}
.r4>div:nth-child(5){grid-column:1/-1;justify-self:center;width:calc(50% - 2mm)}
.yon,.sb4 .yon{border:.7mm solid #000;border-radius:0;background:#fff;font-weight:bold;font-style:normal;padding:1.3mm 2.5mm}
.ks2{margin-bottom:1mm}'''

# ---- soru, bağlam, sayfa ----
def bosluk(v):
    """Cevap alanı: 24 (çizgili, mm) · "kareli 40" · "kutu 40"."""
    if not v: return ""
    a=str(v).split(); mm=float(a[-1])
    return '<div class="cvz">'+"<i></i>"*max(1,round(mm/8))+"</div>" if len(a)==1 else f'<div class="cvk {a[0]}" style="height:{mm:g}mm"></div>'
KUCUK="abcçdefgğhıijklmnoöprsştuüvyz"
def oncul(x):
    o="".join(f"<div><b>{r}.</b><span>{t}</span></div>" for r,t in zip(("I","II","III","IV","V"),x.get("onculler",[])))
    g=f'<p class="kok ks2">{x["ks2"]}</p>' if x.get("ks2") else ""   # ÖY-K2: öncül öncesi giriş kalın
    return g+(f'<div class="on">{o}</div>' if o else "")
def acik(x,hangi=None):
    """Şıksız soru (yazılı sorusu, etkinlik görevi). hangi: yalnız bu alt maddeler (soru sayfaya sığmazsa bölünür)."""
    def ic(m,no=""):
        pu=f' <span class="pu">({m["puan"]} puan)</span>' if m.get("puan") else ""
        o=m.get("gv","")+oncul(m)+(f'<p class="kok">{m["kok"]}{pu}</p>' if m.get("kok") else "")
        return o+m.get("alan","")+bosluk(m.get("bosluk"))+"".join(f'<div class="am"><b>{h})</b><div>{ic(k)}</div></div>' for h,k in zip(KUCUK,m.get("parca",[])))+altlar(m,no)
    def altlar(m,no,sec=None):
        return "".join(f'<div class="am{" uc" if no.count(".")>1 else ""}"><b>{no}{i}.</b><div>{ic(k,f"{no}{i}.")}</div></div>' for i,k in enumerate(m.get("alt",[]),1) if not sec or i in sec)
    n=f'{x["no"]}.'; bas=not hangi or 1 in hangi
    o=(ic(dict(x,alt=[])) if bas else "")+altlar(x,n,hangi)
    return f'<div class="q acik"><div class="no">{n if bas else ""}</div><div>{o}</div></div>'
def sor(x):
    if not x.get("sec"): return acik(x)
    op=lambda a,t:f'<div><b>{a})</b><span>{t}</span></div>'
    L=list(zip("ABCDE",x["sec"])); c=x.get("c",1)
    if all("|" in t for _,t in L):      # çok sütunlu seçenek: "a|b|c"
        bas=x.get("sutun") or [str(i+1) for i in range(L[0][1].count("|")+1)]
        s='<table class="s2"><tr><td></td>'+"".join(f"<td><u>{i}</u></td>" for i in bas)+"</tr>"+"".join(f"<tr><td>{a})</td>"+"".join(f"<td>{t}</td>" for t in z.split("|"))+"</tr>" for a,z in L)+"</table>"
    elif c==5: s='<div class="r">'+"".join(op(*i) for i in L)+"</div>"
    elif c in(2,3) and (len(L)==4 or c==2 and len(L)==5 or any("<svg" in z or "<img" in z for _,z in L)): s='<div class="r4">'+"".join(op(*i) for i in L)+"</div>"
    elif c in(2,3):
        k=3 if len(L)==5 else 2
        s='<div class="r">'+"".join(op(*i) for i in L[:k])+'</div><div class="r iki">'+"".join(op(*i) for i in L[k:])+"</div>"
    else: s='<div class="s">'+"".join(op(*i) for i in L)+"</div>"
    return f'<div class="q"><div class="no">{x["no"]}.</div><div>{x.get("gv","")}{oncul(x)}<p class="kok">{x["kok"]}</p>{s}</div></div>'
KOK="."
def resim(y):
    p=os.path.join(KOK,unquote(y))
    if not os.path.exists(p): sys.exit(f"✗ Resim bulunamadı: {y} (JSON dosyasının klasörüne konmalı)")
    return open(p,"rb").read()
def boyut(d):
    """PNG ya da JPEG resmin eni ve boyu (piksel)."""
    if d[:4]==b"\x89PNG": return int.from_bytes(d[16:20],"big"),int.from_bytes(d[20:24],"big")
    i=2
    while i<len(d)-9:
        if d[i]!=255: i+=1; continue
        if 0xC0<=d[i+1]<=0xCF and d[i+1] not in (0xC4,0xC8,0xCC): return int.from_bytes(d[i+7:i+9],"big"),int.from_bytes(d[i+5:i+7],"big")
        i+=1 if d[i+1]==255 else 2+int.from_bytes(d[i+2:i+4],"big")
    sys.exit("✗ Resmin boyu okunamadı: en ve boy alanlarını yaz.")
def gom(o):
    """<img src="resim.jpg"> -> resim sayfanın içine gömülür (ölçüm, PDF ve başka klasör için)."""
    return re.sub(r"""(<(?:img|image)\b[^>]*?\s(?:src|href)=)(["'])(?!data:|https?:|file:|/|#)((?:(?!\2)[^>])+)\2""",
                  lambda m:f'{m.group(1)}"data:{mimetypes.guess_type(m.group(3))[0] or "image/jpeg"};base64,{base64.b64encode(resim(m.group(3))).decode()}"',o)
def dosya_gorsel(g):
    """{"dosya":"x.jpg","etiketler":[[x,y,"yazı"],...]} -> etiketli svg (etiketler vektör; x ve y resmin pikseli)."""
    d=resim(g["dosya"]); w,h=(g["en"],g["boy"]) if "en" in g and "boy" in g else boyut(d); f=w*.0295
    tur="png" if d[:4]==b"\x89PNG" else "jpeg"
    o=f'<image width="{w}" height="{h}" href="data:image/{tur};base64,{base64.b64encode(d).decode()}"/>'
    for x,y,t in g.get("etiketler",[]):
        L=len(t)*f*.56+f*1.2
        o+=f'<rect x="{x-L/2:.0f}" y="{y-f*1.15:.0f}" width="{L:.0f}" height="{f*1.6:.0f}" rx="{f*.8:.0f}" fill="#fff" opacity=".92"/><text x="{x}" y="{y}" text-anchor="middle" font-size="{f:.0f}" font-weight="bold" fill="#0b3d5c">{t}</text>'
    return f'<svg viewBox="0 0 {w} {h}" font-family="Arial">{o}</svg>'
def yonerge(n):
    ek=f"{n[0]} - {n[-1]}."                                # ÖY-G6 (2026): "37 - 38."
    return f'<div class="yon">{ek} soruları aşağıdaki bilgilere göre cevaplayınız.</div>'
def baglam(b,yer): return yonerge(b["sorular"])+sahne(b,yer)
def sahne(b,yer=""):
    g=b.get("gorsel","")
    if isinstance(g,dict): g=dosya_gorsel(g)
    if g: g=re.sub(r"^<(svg|img)\b([^>]*?)(?:\sclass=\"[^\"]*\")?",r'<\1\2 class="sahne"',g,count=1)
    m=b.get("metin",""); m=f"<div>{m}</div>" if m else ""; ic=f'<div class="bg">{g}{m}</div>' if g else m
    return f'<div class="bt{" sut" if yer=="sag" else ""}">{ic}</div>'
def kunye(t):
    """Öğrenci satırı: yazılı ve etkinlikte kendiliğinden. "kunye": {"Süre": "10 dk", ...} etiketli satır da ekler."""
    et=t["tur"].startswith("ESınıf"); k=t.get("kunye",et or t["tur"]=="DTür3")
    if not k: return ""
    o='<div class="kun"><em>Adı Soyadı <u></u></em><em class="kis">Sınıfı <u></u></em><em class="kis">No <u></u></em>'+("" if et else f'<em class="kis">{"Net" if t["tur"] in ("DTür1","DTür2","DTür4") else "Puan"} <u></u></em>')+"</div>"
    return o+('<div class="kn2">'+"".join(f"<span><b>{a}:</b> {b}</span>" for a,b in k.items())+"</div>" if isinstance(k,dict) else "")
def kapsul_ad(t):
    u=t["tur"]; a="Etkinlik" if u.startswith("ESınıf") else "Yazılı" if u=="DTür3" else "Deneme" if u.startswith("DTür") else "Test"
    return t.get("kapsul",f'{a} {t.get("no",1)}')
def kapak(t,k):
    y="".join(f"<li>{i}</li>" for i in k.get("yonerge",[]))
    return f'<div class="kpk"><h1>{k.get("baslik",t["baslik"])}</h1><div class="st">{"<br>".join(k.get("satirlar",[]))}</div>{f"<ul>{y}</ul>" if y else ""}{kunye(dict(t,kunye=True))}</div>'
def optik(t,k):
    h="ABCDE"[:k.get("secenek",max([len(x.get("sec",[])) for x in t.get("sorular",[])]+[0]) or 5)]; n=k.get("soru",len(t.get("sorular",[])))
    return kunye(dict(t,kunye=True))+f'<div class="opt{" cok" if n>75 else ""}">'+"".join(f'<div><b>{i}</b>{"".join(f"<i>{x}</i>" for x in h)}</div>' for i in range(1,n+1))+"</div>"
def ogretmen(t):
    """Öğretmen sayfaları. true: künye, cevap anahtarı, dağılım, bağlam satırı, denemede karne; ayrı sayfada çözümler (coz).
    Liste: sayfa sayfa HTML; "@kunye", "@anahtar", "@dagilim", "@baglam", "@karne", "@cozum" hazır parçadır."""
    S=t.get("sorular",[]); ao=all(x.get("cevap") for x in S); lst=lambda v:v if isinstance(v,list) else [v]
    yaz=lambda v:" + ".join(map(str,lst(v))); boy=lambda h:len(re.sub("<.*?>","",str(h)))
    al=[(a,b) for a,b in (("no","Soru"),("tema","Tema"),("konu","Konu"),("oc","Öğrenme Çıktısı"),("beceri","Beceri"),("sinif","Sınıf"),("tip","Tip"),("zorluk","Zorluk"),("puan","Puan"),("cevap","Cevap")) if any(x.get(a) for x in S)]
    R=[("<tr>"+"".join(f"<td>{yaz(x.get(a,''))}</td>" for a,_ in al)+"</tr>",sum(boy(yaz(x.get(a,""))) for a,_ in al)) for x in S]
    tab=lambda r:"<table class=\"d\"><tr>"+"".join(f"<th>{b}</th>" for _,b in al)+"</tr>"+"".join(r)+"</table>"
    z=[x.get("zorluk") for x in S]; dn=t["tur"] in ("DTür1","DTür2","DTür4")
    kn=[("Soru",len(S)),("Süre",t.get("sure")),("Zorluk",", ".join(f"{z.count(a)} {b}" for a,b in (("K","kolay"),("O","orta"),("Z","zor")) if a in z)),("Kapsam",t.get("kapsam"))]
    bk={n:b["banka"] for b in t.get("baglamlar",{}).values() if b.get("banka") for n in b["sorular"]}; bk.update({x["no"]:yaz(x["banka"]) for x in S if x.get("banka")})
    B=[]
    for n in sorted(bk):
        if B and B[-1][1]==n-1 and B[-1][2]==bk[n]: B[-1][1]=n
        else: B.append([n,n,bk[n]])
    oc={}
    for x in S:
        for k in lst(x.get("oc")):
            if k: oc.setdefault(k,[]).append(x["no"])
    on=lambda k:re.match(r"\D*",k).group(); ders=list(dict.fromkeys(map(on,oc))); en=20 if len(S)>99 else 25
    ktr=[f'<tr><td>{k}</td><td>{", ".join(map(str,v))}</td>'+"<td></td>"*4+"</tr>" for k,v in sorted(oc.items(),key=lambda i:(ders.index(on(i[0])),[int(s) for s in re.findall(r"\d+",i[0])]))] if S and ao else []
    karne=lambda a,b:"<div>"+("" if a else "<h2>Karne</h2>")+'<table class="d kar"><tr><th>Öğrenme Çıktısı</th><th>Sorular</th><th>Doğru</th><th>Yanlış</th><th>Boş</th><th>Tekrar</th></tr>'+"".join(ktr[a:b])+("" if b<len(ktr) else f'<tr><th>Toplam</th><td>{len(S)} soru</td>'+"<td></td>"*3+f'<td class="l">Net:</td></tr>')+"</table>"+("" if b<len(ktr) else f'<p>Net = doğru − yanlış / {max(len(x.get("sec",[])) for x in S)-1}</p>')+"</div>"
    coz=[(f'<div><h3>{x["no"]}. Soru'+(f' · Cevap: {x["cevap"]}' if x.get("cevap") else "")+f'</h3><p>{x["coz"]}</p></div>',9.5+4.9*math.ceil(boy(x["coz"])/110)) for x in S if x.get("coz")]
    hz={"@kunye":'<div class="kn2" style="margin:0">'+"".join(f"<span><b>{a}:</b> {b}</span>" for a,b in kn if b)+"</div>" if S else "",
        "@anahtar":"<div><h2>Cevap Anahtarı</h2>"+mini([(x["no"],x["cevap"]) for x in S],"mini ogr",en)+"</div>" if S and ao else "",
        "@dagilim":"<div><h2>Soru Dağılımı</h2>"+tab(r for r,_ in R)+"</div>" if S else "",
        "@baglam":"<p><b>Bağlam:</b> "+" · ".join('<span style="white-space:nowrap">'+(f"{a}–{b}" if a!=b else f"{a}")+f" → {k}</span>" for a,b,k in B)+"</p>" if B else "",
        "@karne":karne(0,len(ktr)) if ktr else "",
        "@cozum":"<div><h2>Çözümler</h2></div>"+"".join(h for h,_ in coz) if coz else ""}
    o=t.get("ogretmen")
    if o is not True:
        Q={x["no"]:x for x in S}; par=lambda e:hz.get(e,e) if isinstance(e,str) else sor(Q[e]) if isinstance(e,int) and e in Q else e
        return [{"tek":[par(e) for e in g if par(e)]} for g in ([i] if not isinstance(i,list) else i for i in o or [])]
    if t["tur"]=="DTür3": print("⚠ Yazılıda puanlama anahtarı yok: ogretmen alanına liste yaz (dizgi_ornek_yazili.json).")
    # kendiliğinden sayfalama: (parça, tahmini mm); sayfaya sığan 232 mm
    P=[(hz["@kunye"],12),(hz["@anahtar"],14+9*math.ceil(len(S)/en))]; i=0; yer=225-sum(m for _,m in P)
    while i<len(R):                                       # uzun dağılım tablosu sayfalara bölünür; ilk parça birinci sayfayı doldurur
        j,mm=i,20
        while j<len(R) and mm+6.6+4.2*(R[j][1]>85)+4.2*(R[j][1]>150)<=yer: mm+=6.6+4.2*(R[j][1]>85)+4.2*(R[j][1]>150); j+=1
        P.append(("<div>"+("<h2>Soru Dağılımı</h2>" if not i else "")+tab(r for r,_ in R[i:j])+"</div>",mm)); i=j; yer=205
    P+=[(hz["@baglam"],6+4.8*math.ceil(boy(hz["@baglam"])/95))]+([(karne(i,i+30),34+6.6*len(ktr[i:i+30])) for i in range(0,len(ktr),30)] if dn else [])
    o=[[]]; dolu=0
    for g in (P,[("<h2>Çözümler</h2>",9)]+coz if coz else []):
        if g is not P and g: o.append([]); dolu=0
        for h,mm in g:
            if not h: continue
            if dolu+mm>232 and o[-1]: o.append([]); dolu=0
            o[-1].append(h); dolu+=mm
    return [{"tek":g} for g in o if g]
def kur(t):
    Q={x["no"]:x for x in t.get("sorular",[])}; B=t.get("baglamlar",{}); tt=t.get("tur_adi") or TUR.get(t["tur"],t["tur"])
    for i,(a,b) in enumerate(zip(sorted(Q),range(1,len(Q)+1))):
        if a!=b: sys.exit(f"Soru numaraları 1'den ardışık olmalı ({a})")
    kullan=[]; o=""; ilk=t.get("ilk_sayfa",1); S=t["sayfalar"]; bolum={}
    ank=not t["tur"].startswith(("DTür","ESınıf")) and t.get("anahtar",True) and Q and all(x.get("cevap") for x in Q.values())   # denemede ve etkinlikte anahtar öğretmen sayfasında
    def oge(e):
        if isinstance(e,str): return e           # hazır HTML (ders ve etkinlik sayfası parçaları)
        if isinstance(e,dict) and "soru" in e:   # açık uçlu sorunun yalnız bazı alt maddeleri
            bolum.setdefault(e["soru"],[]).extend(e["alt"]); return acik(Q[e["soru"]],e["alt"])
        if isinstance(e,dict): return sahne(e)   # {"gorsel":…, "metin":…}
        if e not in Q: sys.exit(f"✗ Sayfaya konan {e} numaralı soru yok.")
        kullan.append(e); return sor(Q[e])
    for i,p in enumerate(S):
        n=ilk+i; sol=p.get("sol",[]); sag=p.get("sag",[]); ust_=""; b=p.get("baglam")
        if "tek" in p: govde=f'<div class="gv"><div class="col" data-a="3.5">{"".join(oge(e) for e in p["tek"])}</div></div>'
        elif "kapak" in p: govde=kapak(t,p["kapak"])
        elif "optik" in p: govde=optik(t,p["optik"] if isinstance(p["optik"],dict) else {})
        elif b:
            yer=p.get("yer","sag"); bb=B[b]
            if yer=="tam":
                if sorted(sol+sag)!=bb["sorular"]: sys.exit(f"Tam sayfa bağlamda ({b}) sayfadaki sorular yalnız set soruları olmalı")
                govde=baglam(bb,yer)+cols([oge(e) for e in sol],[oge(e) for e in sag])
            else:
                if sag: sys.exit("Sağ sütun bağlamında 'sag' boş bırakılır; set soruları kendiliğinden gelir")
                l=[oge(e) for e in sol]; r=[oge(e) for e in bb["sorular"]]
                govde=cols(l,[f'<div>{baglam(bb,yer)}{r[0]}</div>']+r[1:])
        else: govde=cols([oge(e) for e in sol],[oge(e) for e in sag])
        if i==next((j for j,q in enumerate(S) if not ("kapak" in q or "optik" in q)),-1): govde=kunye(t)+govde
        k=[(q,Q[q]["cevap"]) for q in sorted(Q)] if ank and i==len(S)-1 else []
        if len(k)>24: govde+='<div class="ank">'+mini(k,en=25)+"</div>"; k=[]     # çok uzun test: anahtar sayfa genişliğinde
        k=altanahtar(k) if k else ""
        sinif="p sb1"+(" sb2" if b and p.get("yer")=="tam" else "")+(" sb3" if p.get("ders") else "")+(" sb4" if {"tek","kapak","optik"}&set(p) else "")
        o+=f'<section class="{sinif}" style="--c:#b71f18">{ust(n,kapsul_ad(t),t["baslik"],tt,t.get("kod",""),bool(k))}{govde}{alt(n,k)}</section>'
    for q,l in bolum.items():
        if sorted(l)!=list(range(1,len(Q[q].get("alt",[]))+1)): sys.exit(f"{q}. sorunun alt maddeleri sayfalara eksik ya da iki kez konmuş: {l}")
        kullan.append(q)
    if sorted(kullan)!=sorted(Q): sys.exit(f"Sayfalara yerleşmeyen ya da iki kez yerleşen soru var: {sorted(Q)} / {sorted(kullan)}")
    dfs=re.search(r'<defs>.*</defs>',DEFS,re.S).group(0); say=[0]
    def tekil(m):
        say[0]+=1; k=m.group(0).replace(">",">"+dfs,1)
        return re.sub(r'(id="|url\(#)(top|cam|met|su|den)\b',lambda q:q.group(0)+str(say[0]),k)
    o=re.sub(r'<svg class="g"(?:(?!<svg class="g").)*?</svg>(?=\s*(?:<p|<div|<table|<ul|<span|</|$))',tekil,o,flags=re.S)
    return f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>{t["baslik"]}</title><style>{CSS}</style><body>'+tip(gom(o))+"</body></html>"
OLC="""<script>addEventListener('load',()=>{let m=96/25.4,o=[];document.querySelectorAll('section').forEach((s,i)=>s.querySelectorAll('.col').forEach((c,j)=>{let y=e=>e.getBoundingClientRect(),h=[...c.children].reduce((t,e)=>t+(e.offsetHeight??y(e).height),0),b=c.dataset.a?y(c).bottom-Math.max(y(c).top,...[...c.children].map(e=>y(e).bottom+(parseFloat(getComputedStyle(e).marginBottom)||0))):c.clientHeight-h;let en=[...c.querySelectorAll('*')].some(e=>e instanceof HTMLElement&&e.scrollWidth>c.clientWidth+2);o.push([i+1,c.dataset.a?'tek':j?'sağ':'sol',Math.round(b/m),c.children.length,en,c.dataset.a?0:6])}));document.querySelectorAll('section').forEach((s,i)=>s.querySelectorAll('.opt,.kpk').forEach(c=>{let e=Math.max(...[...c.children].map(x=>x.getBoundingClientRect().bottom));o.push([i+1,'tek',Math.round((s.getBoundingClientRect().bottom-e)/m-23.5),1,c.scrollWidth>c.clientWidth+2,0])}));let d=document.createElement('pre');d.id='olcum';d.textContent='@@'+JSON.stringify(o)+'@@';document.body.append(d)})</script>"""
def chrome():
    for p in (os.environ.get("CHROME",""),"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","/Applications/Chromium.app/Contents/MacOS/Chromium","/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",shutil.which("google-chrome") or "",shutil.which("chromium") or "",shutil.which("chromium-browser") or "",shutil.which("chrome") or ""):
        if p and os.path.exists(p): return p
def calistir(ch,arg,bitti,url):
    """Chrome'u geçici profille çalıştırır; iş bitince kapatır (headless kendiliğinden kapanmayabilir)."""
    u=tempfile.mkdtemp()
    try:
        with open(u+"/cikti","wb") as f:
            p=subprocess.Popen([ch,"--headless","--disable-gpu","--no-pdf-header-footer",f"--user-data-dir={u}/p",*arg,url],stdout=f,stderr=subprocess.DEVNULL)
            son=time.time()+45
            while time.time()<son and p.poll() is None and not bitti(u+"/cikti"): time.sleep(.4)
            time.sleep(.6)
            if p.poll() is None: p.kill()
            p.wait()
        return open(u+"/cikti",encoding="utf-8",errors="ignore").read()
    finally: shutil.rmtree(u,ignore_errors=True)
def dizgiyi_olc(ch, html):
    return calistir(ch,["--dump-dom"],lambda o:b"</html>" in open(o,"rb").read()[-400:],html)

def sutun_hatasi(d,deneme=False):
    m=re.search(r'@@(\[\[.*?\]\])@@',d); hata=False
    if m:
        for s,y,b,k,en,a in json.loads(m.group(1)):
            dar=b<(k-1)*a-(y=="tek" and 2); kotu=dar or en; hata|=kotu; bos=y!="tek" and (b>110 or k>1 and b/(k-1)>80)
            print(f"{'✗' if kotu else ('⚠' if bos else '✓')} sayfa {s} {y} sütun: {b} mm boş"+(f" — SIKIŞIK/TAŞIYOR: soru taşı{'' if deneme else ', azalt'} ya da sayfa ekle" if dar else "")+(" — enine taşma" if en else "")+((" — çok boş: soruları yeniden dağıt (son sayfada olağan)" if deneme else " — çok boş: soru ekle ya da yeniden dağıt") if bos else ""))
    else: print("⚠ Sütun ölçümü alınamadı; PDF'yi gözle denetle."); hata=True
    return hata

def oku(g):
    """JSON'u okur. "TTür3 Tema Testi" gibi yazılan türün kodu tur, adı tur_adi olur."""
    global KOK
    KOK=os.path.dirname(os.path.abspath(g)); t=json.load(open(g,encoding="utf-8"))
    if not isinstance(t,dict) or not t.get("tur") or "sayfalar" not in t: sys.exit("✗ JSON'da tur, baslik ve sayfalar alanları gerekir (Dizgi_Standardi.md).")
    cz=[str(q.get("no")) for q in t.get("sorular",[]) if (q.get("gs") or q.get("gr")) and not re.search("<svg|<img",str({k:v for k,v in q.items() if k not in ("gs","gr")}))]
    if cz: sys.exit(f"✗ Soru {', '.join(cz)}: gs ve gr yalnız soru havuzunda çizilir; görseli gv alanına SVG olarak yaz (Dizgi_Standardi.md).")
    a,_,b=t["tur"].partition(" ")
    if a in TUR and b: t["tur"]=a; t.setdefault("tur_adi",b.strip(" ·–-"))
    return t
def main():
    if len(sys.argv)<2 or sys.argv[1] in ("-h","--help"): print(__doc__); sys.exit(len(sys.argv)<2)
    g=os.path.abspath(sys.argv[1]); c=os.path.abspath(sys.argv[2] if len(sys.argv)>2 else g.rsplit(".",1)[0]+".pdf")
    t=oku(g); dn=t["tur"].startswith("DTür"); hata=bas(kur(t),c,dn)
    og=ogretmen(t)
    if og: hata=bas(kur(dict(t,sayfalar=og,sorular=[],kunye=False,ilk_sayfa=1,tur_adi="Öğretmen Sayfası")),c[:-4]+"_Ogretmen.pdf",dn) or hata
    sys.exit(1 if hata else 0)
def bas(doc,c,deneme=False):
    """HTML'yi yazar, sütunları ölçer, PDF'yi basar; sorun varsa True döner."""
    h=c[:-4]+".html"; open(h,"w",encoding="utf-8").write(doc); print("HTML:",h)
    ch=chrome()
    if not ch: print("⚠ Chrome bulunamadı: HTML'yi tarayıcıda açıp PDF olarak yazdırın (kenar boşluğu yok, arka plan grafikleri açık)."); return False
    from urllib.request import pathname2url
    u=lambda p:"file://"+pathname2url(p)
    with tempfile.NamedTemporaryFile("w",suffix=".html",encoding="utf-8",delete=False) as f: f.write(doc.replace("</body>",OLC+"</body>"))
    d=dizgiyi_olc(ch,u(f.name)); os.unlink(f.name)
    hata=sutun_hatasi(d,deneme)
    if os.path.exists(c): os.unlink(c)
    calistir(ch,[f"--print-to-pdf={c}"],lambda o:os.path.exists(c) and os.path.getsize(c)>0 and open(c,"rb").read()[-8:].strip().endswith(b"%%EOF"),u(h))
    if os.path.exists(c): print("PDF:",c)
    else: print("✗ PDF basılamadı (korumalı alan Chrome'u engelliyor olabilir)."); hata=True
    return hata
if __name__=="__main__": main()
