import random,math,colorsys
OC='#3a2a20'
D={}
def _hex(c): c=c.lstrip('#'); c=''.join(x*2 for x in c) if len(c)==3 else c; return [int(c[i:i+2],16) for i in (0,2,4)]
def mix(a,b,t): A,B=_hex(a),_hex(b); return '#%02x%02x%02x'%tuple(round(x+(y-x)*t) for x,y in zip(A,B))
def dk(c,t=.2): return mix(c,'#1a1420',t)
def lt(c,t=.25): return mix(c,'#ffffff',t)
def lg(a,b,x2=0,y2=1,mid=None):
    k='l%d'%(abs(hash((a,b,x2,y2,mid)))%10**12)
    D[k]=f'<linearGradient id="{k}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{a}"/>'+(f'<stop offset=".5" stop-color="{mid}"/>' if mid else '')+f'<stop offset="1" stop-color="{b}"/></linearGradient>'
    return f'url(#{k})'
def rg(a,b,oa=1,ob=1,cx=.5,cy=.5,r=.5):
    k='r%d'%(abs(hash((a,b,oa,ob,cx,cy,r)))%10**12)
    D[k]=f'<radialGradient id="{k}" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="{a}" stop-opacity="{oa}"/><stop offset="1" stop-color="{b}" stop-opacity="{ob}"/></radialGradient>'
    return f'url(#{k})'
def sh(c): return lg(lt(c,.16),dk(c,.13),.6,1)   # hacim
def st(w=4,c=OC): return f'stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if w else ''
def f_(c): return c if c.startswith('url') or c=='none' else c
def p(d,c='none',w=4,s=OC,x=''): return f'<path d="{d}" fill="{f_(c)}" {st(w,s)} {x}/>'
def e(x,y,a,b,c,w=4,s=OC,k=''): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {st(w,s)} {k}/>'
def o(x,y,r,c,w=4,s=OC,k=''): return e(x,y,r,r,c,w,s,k)
def r(x,y,a,b,c,w=4,rx=4,s=OC,k=''): return f'<rect x="{x}" y="{y}" width="{a}" height="{b}" rx="{rx}" fill="{c}" {st(w,s)} {k}/>'
def l(x1,y1,x2,y2,w=4,s=OC,k=''): return f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" {st(w,s)} {k}/>'
def t(g,x=0,y=0,s=1,a=0,fx=1,op=1): return f'<g transform="translate({x} {y}) rotate({a}) scale({s*fx} {s})"'+(f' opacity="{op}"' if op!=1 else '')+f'>{g}</g>'
def cl(g,k,sek):
    D['c'+k]=f'<clipPath id="c{k}">{sek}</clipPath>'; return f'<g clip-path="url(#c{k})">{g}</g>'
def golge(x,y,a,b=None,op=.25): return e(x,y,a,b or a*.18,'#1c1622',0,k=f'opacity="{op}" filter="url(#bl6)"')
def isik(x,y,a,c='#ffd36b',op=.8): return o(x,y,a,rg(c,c,op,0),0)
def bg(a,b,mid=None): return r(0,0,1600,900,lg(a,b,mid=mid),0,0)
def yildiz(n,ymax,seed=1,x0=0,x1=1600):
    R=random.Random(seed); return ''.join(o(round(R.uniform(x0,x1)),round(R.uniform(5,ymax)),round(R.choice([1.6,2.2,3,3.8]),1),'#fff8dc',0,k=f'opacity="{R.uniform(.5,1):.2f}"') for _ in range(n))
def ay(x,y,q,dolu=True): return isik(x,y,q*2.6,'#fff3c4',.45)+(o(x,y,q,'#fff6d6',0)+o(x-q*.3,y-q*.2,q*.18,'#eee0b0',0)+o(x+q*.3,y+q*.3,q*.24,'#eee0b0',0)+o(x+q*.2,y-q*.4,q*.12,'#eee0b0',0) if dolu else p(f'M{x} {y-q}A{q} {q} 0 1 0 {x+q} {y+q*.35}A{q*.85} {q*.85} 0 1 1 {x} {y-q}Z','#fff3c4',0))
def gunes(x,y,q,c='#ffd84d'): return isik(x,y,q*3,'#fff2b0',.8)+o(x,y,q,c,0)
def bulut(x,y,s=1,c='#ffffff',g='#d9e6f0',w=0):
    d='M-120 40C-165 40-170-15-122-20C-120-70-50-85-25-50C0-95 85-85 85-30C140-35 150 40 105 40Z'
    return t(p(d,lg(c,g),w,'#7d8fa0'),x,y,s)
