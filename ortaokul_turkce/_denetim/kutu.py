import cv2,numpy as np,sys
def kutular(p):
    im=cv2.imread(p); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); H,W=g.shape
    _,b=cv2.threshold(g,120,255,cv2.THRESH_BINARY_INV)
    cs,h=cv2.findContours(b,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE)
    out=[]
    for c in cs:
        x,y,w,hh=cv2.boundingRect(c)
        if not (0.025*W<w<0.07*W and 0.8<w/hh<1.25): continue
        inner=g[y+int(hh*.25):y+int(hh*.75),x+int(w*.25):x+int(w*.75)]
        if inner.size and inner.min()>225:
            area=cv2.contourArea(c); circ=area/(w*hh)
            out.append((x,y,w,hh,'daire' if circ<0.85 else 'kare'))
    # dedupe
    r=[]
    for o in sorted(out):
        if all(abs(o[0]-q[0])>10 or abs(o[1]-q[1])>10 for q in r): r.append(o)
    return r
if __name__=='__main__':
    for p in sys.argv[1:]: print(p,kutular(p))
