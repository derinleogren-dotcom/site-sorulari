const l=require('./lib.js');const{X,P,cocuk,C}=l;
l.bas({_t:()=>{let s=P.gok(900,560)+P.gunes(820,60)+P.bulut(200,70)+P.tepe(900,300)+P.cim(900,560,300)+P.agac(90,340,.9)+P.cam(830,330,.8)+P.ev(620,330,150,110)+P.cali(480,330,.8);
s+=cocuk(100,520,.8,{sort:1})+cocuk(220,520,.8,{stil:'kuyruk',elbise:1,ust:'#48B8B0',yuz:'gulus'})+cocuk(340,520,.8,{stil:'kut',sac:'#2E2A28',ust:'#6BAF5B',uzun:1,yuz:'aci'})+cocuk(460,520,.8,{arka:1,ust:'#F5C842',stil:'uzun',elbise:1})+cocuk(580,520,.8,{sort:1,bak:[8,3],yuz:'saskin',kol:[[[-40,-160],[-20,-120]],[[50,-180],[80,-210]]],bacak:[[[-26,-62],[-34,-10]],[[24,-62],[20,-10]]],ayn:[1,1]})+cocuk(700,520,.8,{yuz:'kaygi',stil:'orgu'})+cocuk(810,520,.8,{arka:1});
return[900,560,s]}});