def tepe(y,c,amp=60,seed=1,w=0,n=6,alt=900,c2=None):
    R=random.Random(seed); P=[(i*1600/n,y+R.uniform(-amp,amp)) for i in range(n+1)]
    d=f'M0 {P[0][1]:.0f}'
    for (a,b),(q,z) in zip(P,P[1:]): m=(a+q)/2; d+=f'C{m:.0f} {b:.0f} {m:.0f} {z:.0f} {q:.0f} {z:.0f}'
    return p(d+f'L1600 {alt}L0 {alt}Z',lg(c,c2 or dk(c,.18)),w)
def dag(y,c,seed=1,n=5,h=220,kar=False):
    R=random.Random(seed); g=''
    for i in range(n):
        x=(i+.5)*1600/n+R.uniform(-60,60); H=h*R.uniform(.7,1.15); W=H*R.uniform(1.1,1.5)
        g+=p(f'M{x-W:.0f} {y}L{x-W*.35:.0f} {y-H*.6:.0f}L{x:.0f} {y-H:.0f}L{x+W*.4:.0f} {y-H*.55:.0f}L{x+W:.0f} {y}Z',lg(lt(c,.12),c),0)
        g+=p(f'M{x:.0f} {y-H:.0f}L{x+W*.4:.0f} {y-H*.55:.0f}L{x+W:.0f} {y}L{x+W*.1:.0f} {y}L{x+W*.12:.0f} {y-H*.5:.0f}Z',dk(c,.14),0,k='') if False else ''
        if kar: g+=p(f'M{x:.0f} {y-H:.0f}L{x-W*.2:.0f} {y-H*.76:.0f}L{x-W*.08:.0f} {y-H*.72:.0f}L{x:.0f} {y-H*.66:.0f}L{x+W*.1:.0f} {y-H*.75:.0f}L{x+W*.2:.0f} {y-H*.74:.0f}Z','#f7fbff',0)
    return g
def ot(x,y,s=1,c='#4c8a3a'): return t(p('M-14 0Q-14-16-22-26M-5 0Q-4-22-6-36M4 0Q6-20 14-32M12 0Q14-12 24-20','none',4,c),x,y,s)
def otlar(n,y0,y1,seed=1,c='#4c8a3a',x0=0,x1=1600):
    R=random.Random(seed); P=sorted((R.uniform(y0,y1),R.uniform(x0,x1)) for _ in range(n)); return ''.join(ot(round(x),round(y),.6+.7*(y-y0)/(y1-y0+1),c) for y,x in P)
def cicek(x,y,s=1,c='#fff',m='#f6c12c',sap=True): return t((p('M0 0Q3 18 0 40','none',4,'#4c8a3a') if sap else '')+''.join(e(0,-11,6,10,c,0,k=f'transform="rotate({a})"') for a in range(0,360,60))+o(0,0,6,m,0),x,y,s)
def cam(x,y,h,c='#2f6b4a',kar=False,w=3):
    s=h/300; g=r(-12,-40,24,42,'#7a5233',w,2)
    for i,(yy,W) in enumerate([(-35,95),(-110,78),(-180,56)]):
        g+=p(f'M0 {yy-115}Q{W*.45:.0f} {yy-35} {W} {yy}Q{W*.5} {yy+14} 0 {yy+8}Q{-W*.5} {yy+14} {-W} {yy}Q{-W*.45:.0f} {yy-35} 0 {yy-115}Z',lg(lt(c,.1),dk(c,.15),1,0),w)
        if kar: g+=p(f'M0 {yy-113}Q{W*.45:.0f} {yy-38} {W*.75:.0f} {yy-17}Q{W*.4:.0f} {yy-22} {W*.2:.0f} {yy-40}Q0 {yy-22} {-W*.2:.0f} {yy-42}Q{-W*.4:.0f} {yy-20} {-W*.75:.0f} {yy-17}Q{-W*.45:.0f} {yy-38} 0 {yy-113}Z','#f4f9ff',0)
    return t(g,x,y,s)
