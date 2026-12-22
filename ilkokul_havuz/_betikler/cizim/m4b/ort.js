const l=require('./ek.js');Object.assign(globalThis,l);
globalThis.W=(s,z)=>[...s.replace(/&\w+;/g,'<')].reduce((a,h)=>a+(/[0-9₺?■]/.test(h)?.7:h==' '?.35:/[A-ZÇĞİÖŞÜmw<>=+≈→]/.test(h)?.82:/[ilıjtfr.,:'1]/.test(h)?.42:.68),0)*z;
// etiket / levha
globalThis.tag=(x,y,s,z=36,f='#fff',o={})=>{const w=o.w||W(s,z)+36,h=o.h||z*1.65;return R(x-w/2,y-h/2,w,h,f,o.r??8,o.x||'')+T(x,y,s,z,{f:o.f})};
// ipli fiyat etiketi: ip ucu yukarıda
globalThis.fiy=(x,y,s,z=34,f='#FFF3B0')=>{const w=W(s,z)+62,h=z*1.65,X=x-w/2;return P(`M${X+24} ${y-h/2}H${X+w}V${y+h/2}H${X+24}L${X} ${y+h/4}V${y-h/4}Z`,f)+C(X+20,y,6)+T(x+12,y,s,z)};
// sayı doğrusu
globalThis.nl=(x0,x1,y,n,lb,o={})=>{const d=(x1-x0)/n,z=o.z||32;return arr(x0-20,y,x0-46,y,K,5)+arr(x1+20,y,x1+46,y,K,5)+L(x0-22,y,x1+22,y,5)+(o.t0?'':N(n+1,i=>L(x0+i*d,y-14,x0+i*d,y+14,4)))+Object.entries(lb).map(([i,s])=>L(x0+i*d,y-20,x0+i*d,y+20,5)+T(x0+i*d,y+50,s,z)).join('')};
globalThis.rot=(x,y,a,b)=>`<g transform="translate(${x} ${y}) rotate(${a})">${b}</g>`;
globalThis.nf=(d,f)=>`<path d="${d}" fill="${f}"/>`;
globalThis.ot=(x,y,s=1,f='#4E9A4E')=>Q(`M${x} ${y}l${-9*s} ${-20*s}M${x} ${y}v${-26*s}M${x} ${y}l${9*s} ${-20*s}`,3.5,f);
globalThis.bulut=(x,y,s=1,f='#fff')=>G(x,y,s,P('M-50 20Q-76 18 -70 -4Q-62 -24 -42 -16Q-32 -44 -4 -36Q22 -50 34 -20Q62 -24 64 0Q64 20 42 20Z',f));
globalThis.balik=(x,y,s,f,g='#fff')=>G(x,y,s,P('M34 0L66 -26Q58 0 66 26Z',f)+P('M-44 0Q-20 -34 14 -24Q34 -16 40 0Q34 16 14 24Q-20 34 -44 0Z',f)+P('M-6 -28Q4 0 -6 28L8 26Q18 0 8 -26Z',g)+C(-26,-6,6)+eye(-27,-6,3)+Q('M-38 8Q-32 12 -28 10',2.5));
globalThis.raptiye=(x,y,f=c.r)=>C(x,y,11,f)+C(x-3,y-3,3,'#fff','stroke-width="0"');
globalThis.buyutec=(x,y,s=1,a=0)=>rot(x,y,a,G(0,0,s,R(-9,48,18,86,c.br,8)+C(0,0,52,c.y)+C(0,0,40,'#E3F3FB')+Q('M-22 -6Q-18 -24 0 -26',5,'#fff')));
globalThis.makas=(x,y,s=1,a=0)=>rot(x,y,a,G(0,0,s,P('M-6 0L-20 -110Q-4 -90 10 -6Z','#D5DADF')+P('M6 0L20 -110Q4 -90 -10 -6Z','#E9ECEE')+E(-26,40,20,28,'none','stroke-width="2.5"')+Q('M0 0L-14 18M0 0L14 18',9,c.r)+Q('M-26 14a17 24 0 1 0 1 0M26 14a17 24 0 1 0 1 0',9,c.r)+C(0,-6,5,'#777')));
globalThis.kurabiye=(x,y,r,f='#D9A25F')=>C(x,y,r,f)+N(6,i=>{const a=i*2.4+x*.07,q=r*(.25+.42*(i%3)/2);return `<circle cx="${(x+q*Math.cos(a)).toFixed(1)}" cy="${(y+q*Math.sin(a)).toFixed(1)}" r="${r*.12}" fill="#5B3A1E"/>`});
globalThis.O=require('./og/og.js');
const run0=l.run;globalThis.go=(set)=>{const only=process.argv.slice(2);for(const v of Object.values(set))v[2]=`<defs>${O.defsAl()}</defs>`+v[2];return run0(set,only)};
