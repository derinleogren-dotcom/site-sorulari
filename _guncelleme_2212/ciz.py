"""Veri grafiği, tablo ve zaman şeridi çizer (SVG). ciz(spec, ders) -> svg metni.
spec: {"tur":"sutun|yatay|cizgi","baslik":..,"x":[..],"seriler":{ad:[..]},"birim":"..","deger":true}
      {"tur":"daire","baslik":..,"dilimler":{ad:sayi},"birim":"%"}
      {"tur":"tablo","baslik":..,"basliklar":[..],"satirlar":[[..]],"genislik":[..]}
      {"tur":"serit","baslik":..,"duraklar":[["1919","metin"],..]}   # metin "?" ise kesikli boş kutu
"""
import math, textwrap
from xml.sax.saxutils import escape
RENK={"sosyal":("#93500c",["#e07a12","#2f7f86","#7a5aa6","#6b7d2c"],"#fdf0e1"),"inkilap":("#5e0f22",["#9b1d3a","#2f6f86","#c58a1c","#5b7a3a"],"#f8e8ec")}
F='font-family="Arial, Liberation Sans, sans-serif"'
def T(x,y,s,b=28,r="#222",a="middle",k=False): return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{b}" {"font-weight=%sbold%s"%(chr(34),chr(34)) if k else ""} fill="{r}" text-anchor="{a}">{escape(str(s))}</text>'
def sar(s,w,b): return [p for l in str(s).split("\n") for p in (textwrap.wrap(l,max(4,int(w/(b*0.54))),break_long_words=False) or [""])]
def say(v): return (f"{v:g}".replace(".",",")) if isinstance(v,(int,float)) else str(v)
def cerceve(W,H,ic): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.0f}" width="{W}" height="{H:.0f}"><rect width="{W}" height="{H:.0f}" fill="#fff"/>{"".join(ic)}</svg>'
def basla(s,koyu,W=1000):
    o=[];y=16
    for l in sar(s,W-40,32) if s else []: y+=36;o.append(T(W/2,y,l,32,koyu,k=True))
    return o,y+14
def adim(m):
    if m<=0: return 1
    h=m/5;p=10**math.floor(math.log10(h))
    return next(k*p for k in (1,2,2.5,5,10) if k*p>=h)