def agac(x,y,h,c='#5a9a45',govde='#8a5f3c',seed=1,meyve=None,yay=1.0):
    R=random.Random(seed); s=h/400
    g=p('M-26 0Q-14-60-20-150L-70-215L-58-225L-12-185L-6-240H10L14-180L62-232L74-222L24-145Q18-60 34 0Q10-10 0 0Q-12-8-26 0Z',lg(lt(govde,.1),dk(govde,.18),1,0),4)
    B=[(-95,-240,75),(95,-245,78),(-50,-315,85),(55,-320,85),(0,-255,90),(0,-360,60)]
    B=[(a*yay,b,q*(1+(yay-1)*.5)) for a,b,q in B]
    g+=''.join(o(a,b,q+3,OC,0) for a,b,q in B)+''.join(o(a,b,q-1,dk(c,.12),0) for a,b,q in B)
    g+=''.join(o(a-q*.12,b-q*.16,q*.78,c,0) for a,b,q in B)+''.join(o(a-q*.25,b-q*.3,q*.42,lt(c,.14),0) for a,b,q in B)
    for _ in range(26): a,b,q=R.choice(B); A=R.uniform(0,6.28); m=R.uniform(.2,.85); X,Y=a+math.cos(A)*q*m,b+math.sin(A)*q*m; g+=p(f'M{X-9:.0f} {Y:.0f}q9-12 18 0','none',3,dk(c,.28),'opacity=".55"')
    if meyve:
        for _ in range(46): a,b,q=R.choice(B); A=R.uniform(0,6.28); m=R.uniform(.1,.95); X,Y=a+math.cos(A)*q*m,b+math.sin(A)*q*m; g+=o(round(X),round(Y),7,meyve,1.5)
    return t(g,x,y,s)
def ciplak(x,y,h,c='#4a3428',seed=1,kar=False,w0=26,der=6):
    R=random.Random(seed); G=[];K=[]
    def dal(x,y,L,a,w,d):
        X=x+math.sin(a)*L; Y=y-math.cos(a)*L; mx=(x+X)/2+R.uniform(-1,1)*L*.08; my=(y+Y)/2
        G.append(f'<path d="M{x:.1f} {y:.1f}Q{mx:.1f} {my:.1f} {X:.1f} {Y:.1f}" stroke="{c}" stroke-width="{w:.1f}" fill="none" stroke-linecap="round"/>')
        if kar and abs(a)>.5 and d<der-1: K.append(f'<path d="M{x:.1f} {y-w*.5:.1f}Q{mx:.1f} {my-w*.5:.1f} {X:.1f} {Y-w*.4:.1f}" stroke="#f4f9ff" stroke-width="{max(3,w*.5):.1f}" fill="none" stroke-linecap="round"/>')
        if d<=1: return
        for q in ([-.45,.42] if d>der-1 or R.random()<.75 else [-.55,.02,.5]): dal(X,Y,L*R.uniform(.68,.82),a+q+R.uniform(-.14,.14),w*.66,d-1)
    dal(x,y,h*.3,0,w0*h/400,der); return ''.join(G)+''.join(K)
