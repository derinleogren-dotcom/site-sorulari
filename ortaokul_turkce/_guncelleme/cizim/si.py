import re
from lib import *
from sb import kedi,marti,kayik,deniz,iskele,kazik
from sh import kar
B=''.join
HS=.72
def _parca(s):
    """üst düzey svg ögelerini ayırır"""
    out=[];d=0;b=0
    for m in re.finditer(r'<(/?)(\w+)[^>]*?(/?)>',s):
        if m[1]: d-=1
        elif not m[3]: d+=1
        if d==0: out.append(s[b:m.end()]); b=m.end()
    return out+([s[b:]] if s[b:].strip() else [])
def _tepe_mi(q):
    """öge baş bölgesinde mi (birim koordinatta y<-127)"""
    f=lambda n:[float(z) for z in re.findall(r'\b'+n+r'="(-?[\d.]+)"',q)]
    if q.startswith('<g'):
        m=re.search(r'translate\(\s*-?[\d.]+[ ,]+(-?[\d.]+)',q[:q.find('>')])
        if m: return float(m[1])<-127
    ys=[float(z) for d in re.findall(r'\bd="([^"]*)"',q) for z in re.findall(r'M\s*-?[\d.]+[ ,]*(-[\d.]+|[\d.]+)',d)]+f('cy')+f('y1')+f('y')
    return bool(ys) and max(ys)<-127
def _basayir(s):
    P=_parca(s); return ''.join(q for q in P if _tepe_mi(q)),''.join(q for q in P if not _tepe_mi(q))
