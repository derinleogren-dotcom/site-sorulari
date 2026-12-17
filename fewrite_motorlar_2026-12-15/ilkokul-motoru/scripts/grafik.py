"""Ferrum grafik ve tablo çizimi (GR ve TB kuralları). Grafik: g=Grafik(...); g.egri(...); g.svg()."""
import math
R=dict(kirmizi="#c8201a",mavi="#0b6fb8",yesil="#2e8b3d",turuncu="#d97706",mor="#7b3fa0",koyu="#1d2a33")
KES={"":"", "kesik":"7 3.5","nokta":"1.5 3.5","cizgi-nokta":"9 3 1.5 3"}
def alt(s):
    "_{..} alt, ^{..} üst simge"
    import re
    s=re.sub(r"_\{(.*?)\}",r'<tspan dy="3" font-size="75%">\1</tspan><tspan dy="-3">&#8203;</tspan>',s)
    return re.sub(r"\^\{(.*?)\}",r'<tspan dy="-4" font-size="75%">\1</tspan><tspan dy="4">&#8203;</tspan>',s)
def Y_(x,y,s,f=10.5,a="middle",renk="#1d2a33",kalin=False,ex=""):
    hale='paint-order="stroke" stroke="#fff" stroke-width="3" stroke-linejoin="round"'
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{f}" fill="{renk}" {hale} {"font-weight=%sbold%s"%(chr(34),chr(34)) if kalin else ""} {ex}>{alt(s)}</text>'
class Grafik:
    def __init__(s,x,y,xad,yad,xt=(),yt=(),W=320,H=205,sol=40,sag=14,ust=24,altb=36,izgara=True,xo=29):
        s.x,s.y,s.W,s.H,s.b=x,y,W,H,(sol,ust,W-sag-10,H-altb); s.arka=s.on=s.yazi=""
        L,U,Rr,A=s.b
        for v,t in xt:
            if izgara: s.arka+=f'<path d="M{s.X(v):.1f} {U}V{A}" stroke="#dfe6ea" stroke-width=".7"/>'
            if t: s.on+=f'<path d="M{s.X(v):.1f} {A}v3.5" stroke="#1d2a33" stroke-width="1"/>'; s.yazi+=Y_(s.X(v),A+14.5,t)
        for v,t in yt:
            if izgara: s.arka+=f'<path d="M{L} {s.Y(v):.1f}H{Rr}" stroke="#dfe6ea" stroke-width=".7"/>'
            if t: s.on+=f'<path d="M{L} {s.Y(v):.1f}h-3.5" stroke="#1d2a33" stroke-width="1"/>'; s.yazi+=Y_(L-6,s.Y(v)+3.7,t,a="end")
        s.eks=f'<path d="M{L} {U-6}V{A}H{Rr+6}" fill="none" stroke="#1d2a33" stroke-width="1.3"/><path d="M{L-3.2} {U-5}L{L} {U-14}L{L+3.2} {U-5}z M{Rr+5} {A-3.2}L{Rr+14} {A}L{Rr+5} {A+3.2}z" fill="#1d2a33"/>'
        s.yazi+=Y_(L+8,U-9,yad,10.5,"start",kalin=True)+Y_(Rr+12,A+xo,xad,10.5,"end",kalin=True)
    def X(s,v): L,U,Rr,A=s.b; return L+(v-s.x[0])/(s.x[1]-s.x[0])*(Rr-L)
    def Y(s,v): L,U,Rr,A=s.b; return A-(v-s.y[0])/(s.y[1]-s.y[0])*(A-U)
    def egri(s,p,renk,ad=None,yer=None,kes="",isaret="",kal=2.1,a="start"):
        c=R[renk]; s.on+='<path d="M'+" L".join(f"{s.X(i):.2f} {s.Y(j):.2f}" for i,j in p)+f'" fill="none" stroke="{c}" stroke-width="{kal}" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="{KES[kes] or "none"}"/>'
        for i,j in p:
            x,y=s.X(i),s.Y(j)
            if isaret=="daire": s.on+=f'<circle cx="{x}" cy="{y}" r="3.1" fill="#fff" stroke="{c}" stroke-width="1.7"/>'
            if isaret=="kare": s.on+=f'<rect x="{x-2.9}" y="{y-2.9}" width="5.8" height="5.8" fill="{c}"/>'
        if ad: x,y=yer or p[-1]; s.yazi+=Y_(s.X(x),s.Y(y),ad,10.5,a,c,True)
    def alan(s,p,renk,op=.16): s.arka+='<path d="M'+" L".join(f"{s.X(i):.2f} {s.Y(j):.2f}" for i,j in p)+f'z" fill="{R.get(renk,renk)}" opacity="{op}"/>'
    def izdusum(s,x,y,yatay=True,dikey=True):
        L,U,Rr,A=s.b; d=(f"M{L} {s.Y(y):.1f}H{s.X(x):.1f}" if yatay else "")+(f"M{s.X(x):.1f} {A}V{s.Y(y):.1f}" if dikey else "")
        s.arka+=f'<path d="{d}" fill="none" stroke="#5d6b75" stroke-width=".9" stroke-dasharray="3.5 2.5"/>'
    def ok(s,x,y1,y2,renk,ad,dx=6,a="start",iki=False):
        c=R[renk]; X,a1,b1=s.X(x),s.Y(y1),s.Y(y2); k=1 if b1>a1 else -1
        s.on+=f'<path d="M{X} {a1+(6*k if iki else 0)}V{b1-6*k}" stroke="{c}" stroke-width="1.4"/><path d="M{X-3} {b1-7*k}L{X} {b1}L{X+3} {b1-7*k}z" fill="{c}"/>'+(f'<path d="M{X-3} {a1+7*k}L{X} {a1}L{X+3} {a1+7*k}z" fill="{c}"/>' if iki else "")
        s.yazi+=Y_(X+dx,(a1+b1)/2+4,ad,10.5,a,c,True)
    def not_(s,x,y,t,a="middle",renk="#1d2a33",kalin=False,f=10): s.yazi+=Y_(s.X(x),s.Y(y),t,f,a,renk,kalin)
    def svg(s,alt_="Grafik",mm=86): return f'<svg class="g" style="max-width:{mm}mm" viewBox="0 0 {s.W} {s.H}" role="img" aria-label="{alt_}" font-family="Arial">{s.arka}{s.on}{s.eks}{s.yazi}</svg>'


