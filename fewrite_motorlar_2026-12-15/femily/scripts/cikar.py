import pymupdf,sys,os,glob
U='/root/.claude/uploads/2300cc99-d5a4-5201-961d-d14c1e0fbaa2/'
Y={'031ccfd0-TYT_01072018-2.pdf':'2018','7da5bc6e-tyt_yks_2019_web.pdf':'2019','678af088-tyt_yks_2020.pdf':'2020','eb44fb7e-tyt_yks_2021.pdf':'2021','8721a83f-2026_TYT_.pdf':'2026'}
for f,y in Y.items():
    d=pymupdf.open(U+f); os.makedirs(y,exist_ok=True); tot=0
    for pi,pg in enumerate(d):
        lines=[]
        hl=[]
        for dr in pg.get_drawings():
            for it in dr['items']:
                if it[0]=='l':
                    a,b=it[1],it[2]
                    if abs(a.y-b.y)<0.8 and abs(a.x-b.x)>4: hl.append((min(a.x,b.x),max(a.x,b.x),a.y))
                elif it[0]=='re':
                    r=it[1]
                    if r.height<1.6 and r.width>4: hl.append((r.x0,r.x1,(r.y0+r.y1)/2))
        out=[]
        for b in pg.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                s=''
                for sp in l['spans']:
                    t=sp['text']
                    if not t.strip(): s+=t; continue
                    x0,y0,x1,y1=sp['bbox']
                    bold=('Bold' in sp['font'] or 'bold' in sp['font'].lower() or sp['flags']&16)
                    ita=('Italic' in sp['font'] or 'Oblique' in sp['font'] or sp['flags']&2)
                    und=any(hx0<=x0+2 and hx1>=x1-2 and y1-2<=hy<=y1+3 for hx0,hx1,hy in hl)
                    if und: t='__'+t+'__'
                    if bold: t='**'+t+'**'
                    if ita: t='_'+t+'_'
                    s+=t
                out.append(f"[{l['bbox'][0]:.0f},{l['bbox'][1]:.0f}] {s}")
        open(f'{y}/s{pi+1:02d}.txt','w').write('\n'.join(out)); tot+=len(out)
    print(y,len(d),tot)
