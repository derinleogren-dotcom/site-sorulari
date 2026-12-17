"""Gölgeli 3B modeller (vektör, kesin sayı): top-çubuk / dolgu molekül, kristal, orbital."""
import math
CPK=dict(H=("#ffffff","#e3e6e8","#8d969c",.62),C=("#8f979c","#33393d","#0b0d0f",.9),N=("#9fb8ff","#2b55c9","#0d2468",.88),O=("#ff9c90","#d4231a","#720905",.86),
 S=("#fff3a0","#e8bd14","#8a6800",1.08),Cl=("#b9f0a4","#3fa535","#14561a",1.1),Na=("#dcb6f5","#8a3fc0","#42136a",.72),F=("#d4f5a8","#74b72a","#346009",.8),X=("#9ad8f2","#1f8fc4","#0b5a86",.8))
def defs(p):
    return "<defs>"+"".join(f'<radialGradient id="{p}{k}" cx=".36" cy=".3" r=".78"><stop offset="0" stop-color="{a}"/><stop offset=".5" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></radialGradient>' for k,(a,b,c,_) in CPK.items())+\
 f'<radialGradient id="{p}orb" cx=".38" cy=".3" r=".8"><stop offset="0" stop-color="#e2f3ff"/><stop offset=".45" stop-color="#6fb1e2"/><stop offset="1" stop-color="#1c5c9c"/></radialGradient></defs>'
def top(p,k,x,y,r):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="url(#{p}{k})"/><ellipse cx="{x-.32*r:.2f}" cy="{y-.42*r:.2f}" rx="{.26*r:.2f}" ry="{.17*r:.2f}" fill="#fff" opacity=".6" transform="rotate(-35 {x-.32*r:.2f} {y-.42*r:.2f})"/>'
def don(v,a,b):
    x,y,z=v; a,b=math.radians(a),math.radians(b)
    x,z=x*math.cos(a)+z*math.sin(a),-x*math.sin(a)+z*math.cos(a)
    y,z=y*math.cos(b)-z*math.sin(b),y*math.sin(b)+z*math.cos(b)
    return x,y,z
def molekul(p,atom,bag,cx,cy,o,a=0,b=0,r=.36,cubuk=True):
    "atom: [(sembol,x,y,z)] Å; o: px/Å; r: yarıçap katsayısı (dolgu için .85+)."
    P=[(k,)+don(v,a,b) for k,*v in atom]; L=[]
    R=lambda k,z:CPK[k][3]*r*o*2*(1+.03*z)
    for k,x,y,z in P: L.append((z,top(p,k,cx+x*o,cy-y*o,R(k,z))))
    if cubuk:
        for i,j,*m in bag:
            (_,x1,y1,z1),(_,x2,y2,z2)=P[i],P[j]; m=m[0] if m else 1
            dx,dy=x2-x1,y2-y1; n=math.hypot(dx,dy) or 1; w=o*(.2 if m==1 else .13)
            for q in ([0] if m==1 else [-.13,.13]):
                ox,oy=-dy/n*q,dx/n*q
                d=f'M{cx+(x1+ox)*o:.2f} {cy-(y1+oy)*o:.2f}L{cx+(x2+ox)*o:.2f} {cy-(y2+oy)*o:.2f}'
                L.append((min(z1,z2)-.01,f'<path d="{d}" stroke="#69727a" stroke-width="{w:.2f}"/><path d="{d}" stroke="#c9d0d5" stroke-width="{w*.45:.2f}"/>'))
    return "".join(s for _,s in sorted(L,key=lambda t:t[0]))
SU=([("O",0,0,0),("H",.76,-.59,0),("H",-.76,-.59,0)],[(0,1),(0,2)])
_t=.63
METAN=([("C",0,0,0),("H",_t,_t,_t),("H",-_t,-_t,_t),("H",-_t,_t,-_t),("H",_t,-_t,-_t)],[(0,1),(0,2),(0,3),(0,4)])
CO2=([("C",0,0,0),("O",1.2,0,0),("O",-1.2,0,0)],[(0,1,2),(0,2,2)])
# etanol CH3CH2OH (ideal geometri)
ETANOL=([("C",-1.25,-.25,0),("C",0,.55,0),("O",1.2,-.25,0),("H",1.95,.33,0),("H",-2.1,.43,0),("H",-1.3,-.88,.89),("H",-1.3,-.88,-.89),("H",0,1.18,.89),("H",0,1.18,-.89)],[(0,1),(1,2),(2,3),(0,4),(0,5),(0,6),(1,7),(1,8)])
def kristal(p,cx,cy,o,n=3,a=-28,b=18,dolu=True):
    "NaCl: n³ iyon. dolu=False ise çubuklu birim hücre."
    L=[];k=(n-1)/2; G={(i,j,l):don((i-k,j-k,l-k),a,b) for i in range(n) for j in range(n) for l in range(n)}
    for (i,j,l),(x,y,z) in G.items():
        t="Cl" if (i+j+l)%2==0 else "Na"; rr=(.64 if t=="Cl" else .4) if dolu else (.21 if t=="Cl" else .14)
        L.append((z,top(p,t,cx+x*o,cy-y*o,rr*o)))
        if not dolu:
            for d in ((1,0,0),(0,1,0),(0,0,1)):
                q=G.get((i+d[0],j+d[1],l+d[2]))
                if q: L.append((min(z,q[2])-.01,f'<path d="M{cx+x*o:.1f} {cy-y*o:.1f}L{cx+q[0]*o:.1f} {cy-q[1]*o:.1f}" stroke="#8f989e" stroke-width="{o*.045:.2f}"/>'))
    return "".join(s for _,s in sorted(L,key=lambda t:t[0]))
def lob(p,cx,cy,L,aci):
    d=f'M0 0 C{L*.28:.1f} {-L*.12:.1f} {L*.42:.1f} {-L*.42:.1f} {L*.74:.1f} {-L*.36:.1f} C{L*1.08:.1f} {-L*.3:.1f} {L*1.08:.1f} {L*.3:.1f} {L*.74:.1f} {L*.36:.1f} C{L*.42:.1f} {L*.42:.1f} {L*.28:.1f} {L*.12:.1f} 0 0z'
    return f'<g transform="translate({cx} {cy}) rotate({aci})"><path d="{d}" fill="url(#{p}orb)"/></g>'
def orbital(p,tur,cx,cy,L):
    if tur=="s": return f'<circle cx="{cx}" cy="{cy}" r="{L}" fill="url(#{p}orb)"/>'
    return "".join(lob(p,cx,cy,L,a) for a in {"px":(0,180),"py":(-42,138),"pz":(-90,90),"d":(-45,45,135,225)}[tur])