def denge():
    "N2+3H2 <=> 2NH3; N2 derişimi 0,5 -> 1,5 M. Kc=0,16 sabit."
    f=lambda x:(.8+2*x)**2/((1.5-x)*(2-3*x)**3)-.16
    lo,hi=0,.3
    for _ in range(60): m=(lo+hi)/2; lo,hi=(m,hi) if f(m)<0 else (lo,m)
    x=lo; g=Grafik((0,10),(0,2.6),"Zaman","Derişim (M)",yt=[(v/2,f"{v/2:.1f}".replace(".",",") if v else "0") for v in range(0,6)],xt=[(3,"t_{1}"),(6.6,"t_{2}")],ust=40,H=222)
    L,U,Rr,A=g.b
    for a,b,c,t in((0,3,"#0b6fb8","I. Denge"),(3,6.6,"#c8201a","Etki"),(6.6,10,"#0b6fb8","II. Denge")):
        X1,X2=g.X(a),g.X(b); g.arka+=f'<rect x="{X1}" y="{U}" width="{X2-X1}" height="{A-U}" fill="{c}" opacity=".05"/>'; g.yazi+=Y_((X1+X2)/2,U+11,t,10,renk="#48565f")
    g.izdusum(3,2.6,False); g.izdusum(6.6,2.6,False)
    def e(b0,b1,s1):
        return [(0,b0),(3,b0),(3,s1)]+[(3+.12*i,b1+(s1-b1)*math.exp(-1.35*.12*i)) for i in range(1,31)]+[(10,b1)]
    g.egri(e(.5,1.5-x,1.5),"mavi","[N_{2}]",(8.6,1.5-x-.24)); g.egri(e(2,2-3*x,2),"yesil","[H_{2}]",(8.6,2-3*x+.1),"kesik")
    g.egri(e(.8,.8+2*x,.8),"kirmizi","[NH_{3}]",(8.6,.8+2*x-.24)); return g.svg("Derişim-zaman grafiği"),x