def ev(x,y,w,h,duv='#efe2c8',cati='#c25b3a',pen='#8fb7cf',kapi='#7a4b2c',kar=False,isikli=False,baca=True,n=2,tas=False,cw=4):
    q=h*.42; g=''
    if baca: g+=r(x+w*.68,y-h-q*.95,w*.1,q*.7,sh('#b98a6b'),cw,2)
    g+=r(x,y-h,w,h,lg(lt(duv,.1),dk(duv,.1)),cw,2)
    if tas:
        R=random.Random(int(x)+int(y))
        for i in range(int(w*h/2600)): X,Y=x+R.uniform(.04,.86)*w,y-R.uniform(.08,.95)*h; g+=r(round(X),round(Y),round(w*.09),round(h*.06),dk(duv,.1),0,5)
    g+=p(f'M{x-w*.09} {y-h}L{x+w*.12} {y-h-q}H{x+w*.88}L{x+w*1.09} {y-h}Z',lg(lt(cati,.1),dk(cati,.15)),cw)
    if kar: g+=p(f'M{x-w*.09} {y-h-4}L{x+w*.12} {y-h-q-9}H{x+w*.88}L{x+w*1.09} {y-h-4}Q{x+w*.95} {y-h+14} {x+w*.85} {y-h-6}Q{x+w*.7} {y-h+10} {x+w*.55} {y-h-8}Q{x+w*.35} {y-h+12} {x+w*.2} {y-h-6}Q{x+w*.05} {y-h+12} {x-w*.09} {y-h-4}Z','#f4f9ff',cw)
    else:
        for i in range(1,4): g+=l(x-w*.09+w*.21*i/4+4,y-h-q*i/4,x+w*1.09-w*.21*i/4-4,y-h-q*i/4,2,dk(cati,.25))
    kw=w*.17; g+=r(x+w*.5-kw/2,y-h*.55,kw,h*.55,sh(kapi),cw,3)+o(x+w*.5+kw*.3,y-h*.26,3,'#f0c659',0)
    for i in ([.2,.8] if n==2 else [.8] if n==1 else []):
        pw=w*.17; X=x+w*i-pw/2; Y=y-h*.72
        if isikli: g+=isik(X+pw/2,Y+pw/2,pw*1.7,'#ffcf5e',.7)
        g+=r(X,Y,pw,pw*1.1,'#ffd977' if isikli else lg(lt(pen,.3),pen),cw,2)+l(X+pw/2,Y,X+pw/2,Y+pw*1.1,cw*.7)+l(X,Y+pw*.5,X+pw,Y+pw*.5,cw*.7)
        if kar: g+=r(X-3,Y+pw*1.08,pw+6,7,'#f4f9ff',0,3)
    return g
def ahsap(x,y,w,h,c='#b98553',n=4,w0=3,dik=False,seed=1):
    R=random.Random(seed); g=''
    for i in range(n):
        q=mix(c,R.choice(['#ffffff','#000000']),R.uniform(0,.1))
        g+=(r(x+w*i/n,y,w/n,h,q,w0,2) if dik else r(x,y+h*i/n,w,h/n,q,w0,2))
        for _ in range(3):
            a=R.uniform(.05,.7); b=R.uniform(.25,.75)
            g+=(p(f'M{x+w*(i+b)/n:.0f} {y+h*a:.0f}v{h*.18:.0f}','none',2,dk(c,.25),'opacity=".5"') if dik else p(f'M{x+w*a:.0f} {y+h*(i+b)/n:.0f}h{w*.14:.0f}','none',2,dk(c,.25),'opacity=".5"'))
    return g
def sepet(x,y,w,h,c='#c99552',ic=''):
    g=e(x,y-h,w/2,h*.2,dk(c,.45),4)+ic+p(f'M{x-w/2} {y-h}Q{x-w*.44} {y} {x-w*.32} {y}H{x+w*.32}Q{x+w*.44} {y} {x+w/2} {y-h}Q{x} {y-h*.62} {x-w/2} {y-h}Z',lg(lt(c,.12),dk(c,.15)),4)
    for i in range(1,5): v=y-h+h*i/5; q=w/2*(1-.3*i/5); g+=p(f'M{x-q:.0f} {v:.0f}Q{x} {v+h*.2*(1-i/6):.0f} {x+q:.0f} {v:.0f}','none',2.5,dk(c,.3))
    for i in range(-3,4): g+=l(x+i*w*.13,y-h*.8+h*.06*(3-abs(i)),x+i*w*.09,y-3,2.5,dk(c,.3))
    return g
