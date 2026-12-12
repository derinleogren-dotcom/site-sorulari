import sys,numpy as np
from PIL import Image
from collections import deque
def kutular(path,sc=4,esik=242,FILL=0.85):
    im=Image.open(path).convert('RGB'); W,H=im.size
    a=np.asarray(im.resize((W//sc,H//sc)),dtype=np.int16)
    m=(a.min(axis=2)>esik); h,w=m.shape
    lab=np.zeros((h,w),np.int32); out=[]; n=0
    for y in range(h):
        for x in range(w):
            if m[y,x] and not lab[y,x]:
                n+=1; q=deque([(y,x)]); lab[y,x]=n; pts=0; x0=x1=x; y0=y1=y; edge=False
                while q:
                    cy,cx=q.popleft(); pts+=1
                    x0=min(x0,cx);x1=max(x1,cx);y0=min(y0,cy);y1=max(y1,cy)
                    if cy in (0,h-1) or cx in (0,w-1): edge=True
                    for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
                        ny,nx=cy+dy,cx+dx
                        if 0<=ny<h and 0<=nx<w and m[ny,nx] and not lab[ny,nx]:
                            lab[ny,nx]=n; q.append((ny,nx))
                bw,bh=x1-x0+1,y1-y0+1
                if edge or bw*bh<0.002*w*h or bw*bh>0.3*w*h: continue
                if pts/(bw*bh)<FILL or bw<12 or bh<6: continue
                out.append((x0*sc,y0*sc,bw*sc,bh*sc))
    return (W,H),sorted(out,key=lambda b:(round(b[1]/(H*0.08)),b[0]))
if __name__=='__main__':
    for p in sys.argv[1:]:
        s,b=kutular(p); print(p.split('/')[-1],s); [print('  ',x) for x in b]