def pe():
    g=Grafik((0,10),(0,120),"Tepkime koordinatı","Potansiyel enerji (kJ)",yt=[(v,str(v)) for v in range(0,121,20)],xo=17)
    def yol(t): 
        s=lambda u:u*u*(3-2*u); return [(i/10,(40 if i<20 else 40+(t-40)*s((i-20)/28) if i<48 else 20+(t-20)*(1-s((i-48)/30)) if i<78 else 20)) for i in range(0,97)]
    g.egri(yol(110),"kirmizi","Katalizörsüz",(5.5,108)); g.egri(yol(80),"mavi","Katalizörlü",(3.55,50),"kesik")
    g.arka+=f'<path d="M{g.b[0]} {g.Y(110)}H{g.X(4.8)}M{g.b[0]} {g.Y(80)}H{g.X(4.8)}M{g.X(2)} {g.Y(40)}H{g.X(9.4)}" stroke="#5d6b75" stroke-width=".9" stroke-dasharray="3.5 2.5"/>'
    g.ok(1,40,110,"kirmizi","E_{a1}"); g.ok(2.15,40,80,"mavi","E_{a2}",-5,"end"); g.ok(8.6,40,20,"yesil","ΔH",6); g.not_(.15,27,"Tepkenler","start",kalin=True); g.not_(9.5,6,"Ürünler","end",kalin=True); return g.svg("Potansiyel enerji grafiği")
def maxwell():
    g=Grafik((0,10),(0,.5),"Kinetik enerji","Tanecik sayısı",izgara=False)
    m=lambda E,T:2/math.sqrt(math.pi)*math.sqrt(E)/T**1.5*math.exp(-E/T)
    for T,c,k,ad,y in((1,"mavi","","T_{1}",(1.35,.4)),(2.1,"kirmizi","kesik","T_{2}",(3.1,.18))):
        p=[(i/20,m(i/20,T)) for i in range(0,197)]; g.egri(p,c,ad,y,k); g.alan([(5,0)]+[q for q in p if q[0]>=5]+[(9.8,0)],c,.22 if T>2 else .5)
    g.izdusum(5,.4,False); g.yazi+=Y_(g.X(5),g.b[3]+14.5,"E_{a}",10.5,kalin=True); g.not_(5.3,.285,"E ≥ E_{a} olan","start"); g.not_(5.3,.235,"tanecikler","start")
    g.on+=f'<path d="M{g.X(6.1)} {g.Y(.222)}L{g.X(5.9)} {g.Y(.05)}" stroke="#5d6b75" stroke-width=".9"/>'; return g.svg("Kinetik enerji dağılımı")
def titrasyon():
    "25 mL 0,1 M NaOH + 0,1 M HCl (kuvvetli baz, kuvvetli asit)"
    def ph(v):
        C=25*.1/(25+v); Cl=v*.1/(25+v); lo,hi=0.,14.
        for _ in range(80):
            p=(lo+hi)/2; h=10**-p; d=h+C-1e-14/h-Cl
            lo,hi=(lo,p) if d<0 else (p,hi)
        return p
    g=Grafik((0,50),(0,14),"Eklenen HCl çözeltisi (mL)","pH",xt=[(v,str(v)) for v in range(0,50,10)],yt=[(v,str(v)) for v in range(0,15,2)])
    L,U,Rr,A=g.b
    d='<defs><linearGradient id="gfen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d6247f" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity=".5"/></linearGradient><linearGradient id="gmet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd84d" stop-opacity=".75"/><stop offset="1" stop-color="#e0372b" stop-opacity=".65"/></linearGradient></defs>'
    for a,b,i,t in((8.2,10,"gfen","Fenolftalein"),(4.4,6.2,"gmet","Metil kırmızısı")):
        d+=f'<rect x="{L}" y="{g.Y(b)}" width="{Rr-L}" height="{g.Y(a)-g.Y(b)}" fill="url(#{i})"/>'; g.yazi+=Y_(Rr-4,g.Y((a+b)/2)+3.7,t,10,"end")
    g.arka=d+g.arka; p=[(v/4,ph(v/4)) for v in range(0,193)]; g.egri(p,"koyu"); e=ph(25); g.izdusum(25,e,False)
    g.on+=f'<circle cx="{g.X(25)}" cy="{g.Y(e)}" r="3.4" fill="#c8201a"/>'; g.not_(24,e-.35,"Eş değerlik noktası","end")
    return g.svg("Titrasyon eğrisi"),e