def fener(x,y,s=1): return isik(x,y+30*s,130*s,'#ffcf5e',.75)+t(p('M-14 0Q0-26 14 0','none',4)+r(-18,0,36,9,'#5b4636',3)+r(-15,9,30,40,'#ffe08a',3)+p('M0 40Q-9 28 0 16Q9 28 0 40Z','#ff9a2e',0)+r(-19,49,38,9,'#5b4636',3),x,y,s)
def kisi(x,y,h,ust='#3f6fa8',alt='#4d4a5c',sac='#3b2718',ten='#f0c39c',bas=None,yon=1,kol='asagi',arka=False,etek=False,yuz='mutlu',ex='',atki=None,w=3.5):
    """basit figür, ayak y'de, boy h (birim 200)"""
    s=h/200; g=''
    g+=p('M-16-62L-18-8M16-62L18-8','none',22,OC)+p('M-16-62L-18-10M16-62L18-10','none',15,alt)+e(-20,-4,15,8,'#5a3a26',w)+e(20,-4,15,8,'#5a3a26',w)
    if etek: g+=p('M-24-88L-38-36Q0-26 38-36L24-88Z',sh(alt),w)
    def ko(ax,bx,by): return p(f'M{ax} -118Q{(ax+bx)/2+ (6 if ax>0 else -6)} {(-118+by)/2} {bx} {by}','none',21,OC)+p(f'M{ax} -118Q{(ax+bx)/2+(6 if ax>0 else -6)} {(-118+by)/2} {bx} {by}','none',14,ust)+o(bx,by,8,ten,w)
    K={'asagi':((-26,-36,-70),(26,36,-70)),'acik':((-26,-74,-112),(26,74,-112)),'yukari':((-26,-36,-70),(26,58,-172)),'ikiyukari':((-26,-58,-172),(26,58,-172)),'on':((-26,-10,-88),(26,48,-96))}[kol]
    g+=ko(*K[0])
    g+=p('M-28-124Q0-136 28-124L31-58Q0-48-31-58Z',sh(ust),w)
    g+=ko(*K[1])
    if atki: g+=r(-20,-136,40,14,atki,w,7)+(r(8,-130,13,38,atki,w,4))
    g+=o(0,-160,30,ten if not arka else sac,w)
    if not arka:
        g+=p('M-31-160Q-34-196 0-194Q34-196 31-160Q22-178 4-178Q-16-178-31-160Z',sac,w)
        g+=o(-9+4*yon,-158,3.4,OC,0)+o(11+4*yon,-158,3.4,OC,0)+o(-17,-149,5,'#e88e78',0,k='opacity=".5"')+o(20,-149,5,'#e88e78',0,k='opacity=".5"')
        g+={'mutlu':p('M-6-147Q2-139 10-147','none',3),'uzgun':p('M-6-142Q2-149 10-142','none',3),'saskin':o(2,-144,5,'#8a3b30',2.5)}[yuz]
    if bas=='sapka': g+=e(0,-180,46,10,'#e8c670',w)+p('M-24-182Q-22-212 0-212Q22-212 24-182Z','#e8c670',w)
    if bas=='bere': 
        c=atki or '#c0392b'; g+=p('M-31-170Q-30-204 0-204Q30-204 31-170Z',c,w)+r(-33,-176,66,13,lt(c,.2),w,6)+o(0,-206,9,lt(c,.4),w)
    if bas=='yazma': g+=p('M-33-150Q-40-200 0-199Q40-200 33-150Q26-134 0-128Q-26-134-33-150ZM-24-158Q-20-136 0-134Q22-136 25-158Q20-180 0-180Q-20-180-24-158Z','#f3ede0',w,x='fill-rule="evenodd"')
    if bas=='kasket': g+=p('M-31-172Q-30-202 0-202Q30-202 31-172Z','#5c6b78',w)+p(f'M{-4 if yon>0 else 4}-174Q{30*yon} -178 {46*yon} -168Q{26*yon} -162 {-4 if yon>0 else 4}-168Z','#46525d',w)
    return t(g+ex,x,y,s,fx=yon)
def paneller(L,g=10):
    n=len(L); W=(1600-g*(n-1))/n; s=''
    for i,x in enumerate(L):
        X=i*(W+g); s+=f'<svg x="{X:.1f}" y="0" width="{W:.1f}" height="900" viewBox="0 0 {W:.0f} 900" overflow="hidden">{x}</svg>'
    return r(0,0,1600,900,'#ffffff',0,0)+s
S={}
def sahne(k):
    def d(f): S[k]=f; return f
    return d
def yaz(k,kok='/tmp/cizim'):
    D.clear(); random.seed(k); g=S[k]()
    D['z']='<filter id="bl6"><feGaussianBlur stdDeviation="6"/></filter><filter id="bl3"><feGaussianBlur stdDeviation="3"/></filter><filter id="bl14" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter><filter id="gr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .4 0 0 0 0 .32 0 0 0 0 .25 0 0 0 .55 -.22"/></filter>'
    v=r(0,0,1600,900,rg('#000','#20140c',0,.12,r=.75),0,0)+'<rect width="1600" height="900" filter="url(#gr)" opacity=".13"/>'
    open(f'{kok}/{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900"><defs>{"".join(D.values())}</defs>{g}{v}</svg>')