def ciz(s,ders="sosyal"):
    koyu,R,acik=RENK[ders];o,y0=basla(s.get("baslik"),koyu);t=s["tur"];W=1000
    if t in("sutun","cizgi","yatay"):
        X=s["x"];S=s["seriler"];assert all(len(v)==len(X) for v in S.values()),"x ile seri uzunluğu farklı"
        mx=max(max(v) for v in S.values());st=adim(mx);n=math.ceil(mx/st+1e-9);n+= (n*st-mx<st*.15);tp=n*st;et=s.get("deger",True)
        if len(S)>1:
            x=60
            for i,a in enumerate(S): o+=[f'<rect x="{x}" y="{y0+4}" width="26" height="26" fill="{R[i]}"/>',T(x+36,y0+27,a,26,a="start")];x+=70+len(a)*15
            y0+=44
        if t=="yatay":
            L=60+max(max(len(l) for l in sar(a,300,26)) for a in X)*14.5;bh=34*len(S)+22;y=y0+10
            for i,a in enumerate(X):
                ls=sar(a,300,26);m=y+bh/2-11
                for j,l in enumerate(ls): o.append(T(L-14,m+9+(j-(len(ls)-1)/2)*28,l,26,a="end"))
                for j,(ad,v) in enumerate(S.items()):
                    w=(900-L)*v[i]/tp;o.append(f'<rect x="{L}" y="{y+34*j}" width="{w:.1f}" height="30" fill="{R[j]}" stroke="#333"/>')
                    if et:o.append(T(L+w+10,y+34*j+25,say(v[i]),26,a="start",k=True))
                y+=bh+(26 if len(ls)>2 else 0)
            o.append(f'<line x1="{L}" y1="{y0}" x2="{L}" y2="{y}" stroke="#333" stroke-width="2.5"/>')
            if s.get("birim"):y+=30;o.append(T(W/2,y,"("+s["birim"]+")",24,"#444"))
            return cerceve(W,y+16,o)
        L,Rg=110,980;y0+=(44 if s.get("birim") else 8);A=y0+400;Y=lambda v:A-400*v/tp;g=(Rg-L)/len(X)
        if s.get("birim"):o.append(T(20,y0-22,s["birim"],24,"#444","start"))
        for i in range(n+1):o+=[f'<line x1="{L}" y1="{Y(i*st):.1f}" x2="{Rg}" y2="{Y(i*st):.1f}" stroke="#d5d5d5" stroke-width="1.5"/>',T(L-12,Y(i*st)+9,say(round(i*st,4)),26,a="end")]
        for j,(ad,v) in enumerate(S.items()):
            if t=="cizgi":
                P=[(L+g*(i+.5),Y(a)) for i,a in enumerate(v)];o.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a,b in P)}" fill="none" stroke="{R[j]}" stroke-width="5" {"stroke-dasharray=%s14 8%s"%(chr(34),chr(34)) if j%2 else ""}/>')
                for (a,b),q in zip(P,v):
                    o.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="8" fill="{R[j]}" stroke="#fff" stroke-width="2"/>')
                    if et:o.append(T(a,b-16 if j%2==0 else b+34,say(q),26,k=True))
            else:
                bw=min(110,g*.72/len(S))
                for i,q in enumerate(v):
                    x=L+g*(i+.5)-bw*len(S)/2+bw*j;o.append(f'<rect x="{x:.1f}" y="{Y(q):.1f}" width="{bw:.1f}" height="{A-Y(q):.1f}" fill="{R[j]}" stroke="#333" stroke-width="1.5"/>')
                    if et:o.append(T(x+bw/2,Y(q)-9,say(q),26 if bw>45 else 20,k=True))
        o.append(f'<path d="M{L} {y0-6}V{A}H{Rg}" fill="none" stroke="#333" stroke-width="2.5"/>');mh=0;b=26 if g>=110 else 21
        for i,a in enumerate(X):
            ls=sar(a,g-4,b);mh=max(mh,len(ls))
            for k,l in enumerate(ls):o.append(T(L+g*(i+.5),A+32+k*(b+3),l,b))
        return cerceve(W,A+26+mh*(b+3)+14,o)
    if t=="daire":
        D=s["dilimler"];top=sum(D.values());r=190;cx,cy=250,y0+r+10;a=-math.pi/2;yl=y0+max(0,(2*r-len(D)*52)/2)+20
        ds=["none","24 10","4 6","14 6 3 6"]
        for i,(ad,v) in enumerate(D.items()):
            b=a+2*math.pi*v/top;c=(R+["#b9b9b9","#d9c39a"])[i%6];z=1 if b-a>math.pi else 0
            o.append(f'<path d="M{cx} {cy}L{cx+r*math.cos(a):.1f} {cy+r*math.sin(a):.1f}A{r} {r} 0 {z} 1 {cx+r*math.cos(b):.1f} {cy+r*math.sin(b):.1f}Z" fill="{c}" stroke="#fff" stroke-width="4"/>')
            m=(a+b)/2;bi=s.get("birim","");e=("%"+say(v)) if bi=="%" else say(v)
            if s.get("deger",True):o.append(T(cx+r*.66*math.cos(m),cy+r*.66*math.sin(m)+9,e,26,"#fff" if i%6<4 else "#222",k=True))
            ls=sar(ad,440,26);o.append(f'<rect x="500" y="{yl-22}" width="28" height="28" fill="{c}" stroke="#333"/>')
            for l in ls:o.append(T(544,yl+2,l,26,a="start"));yl+=30
            yl+=20;a=b
        return cerceve(W,max(cy+r+20,yl),o)
    if t=="tablo":
        B,S=s.get("basliklar"),s["satirlar"];n=len(S[0]);assert all(len(q)==n for q in S),"satır uzunlukları farklı"
        ag=s.get("genislik") or [max(5,min(34,max(len(str(q[i])) for q in ([B] if B else [])+S)))**.8 for i in range(n)];w=[960*a/sum(ag) for a in ag];y=y0+4;b=26
        for k,q in enumerate(([B] if B else [])+S):
            h_=k==0 and bool(B);L=[sar(c,w[i]-24,b*(1.08 if h_ else 1)) for i,c in enumerate(q)];h=max(map(len,L))*32+24;x=20
            for i,ls in enumerate(L):
                o.append(f'<rect x="{x:.1f}" y="{y}" width="{w[i]:.1f}" height="{h}" fill="{R[0] if h_ else (acik if k%2 else "#fff")}" stroke="#444" stroke-width="2"/>')
                for j,l in enumerate(ls):o.append(T(x+w[i]/2,y+h/2+9+(j-(len(ls)-1)/2)*32,l,b,"#fff" if h_ else "#222",k=h_))
                x+=w[i]
            y+=h
        return cerceve(W,y+14,o)
    if t=="serit":
        D=s["duraklar"];n=len(D);g=970/n;b=24 if n<=5 else 20;L=[sar(m,g-26,b) for _,m in D];h=max(map(len,L))*(b+6)+26;ya=y0+34;o.append(f'<path d="M15 {ya}H985" stroke="{koyu}" stroke-width="8"/>')
        for i,(tr,m) in enumerate(D):
            x=15+g*(i+.5);bos=str(m).strip()=="?";o+=[f'<circle cx="{x:.1f}" cy="{ya}" r="13" fill="{R[0]}" stroke="#fff" stroke-width="4"/>']
            tl=sar(tr,g-8,b+2)
            for j,l in enumerate(tl):o.append(T(x,ya+44+j*28,l,b+2,koyu,k=True))
        yb=ya+44+max(len(sar(a,g-8,b+2)) for a,_ in D)*28-10
        for i,(tr,m) in enumerate(D):
            x=15+g*i+6;bos=str(m).strip()=="?";o.append(f'<rect x="{x:.1f}" y="{yb}" width="{g-12:.1f}" height="{h}" rx="8" fill="{"#fff" if bos else acik}" stroke="{koyu}" stroke-width="2" {"stroke-dasharray=%s9 6%s"%(chr(34),chr(34)) if bos else ""}/>')
            for j,l in enumerate(L[i]):o.append(T(x+g/2-6,yb+h/2+8+(j-(len(L[i])-1)/2)*(b+6),l,b if not bos else 40))
        return cerceve(W,yb+h+16,o)
    raise ValueError("bilinmeyen tur "+t)