def sutun():
    g=Grafik((0,3),(0,120),"Tuz","Çözünürlük (g/100 g su)",yt=[(v,str(v)) for v in range(0,121,20)],altb=40,H=212)
    d='<defs><pattern id="tr" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="5" height="5" fill="#f5cdc9"/><path d="M0 0V5" stroke="#c8201a" stroke-width="2.2"/></pattern></defs>'
    for i,(t,a,b) in enumerate((("KNO_{3}",32,110),("KCl",34,46),("NaCl",36,37))):
        for j,(v,f,c) in enumerate(((a,"#8cc3ea","#0b6fb8"),(b,"url(#tr)","#c8201a"))):
            x=g.X(i+.22)+j*28; g.on+=f'<rect x="{x:.1f}" y="{g.Y(v):.1f}" width="25" height="{g.b[3]-g.Y(v):.1f}" fill="{f}" stroke="{c}" stroke-width="1"/>'; g.yazi+=Y_(x+12.5,g.Y(v)-4,str(v),10.5,kalin=True)
        g.yazi+=Y_(g.X(i+.22)+26.5,g.b[3]+14.5,t,10.5)
    for x,f,c,t in((190,"#8cc3ea","#0b6fb8","20 °C"),(248,"url(#tr)","#c8201a","60 °C")): g.on+=f'<rect x="{x}" y="27" width="11" height="11" fill="{f}" stroke="{c}"/>'; g.yazi+=Y_(x+15,36.5,t,10.5,"start")
    g.on=d+g.on; return g.svg("Çözünürlük sütun grafiği")
def vt():
    g=Grafik((0,450),(0,8),"Sıcaklık (K)","Hacim (L)",xt=[(v,str(v)) for v in range(0,401,100)],yt=[(v,str(v)) for v in range(0,9,2)])
    for n,c,i,ad in((.2,"kirmizi","daire","0,2 mol He"),(.1,"mavi","kare","0,1 mol He")):
        k=n*.082; g.egri([(0,0),(200,k*200)],c,kes="kesik",kal=1.6); g.egri([(t,k*t) for t in(200,250,300,350,400)],c,ad,(300,k*300+(1.15 if n>.15 else -1.1)),isaret=i,a="end" if n>.15 else "start")
    return g.svg("Hacim-sıcaklık grafiği")
def siklar():
    "Şık grafikleri: sabit hacimde P–T (K)"
    F=[lambda u:u,lambda u:.15+.75*u,lambda u:.6,lambda u:.12/(u+.12),lambda u:u*u]; o='<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2mm 2mm">'
    for h,f in zip("ABCDE",F):
        g=Grafik((0,1),(0,1.1),"T (K)","P (atm)",W=118,H=112,sol=20,sag=12,ust=22,altb=30,izgara=False); g.yazi=""
        L,U,Rr,A=g.b; g.egri([(i/40,f(i/40)) for i in range(0,39)],"kirmizi",kal=2.2); g.yazi=Y_(L+7,U-9,"P",12.5,"start",kalin=True)+Y_(Rr+12,A+15,"T",12.5,"end",kalin=True)+Y_(L-5,A+11,"0",12.5)
        o+=f'<div style="display:flex;align-items:flex-start"><span>{h})</span>{g.svg("Seçenek "+h,27).replace(chr(34)+"g"+chr(34),chr(34)+"sg"+chr(34))}</div>'
    return o+'</div>'
def tablo(bas,sat,sol=(),satbas=False):
    "bas: başlık satırları (hücre: yazı ya da (yazı,colspan,rowspan)); sol: sola yaslı sütunlar; satbas: ilk sütun başlık"
    def h(c,e=""):
        if isinstance(c,tuple): return f'<th colspan="{c[1]}" rowspan="{c[2]}"{e}>{c[0]}</th>'
        return f'<th{e}>{c}</th>'
    t='<thead>'+"".join('<tr>'+"".join(h(c,' class="ic"' if i else "") for c in r)+'</tr>' for i,r in enumerate(bas))+'</thead>' if bas else ""
    t+='<tbody>'+"".join('<tr>'+"".join(f"<th>{c}</th>" if satbas and j==0 else f'<td class="{"sol" if j in sol else "say"}">{c}</td>' for j,c in enumerate(r))+'</tr>' for r in sat)+'</tbody>'
    return f'<table class="ft">{t}</table>'
def eslestirme(a,b):
    f=lambda l:tablo([],l,(1,),True)
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:4mm">{f(a)}{f(b)}</div>'
def sik_tablo(bas,sat): return '<table class="fs"><tr><th></th>'+"".join(f"<th><span>{b}</span></th>" for b in bas)+'</tr>'+"".join(f"<tr><td>{h})</td>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>" for h,r in zip("ABCDE",sat))+'</table>'