def _bg(s): return f'<g transform="translate(0 -129) scale({HS}) translate(0 129)">{s}</g>' if s else ''
def insan(x,y,h,ust='#3f6fa8',alt='#4d5a7a',sac='#3b2718',ten='#f0c39c',sol=(-36,-70),sag=(36,-70),bacak=((-18,-2),(18,-2)),sacs='kisa',yuz='mutlu',bas=None,basr='#c0392b',yon=1,arka=False,etek=None,gozluk=False,sakal=None,biyik=None,kask=None,onluk=None,cizgi=None,atki=None,ayak='#5a3a26',a=0,kolr=None,ic='',ex='',egim=0,w=3.6,diz=None):
    """esnek figür: birim boy 200, ayak y'de; sol/sag el konumu, bacak ayak konumları, egim baş eğimi"""
    s=h/200; kr=kolr or ust
    def uzuv(x0,y0,x1,y1,k,c,g): 
        mx,my=(x0+x1)/2,(y0+y1)/2; dx,dy=x1-x0,y1-y0; n=math.hypot(dx,dy) or 1; qx,qy=mx-dy/n*k,my+dx/n*k
        d=f'M{x0} {y0}Q{qx:.1f} {qy:.1f} {x1} {y1}'; return p(d,'none',g+7)+p(d,'none',g,c)
    def kol(sx,el):
        x0,y0,x1,y1=sx*.92,-114,el[0],el[1]; dx,dy=x1-x0,y1-y0; n=math.hypot(dx,dy) or 1; L=max(n/2*1.05,(24.2 if dy>34 and abs(x1)<44 else 28)); h_=math.sqrt(max(0,L*L-n*n/4)); q=1 if sx<0 else -1
        if dy<-20: q=-q if (dx*(1 if sx>0 else -1))>0 else q
        bx,by=(x0+x1)/2-dy/n*h_*q,(y0+y1)/2+dx/n*h_*q
        a1,a2=.72,.28; d=f'M{x0:.1f} {y0}L{x0+(bx-x0)*a1:.1f} {y0+(by-y0)*a1:.1f}Q{bx:.1f} {by:.1f} {bx+(x1-bx)*a2:.1f} {by+(y1-by)*a2:.1f}L{x1} {y1}'
        return p(d,'none',19)+p(d,'none',12.4,kr)+o(x1,y1,7,ten,w)
    icb,ic=_basayir(ic); exb,ex=_basayir(ex); g=ic+_bg(icb); gg=g; g=''
    # arka saç
    if sacs=='uzun' and not arka: g+=p('M-33-164Q-40-120-30-96Q0-88 30-96Q40-120 33-164Z',sac,w)
    if sacs=='atkuyruk' and not arka: g+=p('M-24-180Q-62-184-58-128Q-54-110-46-112Q-40-140-22-156Z',sac,w)
    if sacs=='orgu' and not arka: g+=B(e(q*33,-136+i*13,8,9,sac,w) for q in(-1,1) for i in range(3))+B(o(q*33,-98,4,'#e8506a',2) for q in(-1,1))
    g=gg+_bg(g)
    for i,(fx,fy) in enumerate(bacak):
        hx=-13 if i==0 else 13; k=0 if diz is None else diz[i]
        g+=uzuv(hx,-66,fx,fy-8,k,alt,15)+e(fx+4,fy-2,14,8,ayak,w)
    if etek: g+=p('M-26-90L-40-34Q0-22 40-34L26-90Z',sh(etek),w)
    g+=kol(-24,sol)
    g+=p('M-26-112Q-25-124-13-126Q0-129 13-126Q25-124 26-112L28-60Q0-50-28-60Z',sh(ust),w)
    if cizgi: g+=B(p(f'M-28 {v}Q0 {v+6} 29 {v}','none',5,cizgi) for v in(-112,-98,-84,-70))
    if onluk: g+=p('M-15-118H15L18-98H27L28-46Q0-38-28-46L-27-98H-18Z',onluk,w)
    if atki: g+=r(-20,-137,40,14,atki,w,7)+r(6,-130,13,38,atki,w,4)
    g+=kol(24,sag)
    g+=r(-7,-138,14,18,dk(ten,.08) if not arka else sac,w*.8,4) if not atki else ''
    k=o(0,-160,30,ten if not arka else sac,w)
    if arka: k+= (B(e(q*20,-126+i*13,8,9,sac,w) for q in(-1,1) for i in range(3)) if sacs=='orgu' else '')+(p('M-24-150Q-34-110-20-92H20Q34-110 24-150Z',sac,w) if sacs=='uzun' else '')+(p('M-10-168Q-16-120 0-106Q16-120 10-168Z',sac,w)+r(-10,-172,20,8,'#e8506a',2.5,3) if sacs=='atkuyruk' else '')
    else:
        if sacs!='kel': k+=p('M-31-160Q-34-196 0-194Q34-196 31-160Q22-178 4-178Q-16-178-31-160Z',sac,w)
        else: k+=p('M-31-152Q-38-164-30-174Q-26-160-24-150ZM31-152Q38-164 30-174Q26-160 24-150Z',sac,w*.8)
        if sacs=='kivir': k+=B(o(q*30*math.cos(z),-168-24*math.sin(z),10,sac,w) for q in(1,) for z in(0,.45,.9,1.35,1.8,2.25,2.7,3.14))+p('M-28-166Q0-196 28-166Q0-184-28-166Z',sac,0)
        if sacs=='topuz': k+=o(-6,-200,13,sac,w)
        ex1,ex2=-9+4,11+4
        if yuz=='uyku': k+=p('M-11-158q6 5 12 0M9-158q6 5 12 0','none',3)
        else: k+=o(ex1,-158,3.6,OC,0)+o(ex2,-158,3.6,OC,0)
        if yuz in('saskin','korku','sevinc'): k+=o(ex1,-159,6.5,'#fff',2.4)+o(ex2,-159,6.5,'#fff',2.4)+o(ex1+.5,-158.5,3,OC,0)+o(ex2+.5,-158.5,3,OC,0)+p('M-12-172q7-6 13-2M9-174q7-3 13 3','none',2.8)
        if yuz in('uzgun','agliyor'): k+=p('M-13-167L-1-172M21-167L10-172','none',2.8)
        if yuz=='kizgin': k+=p('M-13-172L0-166M23-172L10-166','none',3.4)
        k+=o(-16,-149,5,'#e88e78',0,k='opacity=".5"')+o(21,-149,5,'#e88e78',0,k='opacity=".5"')
        k+={'sevinc':p('M-6-149H15Q14-130 4-130Q-5-130-6-149Z','#8a2f2a',2.6),'mutlu':p('M-5-147Q4-138 13-147','none',3),'guler':p('M-6-149H15Q14-134 4-134Q-5-134-6-149Z','#8a2f2a',2.6),'uzgun':p('M-4-140Q4-148 12-140','none',3),'agliyor':p('M-4-140Q4-149 12-140','none',3)+p('M-6-152q-4 8 0 10q4-2 0-10ZM16-152q-4 8 0 10q4-2 0-10Z','#9fdcf5',1.6),'saskin':e(4,-142,5,6.5,'#8a3b30',2.5),'korku':p('M-5-140Q0-147 4-141T13-141','none',3),'kizgin':p('M-3-141Q4-146 12-141','none',3),'notr':l(-3,-143,11,-143,3),'uyku':p('M-3-145Q4-140 11-145','none',3)}[yuz]
        if sakal: k+=p('M-28-150Q-18-140-6-151Q4-155 14-151Q24-140 30-150Q30-112 2-110Q-26-112-28-150Z'+('M-6-139Q4-150 14-139Q4-142-6-139Z' if yuz in('uzgun','agliyor') else 'M-4-145H12V-143.4H-4Z' if yuz=='notr' else 'M-5-145Q4-137 13-145Q4-133-5-145Z'),sakal,w*.85,x='fill-rule="evenodd"')
        if biyik: k+=p('M4-151Q-4-157-14-148Q-4-143 4-147Q12-143 22-148Q12-157 4-151Z',biyik,2.4)
        if gozluk: k+=o(ex1,-158,9,'none',2.8)+o(ex2,-158,9,'none',2.8)+l(ex1+9,-159,ex2-9,-159,2.6)
    if bas=='sapka': k+=e(0,-180,46,10,basr if basr!='#c0392b' else '#e8c670',w)+p('M-24-182Q-22-212 0-212Q22-212 24-182Z',basr if basr!='#c0392b' else '#e8c670',w)
    if bas=='bere': k+=p('M-31-168Q-30-204 0-204Q30-204 31-168Z',basr,w)+r(-33,-176,66,13,lt(basr,.25),w,6)+o(0,-206,9,lt(basr,.45),w)
    if bas=='yazma': k+=p('M-33-150Q-40-200 0-199Q40-200 33-150Q26-134 0-128Q-26-134-33-150ZM-24-158Q-20-136 0-134Q22-136 25-158Q20-180 0-180Q-20-180-24-158Z',basr if basr!='#c0392b' else '#f3ede0',w,x='fill-rule="evenodd"') if not arka else p('M-33-150Q-40-200 0-199Q40-200 33-150Q26-128 0-122Q-26-128-33-150Z',basr if basr!='#c0392b' else '#f3ede0',w)
    if bas=='kasket': k+=p('M-31-172Q-30-202 0-202Q30-202 31-172Z',basr,w)+(p('M-4-174Q30-178 48-168Q26-162-4-168Z',dk(basr,.2),w) if not arka else '')
    if bas=='kep': k+=p('M-30-170Q-30-200 0-200Q30-200 30-170Z',basr,w)+(p('M6-172Q40-178 54-166Q30-162 6-166Z',dk(basr,.15),w) if not arka else '')
    if bas=='kask': k+=p('M-35-160Q-38-206 0-206Q38-206 35-160Q0-174-35-160Z',sh(basr),w)+p('M-14-201Q-18-186-16-172M12-201Q16-186 15-172','none',3,dk(basr,.3))
    if bas=='kapuson': k+=p('M-36-150Q-44-206 0-208Q44-206 36-150Q28-128 0-124Q-28-128-36-150ZM-25-156Q-20-134 0-133Q22-134 26-156Q22-182 0-182Q-22-182-25-156Z',basr,w,x='fill-rule="evenodd"') if not arka else p('M-36-150Q-44-206 0-208Q44-206 36-150Q28-124 0-120Q-28-124-36-150Z',sh(basr),w)
    k=_bg(k+exb); g+=(f'<g transform="rotate({egim} 0 -130)">{k}</g>' if egim else k)
    return t(g+ex,x,y,s,a,yon)