if __name__=="__main__":
    import cairosvg,sys
    orn=[{"tur":"sutun","baslik":"İki şehrin yıllara göre nüfusu","x":["2000","2010","2020"],"seriler":{"Yeşilova":[12,18,26.5],"Akpınar":[20,19,14]},"birim":"Bin kişi"},{"tur":"cizgi","x":["1914","1915","1916"],"seriler":{"A":[3,8,5]}},{"tur":"yatay","x":["Uzun bir kategori adı örneği","Kısa"],"seriler":{"a":[30,12]},"birim":"%"},{"tur":"daire","dilimler":{"Tarım":45,"Sanayi":30,"Hizmet":25},"birim":"%"},{"tur":"tablo","baslik":"Kongreler","basliklar":["Kongre","Tarih","Toplanma amacı"],"satirlar":[["Erzurum","23 Temmuz 1919","Doğu illerinin savunulmasını sağlamak ve bir kurul seçmek"],["Sivas","4 Eylül 1919","Bütün cemiyetleri birleştirmek"]]},{"tur":"serit","baslik":"1919","duraklar":[["19 Mayıs","Samsun'a çıkış"],["22 Haziran","?"],["23 Temmuz","Erzurum Kongresi"],["4 Eylül","Sivas Kongresi"]]}]
    for i,s in enumerate(orn):cairosvg.svg2png(bytestring=ciz(s,["sosyal","inkilap"][i%2]).encode(),write_to=f"/tmp/v/{i}.png",output_width=700)
