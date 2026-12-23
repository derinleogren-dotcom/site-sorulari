const L=require('./lib.js');const{K,R,B,G,Y,O,P,Pk,Br,Gr,W,LG,LB,Sand,Tan,NS,c,e,r,p,l,st,g,rep,grid,tx,ar,bos,ahsap,mix,poly,ucg,kare,mandal,head}=L;
const D={},A=(k,w,h,b)=>D['MAT.2.3.3_'+k]=[w,h,b];const et=(x,y,s)=>tx(x,y,s,30);
{const rb=(x,ad,n)=>(ad=='Ece'?kare(x,150,100,R):c(x,98,52,R))+r(x-65,150,130,210,B)+r(x-103,165,38,150,Y)+r(x+65,165,38,150,Y)+r(x-52,360,42,120,G)+r(x+10,360,42,120,G)+rep(n,i=>ucg(x,(n==2?240:218)+i*(n==2?70:58),44,38,W))+et(x,520,ad);
A('O07',760,560,rb(210,'Ece',2)+rb(550,'Kerem',3))}
{const s=300,x=100,y=30;A('O10',800,360,rep(17,i=>l(x,y+6+i*18,x-34,y+6+i*18+(i%2?3:-3),st('#7a5233',4))+l(x+2*s,y+6+i*18,x+2*s+34,y+6+i*18+(i%2?3:-3),st('#7a5233',4)))+poly([[x,y],[x+s,y],[x,y+s]],B)+poly([[x+s,y],[x+s,y+s],[x,y+s]],Y)+poly([[x+s,y],[x+2*s,y+s],[x+s,y+s]],B)+poly([[x+s,y],[x+2*s,y],[x+2*s,y+s]],Y)+l(x+s,y,x+s,y+s,st(K,4))+l(x+s,y,x,y+s,st(K,4))+l(x+s,y,x+2*s,y+s,st(K,4))+r(x,y,2*s,s,'none',0,st(K,4)))}
{const a=140,q=Math.SQRT2;A('O11',860,420,p('M30 385H830','none',st('#b9bec5',4))+kare(260,383,a,G)+ucg(260,383-a,2*q*a,q*a,R)+ucg(650,383,a*q,a*q/2,B)+ucg(650,383-a*q/2,a*q,a*q/2,B))}
const mk=(x,y,s,q)=>g(x,y,p('M-7 6L30 -88Q40 -80 36 -66L8 12Z','#D5DAE0')+p('M7 6L-30 -88Q-40 -80 -36 -66L-8 12Z','#D5DAE0')+c(0,2,5,Gr)+[[-22,1],[22,-1]].map(([a,b])=>`<ellipse cx="${a}" cy="44" rx="17" ry="26" fill="none" stroke="${K}" stroke-width="14" transform="rotate(${b*22} ${a} 44)"/><ellipse cx="${a}" cy="44" rx="17" ry="26" fill="none" stroke="${R}" stroke-width="9.5" transform="rotate(${b*22} ${a} 44)"/>`).join(''),s,q);
A('T12',620,460,r(50,40,380,380,'#FFF1B8',0,st(K,3))+l(50,40,430,420,st(K,4)+' stroke-dasharray="15 11"')+l(430,40,50,420,st(K,4)+' stroke-dasharray="15 11"')+mk(525,180,1.15,-20));
{A('T14',920,500,ahsap(15,15,890,470,'#F0DDBB')+rep(3,i=>r(260+i*160,55,85,170,B))+rep(7,i=>ucg(97+i*121,410,96,96,R)))}
{const cr=(i,b)=>r(20+i*310,20,290,220,'#FAFAF7',12,st(K,3))+b(165+i*310)+et(165+i*310,275,(i+1)+'. parçalar');
A('T29',950,310,cr(0,x=>r(x-124,72,115,115,B)+r(x+9,72,115,115,B))+cr(1,x=>c(x-66,130,58,R)+c(x+66,130,58,R))+cr(2,x=>r(x-124,72,115,115,G)+ucg(x+67,187,115,115,Y)))}
{const mo=(x,ust,n,gol)=>{const f=gol?['#4b5058','#4b5058','#4b5058']:[R,B,Y],z=gol?'stroke="#4b5058"':'';const y=250;return (ust=='k'?r(x-80,y-126,62,68,f[1],0,z):ucg(x-49,y-60,66,66,f[1],z))+(n==2?[-50,50]:[-62,0,62]).map(d=>c(x+d,y+24,24,f[2],z)).join('')+r(x-90,y-62,180,66,f[0],0,z)};
A('T32',1000,400,c(125,220,118,'#FFF3B0',st('#F0D45E',3))+mo(125,'k',2,1)+et(125,368,'gölge')+[['u',2],['k',2],['k',3]].map(([a,b],i)=>mo(380+i*240,a,b)+et(380+i*240,368,(i+1)+'. model')).join(''))}
{const ms=(i,w,h,k)=>{const x=170+i*300,y=370;return(k?ucg(x-w/2+34,y-h,60,58,R)+ucg(x+w/2-34,y-h,60,58,R):'')+r(x-w/2,y-h,w,h,Y)+c(x-44,y-h*.62,25,B)+c(x+44,y-h*.62,25,B)+ucg(x,y-h*.28,44,40,R)+et(x,415,(i+1)+'. maske')};
A('T42',940,455,ms(0,170,285,0)+ms(1,170,285,1)+ms(2,220,220,1))}
{const X=i=>85+i*112,Yy=x=>70+34*(1-((x-480)/460)**2);A('T43',960,250,c(16,68,10,Gr)+c(944,68,10,Gr)+`<path d="M16 68Q480 140 944 68" fill="none" stroke="#7a5233" stroke-width="5"/>`+rep(8,i=>{const x=X(i),y=Yy(x);return(i==7?'':i%3==0?poly([[x-44,y+96],[x+44,y+96],[x,y+18]],R):r(x-38,y+12,76,76,B))+mandal(x,y+2)}))}
{const kl=(x,n)=>rep(n,i=>kare(x,430-i*100,100,B))+ucg(x,430-n*100,100,88,R)+et(x,470,n+'. kule');A('T49',900,510,l(20,430,880,430,st('#7a5233',5))+kl(130,1)+kl(330,2)+kl(530,3))}
L.run(D);