def bisiklet(x,y,s=1,c='#2c2f3a',yon=1,teker=True):
    """tekerler (-95,-62),(95,-62) r 60; sele ~(-32,-150), gidon ~(78,-165)"""
    T=lambda q:o(q,-60,58,'none',9)+o(q,-60,58,'none',4,'#6b7078')+B(l(q,-60,q+56*math.cos(z),-60+56*math.sin(z),1.6,'#8d949e') for z in[i*.63 for i in range(10)])+o(q,-60,7,'#8d949e',3)
    f='M-95-60L-10-60L70-130L-36-128L-95-60M-36-128L-10-60M-42-146L-30-112M95-60L68-160'
    return t(T(-95)+T(95)+p(f,'none',15)+p(f,'none',8,c)+p('M-62-150Q-40-160-18-150Q-36-140-62-150Z','#4a3426',4)+p('M68-160Q80-176 58-182M68-160L84-164','none',12)+p('M68-160Q80-176 58-182','none',6,'#8d949e')+o(-10,-60,13,'#8d949e',4)+l(-10,-60,4,-36,8)+r(-4,-38,22,8,OC,0,3),x,y,s,fx=yon)
def kutuk(x,y,s=1): return t(golge(0,4,56,12)+p('M-40-50L-46 0Q-60 8-70 10Q-30 6-20 8Q0 2 24 8Q40 4 66 10Q54 4 46 0L40-50Z',lg('#a9764a','#74492c',1,0),4)+e(0,-50,40,14,'#e6c394',4)+e(0,-50,25,8,'none',2.5,'#b58a58')+e(0,-50,11,3.5,'none',2.5,'#b58a58')+p('M-22-34V-10M6-30V-6M26-32V-14','none',2.5,'#5c3a22'),x,y,s)
def kus(x,y,s,c='#5b7fa6',yon=1,uz=False): return t(golge(0,2,24,5)+p('M-6-6V2M6-6V2','none',4,'#d8862c')+p('M-34-18L-58-10L-34-30Z',dk(c,.2),3)+p('M-38-22Q-30-2 0-4Q28-6 26-34Q26-58 6-58Q-14-58-16-40Q-30-38-38-22Z',sh(c),3.4)+p('M-24-26Q-6-38 8-20Q-8-8-24-26Z',dk(c,.2),2.6)+p('M4-10Q22-16 24-34Q10-26 4-10Z',lt(c,.6),0)+p('M25-46L42-40L25-34Z','#f0a52c',2.6)+o(13,-44,3.6,OC,0)+(p('M4-49L22-54','none',4)+p('M27-37q4 6-2 9','none',2.6)+p('M14-38q-4 7 0 9q4-2 0-9Z','#9fdcf5',1.6) if uz else ''),x,y,s,fx=yon)
def yeldeg(x,y,h,a=20,kan=True):
    s=h/500; k=B(t(r(-6,-250,12,250,'#7a5233',4)+r(6,-240,58,170,'#fff8e8',4,3)+B(l(6,-240+i*34,64,-240+i*34,3,'#a98a5e') for i in range(6)),0,0,1,a+q) for q in(0,90,180,270))
    return t(golge(0,6,150,18)+p('M-110 0L-84-340H84L110 0Z',lg('#ffffff','#d5d3cc',1,0),5)+p('M-96-340Q0-470 96-340Z',sh('#8a5a40'),5)+p('M-30 0V-66Q0-100 30-66V0Z','#6d4329',5)+r(-20,-190,40,48,'#7fa8bf',5,3)+r(-16,-300,32,34,'#7fa8bf',4,3)+t(k+o(0,0,16,'#5a3a26',4),0,-350,1.0),x,y,s)
