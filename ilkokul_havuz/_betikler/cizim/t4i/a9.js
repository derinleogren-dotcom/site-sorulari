const n=require('./z.js');const{K,C,pat,R,O,E,D,G,T,ln,rot,ok,N,N2,Z,gen}=n;
const form=(bas,yon,hf,H,ic)=>R(20,20,860,H-40,'#fff',6,4)+D(`M22,110V28Q22,22 28,22H872Q878,22 878,28V110Z`,hf,0)+ln('M20,110H880',3.5)+T(480,78,bas,38)+ic+R(56,140,788,n.sar(yon,33,720,700).length*46+34,'#FBE07A',8,3.5)+n.blok(450,157+n.sar(yon,33,720,700).length*23,yon,33,720);
n.cal('T.4.4.9',()=>({
T40:[900,440,form('RESİM YARIŞMASI FORMU','Soyadınızı büyük harflerle yazınız.','#F6CFC9',440,G(84,64,.66,N.palet))+T(60,322,'Adı Soyadı',36,'start')+R(290,268,554,90,'#fff',4,4)],
T48:[900,570,form('KURS KAYIT FORMU','Telefonunuzu başında 0 olacak biçimde, alan koduyla yazınız.','#CFE3F5',570,G(84,64,.62,G(0,0,1,N.kalem)))+T(60,368,'Yaşadığı il:',34,'start')+R(310,320,534,76,'#fff',4,4)+T(334,370,'Konya (alan kodu 332)',35,'start','#1d2b53',400)+T(60,472,'Ev telefonu:',34,'start')+R(310,424,534,76,'#fff',4,4)+T(334,474,'444 55 66',35,'start','#1d2b53',400)],
}));