def ucurtma(x,y,s,a,k,k2,kuyruk=True): return t(p('M0-90L62-8L0 100L-62-8Z',sh(k),4.5)+p('M0-90L62-8H0ZM0 100L-62-8H0Z',k2,0)+p('M0-90L62-8L0 100L-62-8Z','none',4.5)+l(0,-90,0,100,3)+l(-62,-8,62,-8,3)+(p('M0 100Q34 130 4 160T14 214','none',3.5)+B(p(f'M{X} {Y}l-14-8v16ZM{X} {Y}l14-8v16Z',c,2.5) for X,Y,c in((18,128,k2),(4,160,k),(14,206,k2))) if kuyruk else ''),x,y,s,a)
def keci(x,y,s,c='#fbf8f0',yon=1): return t(golge(0,4,110)+B(r(a,-62,16,64,dk(c,.08),4,5)+r(a,-12,16,14,OC,0,4) for a in(-70,-44,34,58))+p('M-88-120Q-86-150-40-146H50Q90-150 86-96Q80-50 0-52Q-86-50-88-120Z',sh(c),4)+p('M-86-124Q-112-140-108-162','none',13,OC)+p('M-86-124Q-112-140-108-162','none',7,c)+p('M46-130L74-206Q110-226 128-204L154-176Q152-158 124-162L98-104Z',sh(c),4)+p('M92-212Q76-250 48-254M106-216Q100-256 74-270','none',11,OC)+p('M92-212Q76-250 48-254M106-216Q100-256 74-270','none',6,'#b9a582')+p('M80-200Q50-206 40-190Q56-178 82-188Z','#efe0d0',4)+p('M126-160Q130-136 120-128Q112-140 114-160Z','#d9d0bd',3)+o(112,-192,5,OC,0)+p('M66-150L104-134','none',10,'#d8322b')+o(92,-130,9,'#e8c04a',3),x,y,s,fx=yon)
def ktop(x,y,s=1,a=0):
    R=random.Random(int(x*7+y)); P=[(24*R.uniform(.86,1.1)*math.cos(i*math.pi/6),20*R.uniform(.86,1.1)*math.sin(i*math.pi/6)) for i in range(12)]
    d='M%.1f %.1f'%tuple((P[-1][k]+P[0][k])/2 for k in(0,1))+''.join('Q%.1f %.1f %.1f %.1f'%(*P[i],(P[i][0]+P[(i+1)%12][0])/2,(P[i][1]+P[(i+1)%12][1])/2) for i in range(12))+'Z'
    return t(p(d,lg('#ffffff','#ece9e0'),3.4)+p('M-14-10Q-4-4-6 4M-6 4Q4 0 12-8M-6 4Q-2 10 2 15M10 6Q14 2 18 4M-18 4Q-13 6-11 11M0-15Q2-11 7-11','none',2,'#a8a496'),x,y,s,a)
def yazi(x,y,w,h,n=6,a=0,cz=None,sd=1):
    R=random.Random(sd); g=r(0,0,w,h,'#ffffff',3.6,3)
    for i in range(n): g+=l(w*.1,h*(i+1)/(n+1),w*R.uniform(.72,.92),h*(i+1)/(n+1),2.6,'#7a8698') if n else ''
    return t(g+(cz or ''),x,y,1,a)
def defter(x,y,s=1,a=0,c='#b5392f'): return t(p('M-62-34Q-30-46 0-32Q30-46 62-34V36Q30 24 0 38Q-30 24-62 36Z',c,4)+p('M-56-36Q-28-46 0-32V32Q-28 20-56 30ZM56-36Q28-46 0-32V32Q28 20 56 30Z','#fffdf4',3.4)+B(l(-46,v,-10,v+3,2.2,'#8d99a8')+l(10,v+3,46,v,2.2,'#8d99a8') for v in(-22,-10,2,14)),x,y,s,a)
def kalem(x,y,a=0,c='#f2b41f',s=1): return t(l(0,0,0,-60,10)+l(0,-4,0,-60,5.5,c)+p('M-4-4L0 8L4-4Z','#f0d9b0',2.4)+l(0,-58,0,-60,6,'#e8707a'),x,y,s,a)
def bagdas(x,y,s,c,ay='#5a3a26'): return t(e(-34,-6,15,8,ay,3.6)+e(36,-6,15,8,ay,3.6)+p('M18-42Q72-34 52-16Q20-4-22-10','none',24)+p('M18-42Q72-34 52-16Q20-4-22-10','none',17,c)+p('M-18-42Q-72-34-52-16Q-20-4 26-10','none',24)+p('M-18-42Q-72-34-52-16Q-20-4 26-10','none',17,c),x,y,s)
def oturan(x,y,h,ust,alt,sac,ayak='#5a3a26',ex='',**k):
    """yerde bağdaş kurmuş figür; y zemin, h ayaktaki boy"""
    s=h/200; fx=k.pop('yon',1); return golge(x,y,64*s,9*s)+t(insan(0,18*0,200,ust,alt,sac,bacak=((-14,-34),(14,-34)),ayak=alt,ex=bagdas(0,-18+0,1,alt,ayak)+ex,**k),x,y+28*s,s,0,fx)
def masa(x,y,w,h,c='#c98d55'): return golge(x+w/2,y+h+4,w*.55,16)+B(r(X,y+18,26,h-18,sh(dk(c,.2)),5) for X in(x+26,x+w-52))+r(x,y,w,28,sh(c),5.5,6)
def tahtabalik(): return ''
