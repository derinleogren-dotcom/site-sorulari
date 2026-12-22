// KİŞİ KİTAPLIĞI — sonraki ajanlar yalnız bu başlığı okuyup kullanabilir.
//
//  const K=require('/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/kisi.js'), A=require('…/cizim/arkaplan.js');
//  const L={}; L['KOD_T01_y']=()=>[900,620, A.park({duzen:2})+K.kisi({x:300,y:560,giysi:'#EE8F3F',stil:'at',sag:{isaret:[600,300]}})];
//  K.baski(L,'/tmp/w/ciz/<iş>/png');          // [genişlik,yükseklik,svg] → 2x PNG; 3. değişken: kod süzgeci
//
// kisi({...}) → SVG metni. BÜTÜN HEDEFLER SAHNE (TUVAL) KOORDİNATIDIR; ölçek ve ayna hesabını kitaplık yapar.
//  x,y      ayakların bastığı nokta (oturan/diz çökende de zemin). s ölçek: s=1 çocuk ~430 px, yetişkin ~580 px boyundadır.
//           Aynı sahnede çocuk ve yetişkine yakın s ver (ikisi de .85 gibi); boy farkı kendiliğinden doğru çıkar.
//  yas      'cocuk' (varsayılan) | 'yetiskin' | 'yasli' (kırışık çizgileri). Yaşlıda sac:'#C9CDD1', kas:'#aaa' ver. kilo:1.15 iri yapı.
//  durus    önden: 'ayakta' 'otur'(sandalye/koltuk) 'bagdas' 'dizOn'
//           yandan (yon:1 sağa, yon:-1 sola): 'yuru' 'kos' 'oturYan' 'diz'(dik diz) 'topuk'(topuk üstü) 'comel' 'egil'
//           ayakta + yandan için govde:'yan'. otur: oturma yüksekliği (px/s; çocuk 96, yetişkin 126). eg: gövde eğimi (derece, + öne/sağa).
//           İnce ayar: hip,boyun,ayak:[[x,y],[x,y]],diz,ayakAci (yerel birim, 0,0 zemin). Yandan dizide sıra [uzak,yakın].
//  baş      bakis:[x,y] o noktaya bakar (en kolayı). Elle: don -1..1 (sola/sağa), ly -1..1 (yukarı/aşağı). egBas derece. basKay:[dx,dy].
//           bas:'yan' tam profil; varsayılan 3/4 yüz daha sevimli. arkadan:1 sırtı dönük (yalnız önden duruşlarda).
//  yuz      mutlu guler normal konus saskin uzgun aci bagir dusun zor huzur ; goz: acik asagi kapa sik
//  stil     kisa dik yan kivir kivirK kel | uzun kut kisaK at orgu topuz kuyruk ; sac, toka renk; sakal:1 biyik:1 gozluk:1
//           şapka: hasir:1, kep,bere2(+pon),kasketK,baret,kask,kaptan,asci,ortu(başörtüsü),yazma: renk ver
//  giysi    renk (üst). kol:'uzun|kisa|kolsuz' kolR; cizgi/ekose/puan: desen rengi; motif: göğüs resmi (±50 kutu); yaka:'v|gomlek'
//           alt:'pantolon|sort|etek|elbise' altR renk, etekBoy; üstüne: hirka(içlik rengi) yelek onluk palto canta(sırt) atki: renk
//           ayakkabi renk, ayakTip:'ayakkabi|bot|terlik|corap|ciplak'; tayt, corap, eldiven renk; ten; golge:false
//  KOLLAR   önden duruşta sol / sag = EKRANDAKİ sol / sağ kol. Yandan duruşta yakin / uzak (öndeki / arkadaki kol).
//           {hedef:[x,y]} el o noktaya gider | {isaret:[x,y]} o yöne parmakla gösterir | {kalem:[x,y],kalemRenk} kalem UCU o noktada
//           {yer:[dx,dy]} omza göre (yerel) | verilmezse doğal sarkar. {gizle:1} çizme.
//           el:'normal|tut|isaret|acik|avuc|kavra'  avuc: yukarı açık avuç, kavra: kenardan tutan parmaklar (masa, kutu, omuz)
//           aci: parmak yönü (0 aşağı, -90 sağa, 90 sola, 180 yukarı); bp:1 başparmağı ters çevir; ters:1 dirseği öbür yana kır; k: kol boyu çarpanı
//           nesne: elin arkasında, nesneUst: elin önünde çizilen SVG (0,0 = avuç, sahne ölçeğinde), nesneAci. kat:'arka' kol gövdenin arkasında
//           alci:1 alçılı kol; renk, kol: yalnız o kol için.
//  onunde   gövdenin önünde, kolların arkasında çizilecek SVG (iki elle taşınan kutu, kucaktaki kitap): sahne koordinatında.
//  UYARI    konsolda "el hedefe N px yetişmiyor" çıkarsa kişiyi yaklaştır, eg ver ya da hedefi değiştir. N<8 göze batmaz.
//
// nokta(o) → {bas,burun,agiz,tepe,gogus,bel,omuzSol,omuzSag,elSol,elSag,elYakin,elUzak,dirsekSol/Sag,bilekSol/Sag,diz}: başkasına hedef vermek için.
//   Burnunu tutmak: b=nokta(k).burun; sol:{hedef:[b[0]+4,b[1]+12],aci:-100}
// --- EK DURUŞ, YÜZ, GİYSİ (hepsi kisi() seçeneği) ---
//  KOL TAKIMI  kollar:'kavusuk' (kol kavuşturma) 'belde' 'arkada' (eller arkada) 'onde' (eller önde kenetli) 'kucak'; ayakta/önden ya da govde:'yan'.
//    Göğüste/yüzde iş yapan elde dirsek kabarmasın: dirsek:'asagi' (kişiye ya da tek kola): kisi({…,dirsek:'asagi',sol:{hedef:[..]},sag:{hedef:[..]}})
//  EĞİLME (yandan, yon ±1; bel kıvrılır): durus:'bukul' (hafif: çiçek sulama, küçüğe eğilme) | 'yerdenAl' (el yere değer; el x'i ≈ x+yon*60..90*s).
//    kisi({x:300,y:560,durus:'yerdenAl',yon:1,yakin:{hedef:[370,548]}})  eg ile açı, kivrim ile sırt yayı değişir (govde:'yan' duruşlarda da olur).
//    yerdenAl'da etek/elbise doğal durmaz: pantolon ya da şalvar giydir (bukul'da etek olur).
//  SIRTI DÖNÜK OTURAN  durus:'oturArka' + sandalye/bank: st=K.sanArka(x,y,s); p=K.parcalar({x,y,s,durus:'oturArka'}); st.arka+p.arka+p.govde+p.bas+st.on
//    bankArka(x,y,genişlik,s) aynı biçimde; birden çok kişi arka ile on arasına girer. Kol hedefi vermeden önündeki masaya uzanmış durur.
//  ZIPLAMA durus:'zipla' (önden kollar havada; govde:'yan',yon ile atlama), yuksek:px. KOŞMA durus:'kos'. YERDE/YATAKTA durus:'yat' 'uzunOtur' (bacak uzatmış).
//  YÜZ     yuz: mahcup kiskanc korkmus yorgun aglayan gururlu (önden ve profil); gozyasi:1 her yüze. Küskün: yuz:'kiskanc',kollar:'kavusuk',don:-.6
//  MESLEK  meslek:'doktor|hemsire|itfaiyeci|polis|zabita|asci|ciftci|postaci|isci|ogretmen|koyluKadin|koyluErkek' → kisi({x,y,s,meslek:'doktor',stil:'topuz'})
//    Yetişkin varsayılır (çocuk için yas:'cocuk'); her parçası ezilebilir (giysi, kep:null, gozluk:0, alt:'etek'). Her duruşta ve aşağıdaki işlevlerde geçerli.
//    Tek tek: alt:'salvar'; stetoskop rozet kemer kravat tulum fular capraz(çanta) serit(yansıtıcı) kusak itfaiye(kask) siperli(polis şapkası) ; hasir:2 geniş hasır.
// --- HAZIR SAHNE İŞLEVLERİ (hepsi SVG döner; a,b,o = kisi seçenekleri) ---
// yatakta(o,{gorunum:'yan'|'ust'|'otur',battaniye:renk|null,yatak:renk})  o.x yatak ortası, o.y zemin; yon:1 baş solda. En: çocuk ~490*s, yetişkin ~690*s.
//   yatakta({x:450,y:560,s:1,stil:'kut'},{gorunum:'ust',battaniye:'#D9728A'})  uyur; uyanık için goz:'acik',yuz:'normal'. 'otur': yatakta oturan hasta (kol hedefi sahne koord.).
// bebek({x,y,s,durus:'kundak'|'otur'|'emekle',giysi,yuz,elUst})   kundakta x,y ortadır, aci verilebilir
// kucakta(a,{giysi})  yetişkinin kucağında kundaklı bebek | kucakta(a,{tip:'cocuk',stil,giysi})  küçük çocuk (a ayakta: kalçada, a durus:'otur': dizinde)
// sarilCocuk(a,b)  ayakta yetişkin + beline sarılan çocuk (a.yon:1 çocuk sağda, -1 solda; b.x gerekmez)
// omzunaDokun(a,b) yetişkin a, çocuk b'nin omzuna elini koyar; x farkı ~125*s, çocuk iki yanda olabilir
// bisiklet(o,{renk,sepet}) x tekerlerin ortası, yon ±1, kask:renk | tekerlekli(o,{renk,sur:1}) önden; yon verilirse yandan
// degnekli(o,{alci:'sag'|'sol'|null}) iki koltuk değneği | bastonlu(o,{beyaz:1}) beyaz baston + koyu gözlük (kara:0 gözlüksüz); beyaz yoksa ahşap baston
//
// parcalar(o) → {arka,govde,bas,kol}: araya masa, nesne, ikinci kişi sokmak için. Masada oturan: arka+govde+bas + masa + kol.
//   Koltukta: kt=A.koltuk(x,y); kt.arka + p.arka+p.govde+p.bas + kt.on + p.kol
// saril(a,b)  a solda, b sağda; çocuklarda x farkı ~86*s. Yetişkin durus:'diz' ile çocuğa sarılır.
// ver(a,b,nesne,{yer,en,dy,cift,elA,elB})  nesne iki elin ortasında; aradaki uzaklık ~190-240*s. cift:1 dört el (sepet, koli): elA=elB='kavra'
// elele(a,b) x farkı ~110-120*s   omuzunaEl(a,b) a solda, x farkı ~110*s
//
// İPUÇLARI  Baş geniştir (~100*s): yan yana iki kişi arası en az 105*s olsun. Kişileri saç biçimi + giysi rengi + boy ile ayır.
//  Göğüs hizasında iki elle iş yaparken k:.86 dirseklerin kabarmasını azaltır. Uzaktaki kişi: küçük s ve yukarıda y.
//  Örnek sahneler: sahne_d01/s1.js, s2.js, s3.js (sınıf, soba başı, pazar, satranç, kamp, hasat, masa taşıma, süpürme).
'use strict';
// ===== 1. ÇİZİM TEMELİ =====
const K='#3b3b3b',W=2.6;let id=0;const uid=()=>'k'+(++id);
const st=(w=W,c=K)=>`stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
const D=(d,f='none',sw=W,c=K,ex='')=>`<path d="${d}" fill="${f}" ${sw?st(sw,c):''} ${ex}/>`;
const R=(x,y,w,h,f='#fff',r=0,sw=W,ex='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${sw?st(sw):''} ${ex}/>`;
const E=(x,y,a,b,f='#fff',sw=W,ex='')=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${f}" ${sw?st(sw):''} ${ex}/>`;
const O=(x,y,r,f='#fff',sw=W,ex='')=>E(x,y,r,r,f,sw,ex);
const G=(x,y,s,c)=>`<g transform="translate(${x},${y}) scale(${s})">${c}</g>`;
const T=(x,y,t,s=30,a='middle',c='#222')=>`<text x="${x}" y="${y}" font-size="${s}" text-anchor="${a}" fill="${c}" font-weight="700" font-family="DejaVu Sans">${t}</text>`;
const ln=(d,w=W,c=K)=>D(d,'none',w,c);
const rot=(a,s,x=0,y=0,k=1)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${k})">${s}</g>`;
const mir=(x,s)=>`<g transform="translate(${x},0) scale(-1,1)">${s}</g>`;
const koy=(h,k=.82)=>{if(h[0]!='#')return h;if(h.length==4)h='#'+[...h.slice(1)].map(c=>c+c).join('');return '#'+[1,3,5].map(i=>Math.max(0,Math.min(255,Math.round(parseInt(h.substr(i,2),16)*k))).toString(16).padStart(2,'0')).join('')};
const clip=(d,s)=>{const i=uid();return `<clipPath id="${i}"><path d="${d}"/></clipPath><g clip-path="url(#${i})">${s}</g>`};
// iki tonlu biçim: koyu taban + kaydırılmış açık kopya
const S=(d,f,dx=-8,dy=-4,sw=W,g)=>clip(d,D(d,g||koy(f),0)+`<g transform="translate(${dx},${dy})">${D(d,f,0)}</g>`)+D(d,'none',sw);
const rr=(x,y,w,h,r=6)=>{r=Math.min(r,w/2,h/2);return`M${x+r},${y}H${x+w-r}Q${x+w},${y} ${x+w},${y+r}V${y+h-r}Q${x+w},${y+h} ${x+w-r},${y+h}H${x+r}Q${x},${y+h} ${x},${y+h-r}V${y+r}Q${x},${y} ${x+r},${y}Z`};
const el=(x,y,a,b)=>`M${x-a},${y}A${a},${b} 0 1 1 ${x+a},${y}A${a},${b} 0 1 1 ${x-a},${y}Z`;
const RS=(x,y,w,h,f,r=4,dx=-6,dy=-4,sw=W)=>S(rr(x,y,w,h,r),f,dx,dy,sw);
const ES=(x,y,a,b,f,dx=-5,dy=-4,sw=W)=>S(el(x,y,a,b),f,dx,dy,sw);
const limb=(p,w,f)=>{const d='M'+p.map(q=>q.join(',')).join('L');return ln(d,w+5,K)+ln(d,w,f)};
const ik=(a,b,l1,l2,s)=>{let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1;const mx=(l1+l2)*.998;if(d>mx){b=[a[0]+dx/d*mx,a[1]+dy/d*mx];dx=b[0]-a[0];dy=b[1]-a[1];d=mx}
 if(d<Math.abs(l1-l2)+1)d=Math.abs(l1-l2)+1;const q=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-q*q));return{e:[a[0]+dx/d*q-s*dy/d*h,a[1]+dy/d*q+s*dx/d*h],b}};
const TEN='#F8D3AE',TK='#E8B48A',SK='#46342A',KS='#7B4B2C';
const YZ_GOZ={mahcup:'asagi',kiskanc:'yanBak',korkmus:'iri',yorgun:'yari',aglayan:'kapa',gururlu:'kapa'};
const YENI_GOZ={iri:(x,y)=>E(x,y,7.5,9.5,'#fff',2.2)+O(x,y+.5,4.4,'#2a2220',0)+O(x+1.4,y-1.2,1.4,'#fff',0),
 yari:(x,y,i,lk,ten)=>E(x,y+3,5,4.5,'#2a2220',0)+D(`M${x-7},${y-6}H${x+7}V${y+1}H${x-7}Z`,ten||TEN,0)+ln(`M${x-8},${y+1}Q${x},${y-1} ${x+8},${y+2}`,2.8)+ln(`M${x-6},${y+12}q6,4 12,0`,1.8,'#C08A62'),
 yanBak:(x,y,i,lk)=>E(x,y+1,8,6.5,'#fff',2)+O(x+(lk<0?-4:4),y+1.5,3.8,'#2a2220',0)+ln(`M${x-9},${y-3}Q${x},${y-6} ${x+9},${y-3}`,3)};
// ===== 2. BAŞ (önden, 3/4) =====
const scal=(pts,r)=>'M'+pts[0].join(',')+pts.slice(1).map(p=>`A${r},${r} 0 0 1 ${p.join(',')}`).join('')+'Z';
function bas(o){const h=o.sac||SK,hk=koy(h,.75),s=o.stil||'kisa',lk=Math.max(-1,Math.min(1,o.lk||0))*(['kut','uzun','kisaK','at','topuz','orgu','kuyruk'].includes(s)?.72:1),ly=o.ly||0,ten=o.ten||TEN,sg=lk<0?-1:1;let a='',b='';const f=lk*15,fy=ly*7;
 const ar=S; const seri=(d)=>ln(d,2,hk);
 // arka saç
 if(s=='uzun')a+=S('M-50,-20C-56,-78 56,-78 52,-20C54,20 66,52 58,92C40,100 -40,100 -58,92C-66,52 -54,20 -50,-20Z',h);
 if(s=='kut')a+=S('M-52,-16C-58,-78 58,-78 54,-16L58,34C48,50 -48,50 -58,34Z',h);
 if(s=='at'){const q=lk>0?-1:1;a+=S(`M${q*30},-46C${q*78},-66 ${q*92},-20 ${q*78},34Q${q*70},58 ${q*58},62C${q*66},28 ${q*58},-8 ${q*34},-20Z`,h,-q*6,-3)+seri(`M${q*50},-38Q${q*78},-20 ${q*68},34`)}
 if(s=='topuz')a+=ES(0,-68,22,19,h);
 if(s=='kuyruk')for(const q of[-1,1])a+=S(`M${q*42},-40C${q*60},-60 ${q*86},-48 ${q*88},-22C${q*88},-6 ${q*80},8 ${q*70},16C${q*72},0 ${q*60},-14 ${q*44},-22Z`,h,-3,-3)+O(q*47,-32,8,o.toka||'#D94B45',2.2);
 if(s=='orgu')for(const q of[-1,1]){for(const y of[18,38,58,78])a+=ES(q*(52+(y>40?3:0)),y,13-(y>60?2:0),13,h)+seri(`M${q*54-7},${y-3}Q${q*54},${y+6} ${q*54+7},${y-3}`);a+=D(`M${q*54-7},92h14l3,16h-20Z`,h,2)+O(q*54,91,7,o.toka||'#D94B45',2)}
 // boyun
 if(!o.boyunsuz)b+=D('M-15,38V66Q0,76 15,66V38Z',ten)+clip('M-15,38V66Q0,76 15,66V38Z',D(`M-20,36H20V52Q0,64 -20,54Z`,TK,0))+ln('M-15,40V64M15,40V64');
 if(!(lk>.45))b+=ES(47-lk*4,6,8,12,ten,-3,-2)+ln(`M${47-lk*4},2q5,4 0,9`,1.8,'#B97E55');
 if(!(lk<-.45))b+=ES(-47-lk*4,6,8,12,ten,3,-2)+ln(`M${-47-lk*4},2q-5,4 0,9`,1.8,'#B97E55');
 b+=S('M-47,-8C-49,30 -28,55 0,55C28,55 49,30 47,-8C47,-58 -47,-58 -47,-8Z',ten,-6,-5,W,TK);
 // yüz
 const ey=4+fy,ex=18,yz=o.yuz||'mutlu';const e1=-ex+f*(lk>0?1:.9),e2=ex+f*(lk<0?1:.9);
 const kas=(i,x,d1,d2)=>ln(`M${x-8},${ey-15+(i?d2:d1)}Q${x},${ey-20-(yz=='saskin'?8:0)} ${x+8},${ey-15+(i?d1:d2)}`,3,o.kas||hk);
 if(!o.kapali)b+=E(e1-9+(f<0?-f*.55:f*.1),ey+17,7,4.5,'#F3AF93',0)+E(e2+9-(f>0?f*.55:-f*.1),ey+17,7,4.5,'#F3AF93',0);
 const acik=(x)=>E(x,ey,5,7,'#2a2220',0)+O(x+1.8,ey-2.6,1.9,'#fff',0);
 const kapa=(x)=>ln(`M${x-7},${ey+1}Q${x},${ey+7} ${x+7},${ey+1}`,3);
 const sik=(x,q)=>ln(`M${x-7*q},${ey-6}L${x+6*q},${ey}L${x-7*q},${ey+6}`,3);
 const goz=o.goz||({aci:'sik',bagir:'sik',huzur:'kapa',...YZ_GOZ}[yz])||'acik';
 if(YENI_GOZ[goz])b+=[e1,e2].map((x,i)=>YENI_GOZ[goz](x,ey,i,lk,ten)).join('');else b+=goz=='sik'?sik(e1,1)+sik(e2,-1):goz=='kapa'?kapa(e1)+kapa(e2):goz=='asagi'?[e1,e2].map(x=>E(x,ey+3,5,5.5,'#2a2220',0)+ln(`M${x-7},${ey-1}Q${x},${ey-6} ${x+7},${ey-1}`,2.8)).join(''):acik(e1)+acik(e2);
 const kk={uzgun:[2,-5],aci:[4,-3],saskin:[-5,-5],bagir:[-2,5],dusun:[-1,-4],zor:[2,-5],mahcup:[2,-4],kiskanc:[-3,6],korkmus:[3,-7],yorgun:[4,-1],aglayan:[4,-6],gururlu:[-3,-3]}[yz]||[0,0];b+=kas(0,e1,...kk)+kas(1,e2,...kk);
 const nx=f*1.35,my=ey+27,mx=f*1.15;b+=ln(`M${nx-4},${ey+13}Q${nx+(sg*2)},${ey+18} ${nx+5},${ey+13}`,2.2,'#A8683F');
 const ag={mutlu:ln(`M${mx-12},${my-2}Q${mx},${my+10} ${mx+12},${my-2}`,2.8),guler:D(`M${mx-14},${my-4}Q${mx},${my-1} ${mx+14},${my-4}Q${mx+9},${my+13} ${mx},${my+13}Q${mx-9},${my+13} ${mx-14},${my-4}Z`,'#fff',2.4)+D(`M${mx-9},${my+7}Q${mx},${my+2} ${mx+9},${my+7}Q${mx},${my+15} ${mx-9},${my+7}Z`,'#D9685F',0),
  normal:ln(`M${mx-9},${my+2}Q${mx},${my+5} ${mx+9},${my+2}`,2.8),uzgun:ln(`M${mx-11},${my+7}Q${mx},${my-3} ${mx+11},${my+7}`,2.8),aci:D(`M${mx-12},${my+8}Q${mx},${my-9} ${mx+12},${my+8}Q${mx},${my+4} ${mx-12},${my+8}Z`,'#fff',2.4),
  saskin:E(mx,my+3,6,8,'#8E3B34',2.4),bagir:D(`M${mx-15},${my-8}Q${mx},${my-15} ${mx+15},${my-8}Q${mx+17},${my+18} ${mx},${my+20}Q${mx-17},${my+18} ${mx-15},${my-8}Z`,'#8E3B34',2.4)+E(mx,my+13,8,5,'#E0857C',0)+D(`M${mx-11},${my-7}Q${mx},${my-11} ${mx+11},${my-7}L${mx+9},${my-3}H${mx-9}Z`,'#fff',0),
  konus:D(`M${mx-9},${my-2}Q${mx},${my-6} ${mx+9},${my-2}Q${mx+6},${my+11} ${mx},${my+11}Q${mx-6},${my+11} ${mx-9},${my-2}Z`,'#8E3B34',2.4)+E(mx,my+8,4.5,2.6,'#E0857C',0),dusun:ln(`M${mx-8},${my+4}Q${mx+2},${my-1} ${mx+9},${my+2}`,2.8),zor:ln(`M${mx-10},${my+3}q5,-5 10,0t10,0`,2.8),nefes:E(mx,my+3,8,6.5,'#8E3B34',2.4),
  mahcup:ln(`M${mx-9},${my+2}Q${mx-4},${my-1} ${mx},${my+3}T${mx+9},${my}`,2.8)+E(e1-8+(f<0?-f*.55:0),ey+17,10,6,'#EE8468',0,'opacity=".6"')+E(e2+8-(f>0?f*.55:0),ey+17,10,6,'#EE8468',0,'opacity=".6"'),kiskanc:ln(`M${mx-9},${my+6}Q${mx-1},${my-3} ${mx+10},${my+4}`,2.8)+ln(`M${mx-3},${my+10}q4,2 7,0`,1.8,'#C08A62'),
  korkmus:D(`M${mx-13},${my+7}Q${mx-10},${my-5} ${mx},${my-4}Q${mx+10},${my-5} ${mx+13},${my+7}Q${mx+7},${my+4} ${mx},${my+7}Q${mx-7},${my+4} ${mx-13},${my+7}Z`,'#fff',2.4),yorgun:E(mx,my+4,5.5,4,'#8E3B34',2.4),
  aglayan:D(`M${mx-12},${my+10}Q${mx-9},${my-5} ${mx},${my-5}Q${mx+9},${my-5} ${mx+12},${my+10}Q${mx},${my+4} ${mx-12},${my+10}Z`,'#8E3B34',2.4),gururlu:ln(`M${mx-14},${my-3}Q${mx},${my+12} ${mx+14},${my-3}M${mx-17},${my-1}l4,-4M${mx+17},${my-1}l-4,-4`,2.8)}[yz=='agiz'?'bagir':yz]||'';
 if(o.sakal)b+=S('M-47,0C-50,34 -30,64 0,64C30,64 50,34 47,0C40,18 28,16 '+(f)+',18C-28,16 -40,18 -47,0Z',h);
 b+=o.biyik?D(`M${mx-22},${my+2}Q${mx-10},${my-12} ${mx},${my-6}Q${mx+10},${my-12} ${mx+22},${my+2}Q${mx+8},${my+3} ${mx},${my}Q${mx-8},${my+3} ${mx-22},${my+2}Z`,h,2.2)+(yz=='konus'?E(mx,my+8,7,5,'#8E3B34',2.2):ln(`M${mx-7},${my+7}Q${mx},${my+11} ${mx+7},${my+7}`,2.4)):ag;
 if(yz=='aglayan'||o.gozyasi)b+=[e1-3,e2+3].map(x=>D(`M${x-3.5},${ey+7}Q${x-6},${ey+20} ${x-4.5},${ey+30}Q${x},${ey+36} ${x+4.5},${ey+30}Q${x+6},${ey+20} ${x+3.5},${ey+7}Z`,'#8CCBEE',1.8,'#4F9CC8')).join('');
 if(o.maske)b+=S(`M${-44+f*.4},${ey+14}Q${f},${ey+4} ${44+f*.4},${ey+14}L${36+f*.5},${ey+42}Q${f},${ey+58} ${-36+f*.5},${ey+42}Z`,'#CFE6F2')+ln(`M${-26+f},${ey+24}Q${f},${ey+20} ${26+f},${ey+24}M${-24+f},${ey+34}Q${f},${ey+32} ${24+f},${ey+34}`,2,'#7FA6BB');
 if(o.yas=='yasli')b+=ln(`M${e1-13},${ey+4}l-6,-3M${e1-13},${ey+8}l-6,2M${e2+13},${ey+4}l6,-3M${e2+13},${ey+8}l6,2M${nx-13},${ey+17}Q${nx-19},${ey+23} ${nx-19},${ey+30}M${nx+13},${ey+17}Q${nx+19},${ey+23} ${nx+19},${ey+30}M${f-14},-27Q${f},-31 ${f+14},-27`,1.8,'#C08A62');
 if(o.gozluk)b+=O(e1,ey,12.5,'none',2.6)+O(e2,ey,12.5,'none',2.6)+ln(`M${e1+12},${ey}H${e2-12}`);
 // ön saç
 const t=-lk*3;let c='';
 const yan=Math.abs(lk)>.45?`M${-sg*52},-4C${-sg*54},14 ${-sg*50},24 ${-sg*42},28C${-sg*36},14 ${-sg*36},-4 ${-sg*30},-20L${-sg*46},-30Z`:'';
 if(s=='kisa'||s=='kasket'){if(yan&&!o.sapka)c+=S(`M${-sg*50},-20C${-sg*55},-2 ${-sg*53},10 ${-sg*47},16C${-sg*42},4 ${-sg*36},-8 ${-sg*30},-22Z`,h);c+=S('M-50,2C-58,-54 -30,-72 0,-72C34,-72 58,-52 50,2L43,-6C44,-18 40,-26 31,-32C20,-22 4,-22 -6,-34C-14,-24 -26,-20 -34,-24C-40,-18 -43,-12 -43,-4Z',h)+seri('M-6,-34C-4,-48 4,-56 16,-60M31,-32C32,-42 28,-50 22,-54M-34,-24C-36,-40 -28,-52 -18,-58')}
 if(s=='dik')c+=S('M-50,2C-56,-34 -46,-50 -38,-54L-40,-68L-24,-62L-18,-76L-4,-66L6,-78L16,-65L32,-70L34,-56L48,-52C54,-34 54,-20 50,2L43,-6C44,-18 40,-28 30,-32C10,-26 -10,-26 -30,-32C-40,-28 -43,-14 -43,-4Z',h)+seri('M-16,-58L-12,-44M8,-60L8,-46M28,-52L24,-42');
 if(s=='kivir'||s=='kivirK'){const p=[[-50,10],[-60,-8],[-58,-30],[-48,-50],[-30,-64],[-8,-72],[14,-70],[34,-62],[50,-46],[59,-26],[59,-6],[50,10],[40,-4],[42,-20],[28,-28],[12,-24],[-4,-30],[-20,-24],[-34,-28],[-42,-14],[-41,0]];if(s=='kivirK')a+=S(scal([[-52,-30],[-66,-10],[-68,14],[-62,36],[-44,46],[44,46],[62,36],[68,14],[66,-10],[52,-30]],15),h);c+=S(scal(p,13),h)+seri('M-34,-44q6,-10 14,-2M-8,-52q8,-9 14,0M18,-46q8,-8 14,2M-46,-22q4,-8 10,-4M40,-28q6,-4 8,4')}
 if(s=='at'||s=='topuz'||s=='orgu'||s=='kuyruk'||s=='kisaK'||s=='uzun'){c+=S('M-51,8C-60,-56 -30,-74 0,-73C32,-74 60,-54 51,8C46,0 44,-10 42,-18C26,-22 8,-32 -4,-46C-12,-32 -30,-22 -42,-18C-44,-10 -46,0 -51,8Z',h)+seri('M-4,-46C-2,-56 0,-64 2,-70M42,-18C38,-36 28,-50 16,-58M-42,-18C-40,-36 -32,-50 -20,-58');if(s=='uzun')c+=S('M-51,-6C-50,20 -58,46 -54,70L-42,64C-40,40 -38,10 -42,-18Z M51,-6C50,20 58,46 54,70L42,64C40,40 38,10 42,-18Z',h);if(s=='kisaK')c+=S('M-51,0C-54,16 -50,30 -42,34C-38,20 -38,0 -42,-18ZM51,0C54,16 50,30 42,34C38,20 38,0 42,-18Z',h)}
 if(s=='kut')c+=S('M-53,34C-62,-54 -34,-73 0,-73C34,-73 62,-54 53,34C44,34 40,28 40,20C42,4 42,-8 38,-18C14,-12 -14,-12 -38,-18C-42,-8 -42,4 -40,20C-40,28 -44,34 -53,34Z',h)+seri('M-22,-16C-24,-30 -20,-44 -14,-52M0,-14V-34M22,-16C24,-30 20,-44 14,-52');
 if(s=='kel')c+=S('M-50,12C-56,-14 -52,-30 -42,-36C-44,-20 -42,-6 -43,8ZM50,12C56,-14 52,-30 42,-36C44,-20 42,-6 43,8Z',h);
 if(s=='bebek')c+=ln('M-6,-44C-14,-60 8,-66 10,-54C10,-46 0,-46 2,-53M-20,-41q-2,-8 4,-12',3,h);
 if(s=='yan')c+=S('M-50,4C-58,-52 -32,-72 2,-72C36,-72 58,-50 50,4L43,-6C44,-20 40,-28 34,-34C10,-30 -14,-36 -26,-46C-28,-32 -40,-24 -43,-6Z',h)+seri('M-26,-46C-10,-42 14,-42 32,-46M-20,-56C-4,-52 14,-52 28,-56');
 b+=`<g transform="translate(${t},0)">${c}</g>`;
 if(o.toka&&s!='orgu'&&s!='kuyruk')b+=(s=='at'?O((lk>0?-1:1)*42,-40,8,o.toka,2.2):D('M26,-50q10,-10 16,2q-2,10 -10,8ZM26,-50q-12,-6 -14,6q4,8 12,4Z',o.toka,2)+O(26,-48,4,o.toka,2));
 if(o.kask)b+=S('M-56,-10C-64,-92 64,-92 56,-10Q0,-34 -56,-10Z',o.kask)+[[-26,-52,-16],[0,-60,0],[26,-52,16]].map(q=>rot(q[2],E(0,0,5,13,'#fff',2),q[0],q[1])).join('')+ln('M-50,-12L-40,40M50,-12L40,40M-40,40Q0,66 40,40',3.5,'#555');
 b+=ekler(o,lk);
 if(o.fes)b+=S('M-46,-26C-46,-84 46,-84 46,-26Q0,-44 -46,-26Z',o.fes)+ln('M-46,-30Q0,-48 46,-30',6)+ln('M-46,-30Q0,-48 46,-30',2.6,'#F5C842')+ln('M0,-74Q34,-78 44,-46',3,'#222')+O(45,-42,5,'#222',0);
 if(o.yazma)b+=S('M-56,40C-66,-20 -56,-80 0,-80C56,-80 66,-20 56,40L42,26C46,0 44,-20 34,-32Q0,-44 -34,-32C-44,-20 -46,0 -42,26Z',o.yazma)+[-30,-18,-6,6,18,30].map(x=>O(x,-31-(900-x*x)/110,4.6,'#F5C842',1.6)).join('');
 if(o.hasir==2)b+='<g transform="translate(0,5) scale(1.3,1.08)">';if(o.hasir)b+=S('M-38,-30C-42,-86 42,-86 38,-30Z','#EBC877')+D('M-39,-42Q0,-32 39,-42V-30Q0,-20 -39,-30Z','#C0504A')+S('M-78,-22C-50,-46 50,-46 78,-22C50,-10 -50,-10 -78,-22Z','#EBC877')+ln('M-60,-22Q0,-34 60,-22',2,'#B8924A');
 if(o.hasir==2)b+='</g>';
 if(o.bere)b+=S('M-54,-12C-60,-84 60,-84 54,-12Z',o.bere)+S('M-58,-28Q0,-46 58,-28V-8Q0,-26 -58,-8Z',koy(o.bere,1.15))+ES(0,-78,13,13,'#fff')+ln('M-36,-32v18M-18,-37v19M0,-38v19M18,-37v19M36,-32v18',2,'#2a3e55');
 if(o.kep)b+=S('M-54,-14C-60,-96 60,-96 54,-14Q0,-32 -54,-14Z',o.kep)+S(`M-50,-16Q0,-36 50,-16Q${40+lk*14},-2 0,-4Q${-40+lk*14},-2 -50,-16Z`,koy(o.kep,.8));
 if(o.kulaklik)b+=ln('M-52,2C-58,-86 58,-86 52,2',9)+ln('M-52,2C-58,-86 58,-86 52,2',4.5,'#5B6670')+RS(-62,-10,18,32,'#3C4654',7)+RS(44,-10,18,32,'#3C4654',7)+ln(`M-54,20Q-46,46 ${mx-18},${my+8}`,4)+ES(mx-16,my+8,7,5,'#3C4654');
 return[a,b]}
const ekler=(o,lk=0)=>{let b='';
 if(o.itfaiye){const c=o.itfaiye;b+=S('M-52,-20C-58,-92 58,-92 52,-20Q0,-36 -52,-20Z',c)+S('M-7,-82Q0,-90 7,-82L6,-34H-6Z',koy(c,1.15),-2,-2)+S(`M${-66+lk*4},-14Q${-50+lk*8},-34 ${lk*14},-32Q${50+lk*8},-34 ${66+lk*8},-14Q${lk*16},-24 ${-66+lk*4},-14Z`,koy(c,.85))+S(`M${lk*16-13},-58H${lk*16+13}V-42Q${lk*16+10},-32 ${lk*16},-28Q${lk*16-10},-32 ${lk*16-13},-42Z`,'#F5C842',-2,-2)}
 if(o.siperli){const c=o.siperli;b+=S('M-52,-34C-80,-58 -44,-84 0,-84C44,-84 80,-58 52,-34Z',c)+S('M-50,-18V-38Q0,-54 50,-38V-18Q0,-36 -50,-18Z',o.siperliBant||koy(c,.75),-4,-2)+S(`M${-44+lk*14},-20Q${lk*20},-38 ${44+lk*14},-20Q${lk*24},-4 ${-44+lk*14},-20Z`,'#1f2633')+D(`M${lk*16-8},-62L${lk*16},-66L${lk*16+8},-62V-54Q${lk*16+6},-48 ${lk*16},-45Q${lk*16-6},-48 ${lk*16-8},-54Z`,'#F5C842',2)}
 if(o.asci)b+=S('M-40,-34C-74,-50 -62,-96 -32,-90C-22,-118 22,-118 32,-90C62,-96 74,-50 40,-34Z','#fff',-6,-5,W,'#DCE2E8')+S('M-46,-18V-46Q0,-62 46,-46V-18Q0,-36 -46,-18Z','#fff',-5,-3,W,'#DCE2E8')+ln('M-18,-62V-80M16,-62V-82',2,'#9aa3aa');
 if(o.baret)b+=S('M-54,-20C-58,-94 58,-94 54,-20Q0,-38 -54,-20Z',o.baret)+S(`M${-60+lk*8},-18Q0,-40 ${60+lk*14},-18Q${lk*20},-14 ${-60+lk*8},-18Z`,koy(o.baret,.85))+ln('M-12,-76Q-16,-50 -14,-32M12,-76Q16,-50 14,-32',2.2,koy(o.baret,.6));
 if(o.kaptan)b+=S('M-50,-34C-78,-62 -40,-88 0,-88C40,-88 78,-62 50,-34Z','#fff',-6,-5,W,'#D5DCE2')+S('M-50,-18V-38Q0,-54 50,-38V-18Q0,-36 -50,-18Z','#26365A',-4,-2)+S(`M${-44+lk*14},-20Q${lk*20},-38 ${44+lk*14},-20Q${lk*24},-4 ${-44+lk*14},-20Z`,'#1f2633')+O(lk*16,-42,8,'#F5C842',2.2);
 if(o.kasketK)b+=S('M-54,-20C-66,-58 -30,-82 6,-80C44,-80 62,-52 54,-20Q0,-44 -54,-20Z',o.kasketK)+S(`M${-46+lk*22},-20Q${lk*22},-40 ${46+lk*26},-20Q${lk*30},-6 ${-46+lk*22},-20Z`,koy(o.kasketK,.8))+ln('M-40,-58Q0,-40 42,-56',2,koy(o.kasketK,.65));
 if(o.bere2)b+=S('M-55,-12C-62,-108 62,-108 55,-12Z',o.bere2)+S('M-58,-28Q0,-46 58,-28V-8Q0,-26 -58,-8Z',koy(o.bere2,.85))+(o.pon?ES(0,-90,13,13,o.pon):'')+ln('M-36,-32v18M-18,-37v19M0,-38v19M18,-37v19M36,-32v18',2,koy(o.bere2,.55));
 if(o.ortu)b+=S('M-54,40L-40,26C-30,48 -14,56 0,56C14,56 30,48 40,26L54,40C54,72 34,86 0,88C-34,86 -54,72 -54,40Z',o.ortu,-4,-5,W,koy(o.ortu,.88))+S('M-55,44C-68,-20 -58,-84 0,-84C58,-84 68,-20 55,44L40,28C47,0 46,-14 36,-24Q0,-40 -36,-24C-46,-14 -47,0 -40,28Z',o.ortu,-6,-4,W,koy(o.ortu,.88))+ln('M-36,-62Q0,-78 36,-62M-20,74Q0,64 24,76M-56,-6Q-54,20 -48,32',2,koy(o.ortu,.7));
 if(o.kara){const f=lk*15,e1=-18+f,e2=18+f;b+=D(`M${e1-14},-6H${e1+14}Q${e1+14},16 ${e1},16Q${e1-14},16 ${e1-14},-6ZM${e2-14},-6H${e2+14}Q${e2+14},16 ${e2},16Q${e2-14},16 ${e2-14},-6Z`,'#2d3138')+ln(`M${e1+13},-3H${e2-13}M${e1-14},-3L-46,-6M${e2+14},-3L46,-6`,3)}
 return b};
// ===== 3. BAŞ (arkadan) =====
function basA(o){const h=o.sac||SK,hk=koy(h,.75),s=o.stil||'kisa';let q=D('M-15,30V66Q0,74 15,66V30Z',TK)+ES(-48,6,8,12,TEN)+ES(48,6,8,12,TEN);
 if(s=='uzun')q+=S('M-52,-10C-60,-80 60,-80 52,-10C54,30 62,54 56,90C40,98 -40,98 -56,90C-62,54 -54,30 -52,-10Z',h)+ln('M-24,-40Q-32,20 -28,86M0,-50V88M24,-40Q32,20 28,86',2,hk);
 else if(s=='kut'||s=='kisaK')q+=S('M-52,-10C-60,-80 60,-80 52,-10L56,36C40,50 -40,50 -56,36Z',h)+ln('M-24,-44Q-34,0 -30,38M0,-54V40M24,-44Q34,0 30,38',2,hk);
 else if(s=='kivir')q+=S(scal([[-46,30],[-60,14],[-62,-8],[-58,-30],[-46,-50],[-28,-64],[-6,-72],[16,-70],[36,-62],[52,-46],[61,-26],[62,-4],[58,16],[44,32],[22,40],[0,42],[-24,40]],13),h)+ln('M-34,-34q8,-12 16,0M0,-44q8,-10 16,0M-20,-6q8,-12 16,0M16,-8q8,-12 16,0M-40,10q8,-10 14,0M0,20q8,-10 14,0',2,hk);
 else{q+=S('M-50,0C-58,-80 58,-80 50,0C50,26 34,44 0,44C-34,44 -50,26 -50,0Z',h)+ln('M0,-56C-10,-40 -20,-30 -36,-26M0,-56C10,-36 24,-28 38,-26M-20,20L-16,38M0,22V40M20,20L16,38',2,hk);if(s=='at')q+=S('M-10,-26C-34,0 -26,60 0,92C26,60 34,0 10,-26Z',h)+O(0,-24,10,o.toka||'#D94B45',2.4)+ln('M0,-8V70',2,hk);if(s=='orgu')q+=[-1,1].map(p=>[24,44,64].map(y=>ES(p*44,y,12,12,h)).join('')+O(p*44,80,6,o.toka||'#D94B45',2)).join('')}
 const kb=o.itfaiye||o.siperli||o.baret||o.kep||o.bere2||o.kasketK||(o.hasir&&'#EBC877')||(o.asci&&'#ffffff');if(kb)q+=S('M-55,-8C-62,-92 62,-92 55,-8Q0,6 -55,-8Z',kb)+(o.hasir||o.itfaiye||o.baret?S('M-74,-12C-50,-28 50,-28 74,-12C50,8 -50,8 -74,-12Z',kb):ln('M-54,-22Q0,-8 54,-22',2.2,koy(kb,.65)));
 const og=o.ortu||o.yazma;if(og)q+=S('M-54,20C-66,-20 -56,-82 0,-82C56,-82 66,-20 54,20C52,54 20,70 0,96C-20,70 -52,54 -54,20Z',og)+ln('M-30,30Q0,52 30,30M-12,58L0,80L12,58',2,koy(og,.7));
 return['',q]}
// ===== 4. BAŞ (tam yandan, sağa bakar) =====
function basY(o){const h=o.sac||SK,hk=koy(h,.75),s=o.stil||'kisa',ten=o.ten||TEN,yz=o.yuz||'mutlu';let a='',b='';const ser=d=>ln(d,2,hk);
 if(s=='uzun')a+=S('M-10,-60C-60,-64 -66,-10 -60,30C-58,60 -64,80 -56,94C-36,100 -14,96 -4,88C2,50 0,10 -4,-20Z',h);
 if(s=='kut')a+=S('M-10,-60C-60,-64 -64,-10 -60,36C-44,48 -14,48 0,40V-20Z',h);
 if(s=='at')a+=S('M-44,-40C-84,-58 -98,-16 -86,34Q-80,58 -68,62C-74,28 -66,-6 -46,-16Z',h,6,-3)+ser('M-60,-34Q-86,-18 -78,34')+O(-50,-30,8,o.toka||'#D94B45',2.2);
 if(s=='kel'||s=='bebek')a+=S('M-4,-52C-40,-54 -58,-30 -54,-4C-52,18 -42,34 -26,40L0,20Z',ten,0,-4,W,TK);
 if(s=='topuz')a+=ES(-48,-48,20,19,h)+ser('M-58,-52q8,-10 18,-2');
 b+=D('M-24,28V66Q-8,76 10,66V40Z',ten)+D('M-22,34Q-6,58 10,50V40Z',TK,0);
 b+=S('M-6,-52C22,-54 40,-38 41,-14C41,-8 43,-4 46,2L52,12C54,16 51,19 45,19C45,21 47,23 47,25C47,28 45,29 45,31C46,36 44,41 39,46C31,54 14,55 0,51C-20,45 -32,24 -32,0Z',ten,-6,-5,W,TK);
 const gz=o.goz||({aci:'sik',bagir:'sik',huzur:'kapa',mahcup:'asagi',yorgun:'asagi',aglayan:'kapa',gururlu:'kapa'}[yz])||'acik';
 b+=gz=='sik'?ln('M22,-3L33,3L22,8',3):gz=='kapa'?ln('M20,3Q27,9 34,3',3):gz=='asagi'?E(28,6,4,5,'#2a2220',0)+ln('M20,1Q28,-3 35,2',2.8):E(28,3,4,7,'#2a2220',0)+O(29.4,.4,1.7,'#fff',0);
 b+=ln({uzgun:'M20,-9Q28,-17 36,-17',aci:'M20,-14Q28,-14 36,-10',saskin:'M20,-18Q28,-25 36,-19',korkmus:'M20,-14Q28,-24 36,-23',aglayan:'M20,-9Q28,-17 36,-17',mahcup:'M20,-10Q28,-17 36,-16',kiskanc:'M20,-16Q29,-15 36,-7'}[yz]||'M20,-12Q28,-18 36,-13',3,o.kas||hk);
 b+=E(17,20,8,5,'#F3AF93',0);
 b+={guler:D('M45,28Q34,32 27,26Q29,40 38,40Q43,38 45,31Z','#fff',2.3),konus:D('M46,25Q36,25 34,30Q36,38 45,36Z','#8E3B34',2.3),saskin:E(39,32,5,7,'#8E3B34',2.3),bagir:D('M46,22Q32,20 30,30Q32,44 44,40Z','#8E3B34',2.3),uzgun:ln('M44,33Q37,29 31,35',2.7),normal:ln('M45,31L33,31',2.7),dusun:ln('M45,31Q38,29 32,32',2.7),mahcup:ln('M45,30Q38,33 33,30',2.7),kiskanc:ln('M45,34Q38,28 31,34',2.7),korkmus:D('M46,27Q34,24 31,35Q38,32 44,35Z','#fff',2.3),yorgun:E(40,32,4,3.5,'#8E3B34',2.3),aglayan:D('M46,26Q34,22 31,38Q38,33 44,37Z','#8E3B34',2.3)+D('M26,8Q23,20 25,30Q29,35 33,29Q34,20 31,8Z','#8CCBEE',1.8,'#4F9CC8')}[yz]||ln('M45,29Q37,36 30,29',2.7);
 if(o.sakal)b+=S('M-20,6C-22,40 0,64 24,62C38,60 47,50 45,34C36,42 24,36 22,24C10,22 0,16 -6,6Z',h);
 if(o.biyik)b+=D('M48,21C40,17 26,20 20,33C32,34 42,32 47,28Z',h,2.2);
 if(o.yas=='yasli')b+=ln('M16,3l-7,-3M16,7l-7,2M20,18Q15,26 19,34',1.8,'#C08A62');
 if(o.gozluk)b+=O(28,4,12,'none',2.6)+ln('M16,2L-8,-1');
 if(s=='kel'||s=='bebek')b+=ln('M-9,-47L-30,-6',7,ten);
 if(s=='kel')b+=S('M-34,-22C-52,-8 -46,28 -30,36C-26,24 -22,14 -16,4L-14,-16Z',h);
 else if(s=='kivir'||s=='kivirK')b+=S(scal([[-22,34],[-42,26],[-55,8],[-60,-12],[-58,-34],[-48,-54],[-30,-68],[-8,-76],[14,-74],[34,-64],[47,-46],[44,-28],[28,-26],[14,-28],[6,-14],[-6,-8],[-16,6]],13),h)+ser('M-40,-40q8,-12 16,0M-10,-54q8,-10 16,0M-42,-8q8,-12 16,0M16,-46q8,-8 14,0M-32,14q6,-8 12,0');
 else if(s=='dik')b+=S('M41,-22L52,-44L36,-48L38,-66L20,-62L10,-78L-4,-66L-20,-76L-28,-60L-46,-62L-46,-44L-60,-36L-52,-20C-54,6 -46,28 -32,36C-26,26 -22,14 -16,2C-10,-8 -2,-8 4,0L8,-20C14,-28 28,-28 41,-22Z',h);
 else{const u=['uzun','kut','at','topuz','orgu','kuyruk','kisaK'].includes(s);b+=S(u?'M41,-20C44,-46 26,-72 -6,-72C-42,-72 -62,-44 -56,-12C-54,14 -50,30 -40,36C-30,30 -24,18 -16,4C-6,-12 12,-14 24,-42C28,-32 34,-24 41,-20Z':'M42,-20C46,-44 28,-72 -4,-72C-40,-72 -60,-46 -55,-14C-53,10 -46,28 -34,38C-27,32 -22,18 -16,4C-10,-8 -2,-8 4,2L8,-16C14,-30 28,-32 42,-20Z',h)+ser('M18,-40C10,-54 -6,-60 -20,-60M-20,6C-32,-4 -42,-20 -40,-38')}
 if(s=='kisaK')b+=S('M-16,4C-26,20 -30,32 -20,38C-34,46 -56,40 -56,10L-50,-20Z',h);
 if(s=='uzun'||s=='kut'){const y=s=='uzun'?94:44;b+=D(`M8,-34C-4,-14 -2,16 0,${y-14}Q-2,${y+2} -14,${y}C-40,${y+4} -58,${y-20} -56,14C-58,-10 -54,-30 -44,-44Z`,h,0)+ln(`M8,-22C-3,-4 -2,16 0,${y-14}Q-2,${y+2} -14,${y}C-40,${y+4} -60,${y-20} -56,10`)+ser(`M-20,-20Q-28,20 -22,${y-10}M-40,-10Q-46,20 -40,${y-12}`)}
 else{b+=ES(-10,8,8,12,ten,-3,-2)+ln('M-11,4q-5,4 0,9',1.8,'#B97E55')}
 if(s=='orgu')for(const y of[30,50,70,90])b+=ES(-24,y,12-(y>80?2:0),13,h)+(y==90?O(-24,103,6.5,o.toka||'#D94B45',2):'');
 if(s=='kuyruk')b+=S('M-26,-26C-52,-40 -62,-4 -56,34C-40,30 -20,6 -18,-18Z',h)+O(-24,-22,7,o.toka||'#D94B45',2);
 b+=`<g transform="translate(-3,0)">${ekler(o,.6)}</g>`;
 return[a,b]}
// ===== 5. EL ===== bilek 0,0; parmaklar +y yönünde; başparmak +x tarafında
const EL_CIZ={
 normal:t=>D('M-9,-6C-13,5 -12,16 -7,22C-3,27 5,26 8,21C11,13 11,2 9,-6Z',t,0)+ln('M-9,-6C-13,5 -12,16 -7,22C-3,27 5,26 8,21C10,16 10,12 10,9')+S('M7,-4C16,0 19,9 16,17C12,19 9,16 8,10',t,-2,-1,2.4,t)+ln('M-3,16v8M3,16v7',1.7,'#B97E55'),
 tut:t=>D('M-9,-5C-14,2 -14,16 -7,20C0,24 11,22 13,14C15,6 13,0 9,-5Z',t,0)+ln('M-9,-4C-14,2 -14,16 -7,20C0,24 11,22 13,14C15,6 13,0 9,-4')+ln('M-12,5q8,-4 13,0M-13,11q8,-3 14,1M-10,17q6,-2 11,0',1.8,'#B97E55')+D('M10,-2C17,2 17,10 10,12C5,12 2,9 3,6',t,2.2),
 isaret:t=>limb([[-3,12],[-4,36]],8.5,t)+D('M-9,-5C-14,2 -13,14 -6,18C2,22 11,20 13,13C15,6 13,0 9,-5Z',t,0)+ln('M-9,-4C-13,1 -12,8 -9.5,13M1,20C7,20 12,18 13,13C15,6 13,0 9,-4')+ln('M1,20q-1,-6 1,-9M7,18q0,-5 1,-8',1.8,'#B97E55')+D('M11,-2C18,3 16,11 9,11C4,11 1,9 2,6',t,2.2),
 acik:t=>[[-9,-13,27,7],[-3,-5,33,7],[3.5,4,33,7],[9.5,13,27,6.5]].map(([a,b,y,w])=>limb([[a,10],[b,y]],w,t)).join('')+limb([[8,4],[21,11]],7,t)+D('M-9,-6C-14,2 -14,10 -12,15Q0,20 13,14C14,8 13,0 9,-6Z',t,0)+ln('M-9,-5C-13,2 -14,8 -12.6,14M9,-5C10,-3 11,-2 12,0'),
 avuc:t=>S('M-10,-6C-13,4 -10,14 0,18C12,21 26,18 33,10C34,6 30,4 26,6C18,8 12,4 10,-6Z',t,0,-4,2.4)+ln('M14,14Q22,13 28,8',1.7,'#B97E55'),
 kavra:t=>[-9,-3,3,9].map((a,i)=>limb([[a,6],[a*1.1,21+(i%3?3:0)]],6,t)).join('')+D('M-10,-6C-14,0 -14,8 -12,12H12C14,8 14,0 10,-6Z',t,0)+ln('M-10,-5C-14,0 -14,6 -12.4,11M10,-5C14,0 14,6 12.4,11'),
 yok:()=>''};
const TUTUS={normal:10,tut:9,isaret:9,acik:12,avuc:14,kavra:12,yok:0};
// ===== 6. İSKELET =====
const BOY={cocuk:{sh:44,sy:-292,hy:-168,hw:36,ua:62,la:58,tl:80,sl:78,aw:23,lw:30,ay:.92},yetiskin:{sh:58,sy:-440,hy:-238,hw:45,ua:90,la:84,tl:118,sl:112,aw:28,lw:37,ay:1.15}};
const kol2=(p,w,f)=>{const[a,b,c]=p,L=(u,v)=>Math.hypot(u[0]-v[0],u[1]-v[1])||1,r=(u,v,k)=>[u[0]+(v[0]-u[0])*k,u[1]+(v[1]-u[1])*k];const q=Math.min(14,L(a,b)*.45,L(b,c)*.45),m=r(b,a,q/L(a,b)),n=r(b,c,q/L(b,c));const d=`M${a}L${m}Q${b} ${n}L${c}`;return ln(d,w+5)+ln(d,w,f)};
const ONTAN={ayakta:1,otur:1,bagdas:1,dizOn:1,zipla:1,oturArka:1};
function coz(o0){const o=giydir(o0);const y0=o.yas=='yasli'||o.yas=='yetiskin'?'yetiskin':'cocuk';const b={...BOY[y0]};if(o.kilo)for(const k of['sh','hw'])b[k]*=o.kilo;o.B=b;o.s=o.s||1;
 const d=o.durus||'ayakta';o.durus=d;o.yanG=o.govde?o.govde=='yan':!ONTAN[d];o.f=o.yanG&&o.yon<0?-1:1;
 const H=b.sy-b.hy;let hip=[0,b.hy],ayak=[[-b.hw*.5,-8],[b.hw*.5,-8]],diz=null,eg=o.eg||0,ayA=[0,0],bk=1;const h=o.otur||(y0=='cocuk'?96:126);
 if(o.yanG)ayak=[[-9,-8],[10,-8]]; // [uzak,yakın]
 if(d=='yuru'){const u=y0=='cocuk'?40:58;hip=[0,b.hy+5];ayak=[[u,-11],[-u,-16]];ayA=[-10,24];eg+=2}
 if(d=='kos'){hip=[0,b.hy+4];const u=y0=='cocuk'?1:1.45;ayak=[[58*u,-34*u],[-70*u,-52*u]];ayA=[-18,60];eg+=12}
 if(d=='otur'){hip=[0,-h-12];const kx=b.hw*.62,ky=-h+6;diz=[[-kx,ky],[kx,ky]];const fy=Math.min(-8,ky+b.sl);ayak=[[-kx,fy],[kx,fy]]}
 if(d=='oturYan'){hip=[0,-h-13];const ky=-h-8;diz=[[b.tl*.86,ky],[b.tl*.94,ky+2]];const fy=Math.min(-8,ky+b.sl);ayak=[[b.tl*.86-6,fy],[b.tl*.94+8,fy]]}
 if(d=='bagdas')hip=[0,-24];
 if(d=='dizOn'){hip=[0,-b.tl*.86];diz=[[-b.hw*.55,-13],[b.hw*.55,-13]];ayak=[[-b.hw*.55,-10],[b.hw*.55,-10]]}
 if(d=='diz'){hip=[0,-b.tl-6];diz=[[-4,-15],[10,-13]];ayak=[[-b.sl*.86,-14],[-b.sl*.78,-10]];ayA=[172,168]}
 if(d=='topuk'){hip=[-b.sl*.42,-46*(b.tl/80)];diz=[[b.tl*.4,-17],[b.tl*.5,-14]];ayak=[[-b.sl*.62,-13],[-b.sl*.52,-9]];ayA=[172,168]}
 if(d=='comel'){hip=[-b.tl*.42,-b.sl*.72];ayak=[[12,-8],[-6,-8]];eg+=20}
 if(d=='egil'){hip=[-10,b.hy+4];eg+=42}
 const Bk=b.tl/80;
 if(d=='oturArka'){o.arkadan=1;hip=[0,-h-12];const kx=b.hw*.5;diz=[[-kx,-h+4],[kx,-h+4]];const fy=Math.min(-8,-h+6+b.sl);ayak=[[-kx,fy],[kx,fy]]}
 if(d=='zipla'){const z=o.yuksek||58*Bk;hip=[0,b.hy-z+14];if(o.yanG){ayak=[[52*Bk,-z-34*Bk],[-60*Bk,-z-40*Bk]];ayA=[-14,58];eg+=8}else{ayak=[[-34*Bk,-z-34*Bk],[32*Bk,-z-18*Bk]];ayA=[24,-24]}}
 if(d=='bukul'){hip=[-20*Bk,b.hy+5];eg+=o.eg==null?36:0;o.kivrim??=13*Bk}
 if(d=='yerdenAl'){hip=[-44*Bk,b.hy*(y0=='cocuk'?.8:.82)];eg+=o.eg==null?88:0;o.kivrim??=20*Bk}
 if(d=='yat'){hip=[0,-29*Bk];ayak=[[b.tl+b.sl+2,-22*Bk],[b.tl+b.sl+6,-18*Bk]];ayA=[-78,-74];o.boyun=o.boyun||[H,-31*Bk];o.bas=o.bas||'yan'}
 if(d=='uzunOtur'){hip=[0,-26*Bk];diz=[[b.tl*.96,-30*Bk],[b.tl*.98,-26*Bk]];ayak=[[b.tl+b.sl-8,-16*Bk],[b.tl+b.sl-4,-12*Bk]];ayA=[-72,-68];eg+=o.eg==null?-8:0}
 hip=o.hip||hip;if(o.ayak)ayak=o.ayak;if(o.diz)diz=o.diz;const e=eg*Math.PI/180;const boyun=o.boyun||[hip[0]-H*Math.sin(e),hip[1]+H*Math.cos(e)];
 o.w2l=p=>[(p[0]-o.x)/(o.s*o.f),(p[1]-o.y)/o.s];o.l2w=p=>[o.x+p[0]*o.s*o.f,o.y+p[1]*o.s];
 const ang=Math.atan2(boyun[0]-hip[0],hip[1]-boyun[1])*180/Math.PI,ra=ang*Math.PI/180,loc=(x,y)=>[boyun[0]+x*Math.cos(ra)-y*Math.sin(ra),boyun[1]+x*Math.sin(ra)+y*Math.cos(ra)];
 const hl=Math.hypot(hip[0]-boyun[0],hip[1]-boyun[1]);const bp=loc(0,-64);if(o.kivrim){const v=ra+.28;bp[0]=boyun[0]+58*Math.sin(v);bp[1]=boyun[1]-58*Math.cos(v)}if(d=='yat')bp[1]-=25;if(o.yanG)bp[0]+=4;if(o.basKay){bp[0]+=o.basKay[0]*o.f;bp[1]+=o.basKay[1]}
 // bakış
 let lk=o.don,ly=o.ly;const yonL=o.yanG?.85:0;
 if(o.bakis){const q=o.w2l(o.bakis);const dx=q[0]-bp[0],dy=q[1]-bp[1];lk=lk==null?Math.max(-1,Math.min(1,dx/130)):lk*o.f;ly=ly??Math.max(-.9,Math.min(1.1,dy/170))}else lk=lk==null?yonL:lk*o.f;
 const kv=(o.kivrim||0)*.45,omuz=o.yanG?[loc(8-kv,18),loc(-6-kv,18)]:[loc(-(b.sh-9),13),loc(b.sh-9,13)];
 return Object.assign(o,{hipP:hip,ayakP:ayak,dizP:diz,ayA:o.ayakAci||ayA,boyunP:boyun,ang,br:(o.egBas||0)*o.f+(d=='yat'?-80:o.kivrim?ang*.88:ang*.35),loc,hl,bp,lk,ly:ly||0,omuz})}
function kolCoz(o,i){const b=o.B,s=i?1:-1;let a=(o.yanG?(i?o.yakin??o.sag:o.uzak??o.sol):(i?o.sag:o.sol))||{};if(typeof a=='string')a={el:a};if(Array.isArray(a))a={hedef:a};if(o.durus=='oturArka'&&!Object.keys(a).length)a={_e:[s*(b.sh+9),13+b.ua*.96],_u:[s*4,13+b.ua*.86],el:'yok'};if(o.kollar&&KOLLAR[o.kollar]&&!Object.keys(a).some(k=>k!='kat'))a=KOLLAR[o.kollar](o,i,s,b);
 const p0=o.omuz[i],el0=a.kalem?'tut':a.isaret?'isaret':a.el||(a.nesne||a.hedef?'tut':'normal'),tu=TUTUS[el0]*(b.ua>70?1.12:1);let ua=b.ua*(a.k||1),la=b.la*(a.k||1),h;const Lm=ua+la+tu;
 let hd=a.hedef&&o.w2l(a.hedef);if(a.kalem){const q=o.w2l(a.kalem),v=(a.kalemAci??(q[0]*o.f<p0[0]*o.f?35:-35))/57.3;hd=[q[0]+Math.sin(v)*36/o.s*o.f,q[1]-Math.cos(v)*36/o.s];a={...a,_v:v*57.3}}
 if(a.isaret&&!hd){const q=o.w2l(a.isaret),dx=q[0]-p0[0],dy=q[1]-p0[1],d=Math.hypot(dx,dy);const m=Math.min(d*.7,Lm*(a.uzat||.86));hd=[p0[0]+dx/d*m,p0[1]+dy/d*m]}
 if(!hd&&a.yer)hd=[p0[0]+a.yer[0],p0[1]+a.yer[1]];
 if(a._e){const e=o.loc(...a._e),u=o.loc(...a._u),L=Math.hypot(u[0]-e[0],u[1]-e[1])||1,tt=Math.min(tu,L*.3);return{a,p0,e,uc:u,bil:[u[0]-(u[0]-e[0])/L*tt,u[1]-(u[1]-e[1])/L*tt],da:Math.atan2(u[1]-e[1],u[0]-e[0])*180/Math.PI-90,el:el0,ua,la}}
 if(!hd&&o.durus=='zipla')hd=o.yanG?[p0[0]+(i?-40:50)*b.tl/80,p0[1]-(i?-20:30)*b.tl/80]:[p0[0]+s*62*b.ua/62,p0[1]-70*b.ua/62];if(!hd&&(o.durus=='yat'||o.durus=='uzunOtur'))hd=[o.hipP[0]+(o.durus=='yat'?-b.tl*.35:b.tl*.45),o.hipP[1]-(o.durus=='yat'?36:22)*b.tl/80];if(!hd&&(o.durus=='bukul'||o.durus=='yerdenAl'))hd=[p0[0]+(o.durus=='bukul'?14:4),Math.min(-14,p0[1]+Lm*.96)];
 if(!hd){const v=o.durus=='yuru'?(i?26:-26):o.durus=='kos'?0:0;hd=o.durus=='kos'?(i?[p0[0]+44,p0[1]+34]:[p0[0]-34,p0[1]+58]):o.durus=='otur'||o.durus=='bagdas'?[p0[0]-s*2,Math.min(o.hipP[1]-(o.durus=='otur'?0:8),p0[1]+Lm*.93)]:o.durus=='oturYan'?[o.hipP[0]+b.tl*.5,o.hipP[1]-20]:o.yanG&&o.durus!='yuru'?[p0[0]+(i?5:9),p0[1]+Lm*.95]:o.yanG?[p0[0]+Math.sin(v/57.3)*Lm*.95,p0[1]+Math.cos(v/57.3)*Lm*.93]:[p0[0]+s*15,p0[1]+Lm*.97]}
 if(!a.hedef&&!a.yer&&!a.k&&!a.kalem&&!a.isaret&&(o.durus=='otur'||o.durus=='bagdas')){ua*=.86;la*=.86}
 if((a.dirsek||o.dirsek)=='asagi'){const sx=o.yanG?-.1:s*.16;let t=1,e;for(;t>.2;t-=.05){e=[p0[0]+sx*ua*t,p0[1]+ua*t*.97];const u=Math.hypot(hd[0]-e[0],hd[1]-e[1]);if(u<=(la+tu)*1.04&&(u>=la*.55||t<.6))break}
  if(t>.2){const L=Math.hypot(hd[0]-e[0],hd[1]-e[1])||1,tt=Math.min(tu,L*.4);return{a,p0,e,uc:hd,bil:[hd[0]-(hd[0]-e[0])/L*tt,hd[1]-(hd[1]-e[1])/L*tt],da:Math.atan2(hd[1]-e[1],hd[0]-e[0])*180/Math.PI-90,el:el0,ua,la}}}
 const dx=hd[0]-p0[0],dy=hd[1]-p0[1],d=Math.hypot(dx,dy)||1;
 if(d>Lm){const k=Math.min(1.12,d/Lm);ua*=k;la*=k;if(d>Lm*1.12+3)console.log(`!! kisi(${o.ad||''} x=${o.x|0}): ${i?'sağ/yakın':'sol/uzak'} el hedefe ${Math.round((d-Lm*1.12)*o.s)} px yetişmiyor`)}
 else if(!a.k){const k=Math.max(.8,Math.min(1,.8+.2*(d/Lm-.3)/.35));ua*=k;la*=k}
 // iki çözümden dirseği doğal olanı seç
 const L2=la+tu,c=[ik(p0,hd,ua,L2,1),ik(p0,hd,ua,L2,-1)];const puan=k=>o.yanG?k.e[1]-.55*k.e[0]:k.e[1]*.8+s*k.e[0]*.75;let k=puan(c[0])>=puan(c[1])?c[0]:c[1];if(a.ters)k=k==c[0]?c[1]:c[0];
 const L=Math.hypot(k.b[0]-k.e[0],k.b[1]-k.e[1])||1;const bil=[k.e[0]+(k.b[0]-k.e[0])*la/L,k.e[1]+(k.b[1]-k.e[1])*la/L];const da=Math.atan2(k.b[1]-k.e[1],k.b[0]-k.e[0])*180/Math.PI-90;
 return{a,p0,e:k.e,bil,uc:k.b,da,el:el0,ua,la}}
// hazır kol takımları: gövde yerelinde [dirsek],[el]
const KOLLAR={
 kavusuk:(o,i,s,b)=>o.yanG?(i?{_e:[-2,18+b.ua*.92],_u:[b.sh*.72,18+b.ua*.62],el:'tut'}:{_e:[16,18+b.ua*.9],_u:[b.sh*.8,18+b.ua*.92],el:'yok'}):i?{_e:[b.sh+3,13+b.ua*.98],_u:[-b.sh*.6,13+b.ua*.62],el:'normal'}:{_e:[-b.sh-3,13+b.ua*.98],_u:[b.sh*.72,13+b.ua*.84],el:'yok'},
 belde:(o,i,s,b)=>o.yanG?(i?{_e:[-b.sh*.8,18+b.ua*.75],_u:[4,o.hl*.86],el:'tut'}:{gizle:1}):{_e:[s*(b.sh+b.ua*.46),13+b.ua*.76],_u:[s*(b.hw-3),o.hl*.84],el:'tut'},
 arkada:(o,i,s,b)=>o.yanG?(i?{_e:[-b.sh*.5,18+b.ua*.95],_u:[-b.sh*.86,o.hl*.94],el:'tut'}:{gizle:1}):{_e:[s*(b.sh+7),13+b.ua],_u:[s*6,o.hl*.95],el:'tut',kat:'arka'},
 onde:(o,i,s,b)=>o.yanG?(i?{_e:[-4,18+b.ua*.95],_u:[b.sh*.75,o.hl*.86],el:'tut'}:{_e:[8,18+b.ua*.95],_u:[b.sh*.82,o.hl*.86],el:'tut'}):{_e:[s*(b.sh+6),13+b.ua*.98],_u:[s*4,o.hl*.96],el:'tut'},
 kucak:(o,i,s,b)=>({_e:[s*(b.sh+10),13+b.ua*1.02],_u:i?[-b.sh*.3,13+b.ua*1.22]:[b.sh*.42,13+b.ua*1.36],el:'kavra'})};
function kolCiz(o,i){const b=o.B,k=kolCoz(o,i),{a,p0,e,bil,uc,el}=k,ten=o.ten||TEN,s=i?1:-1;if(a.gizle)return'';const g=o.giysi||'#4F8FCB';const kc=a.renk||o.kolR||(o.palto?o.palto:g),kt=a.kol||o.kol||'uzun';
 const mix=(u,v,t)=>[u[0]+(v[0]-u[0])*t,u[1]+(v[1]-u[1])*t];const dik=(p,w,c)=>{const L=Math.hypot(bil[0]-e[0],bil[1]-e[1])||1,nx=-(bil[1]-e[1])/L,ny=(bil[0]-e[0])/L;return ln(`M${p[0]+nx*w},${p[1]+ny*w}L${p[0]-nx*w},${p[1]-ny*w}`,2.2,c)};
 // el açısı: varsayılan ön kolun devamı
 let ea=a.aci!=null?a.aci*o.f:k.da;const n360=((ea%360)+540)%360-180;let ty=Math.abs(Math.sin(n360/57.3))>.5?(n360<0?1:-1):(Math.abs(n360)>90?s:-s);if(o.yanG&&Math.abs(Math.sin(n360/57.3))<=.5)ty=Math.abs(n360)>90?-1:1;if(el=='avuc'){ea=a.aci!=null?a.aci*o.f:0;ty=(uc[0]-e[0])>=0?1:-1}if(a.bp)ty*=-1;
 const hk=b.ua>70?1.18:1.04;const elS=`<g transform="translate(${bil[0]},${bil[1]}) rotate(${ea}) scale(${ty*hk},${hk})">${(EL_CIZ[el]||EL_CIZ.normal)(a.eldiven||o.eldiven||ten)}</g>`;
 let r=limb([p0,e,bil],b.aw*.7,ten);
 if(a.alci){r+=limb([mix(p0,e,.75),e,mix(e,bil,.96)],b.aw*1.12,'#FBFBF8')+ln(`M${mix(e,bil,.2)}l5,6M${mix(e,bil,.5)}l5,6`,1.8,'#C9CDD1')}
 if(kt=='uzun'&&!a.alci){r+=kol2([p0,e,mix(e,bil,.9)],b.aw,kc)+dik(mix(e,bil,.8),b.aw*.5,koy(kc,.6))}
 else if(kt!='kolsuz')r+=limb([p0,mix(p0,e,.62)],b.aw+1,kc);
 if(!o.yanG&&kt!='kolsuz'&&!o.yelek&&!(o.canta&&o.arkadan))r+=ln(`M${p0}L${o.loc(s*(b.sh-17),20)}`,b.aw-1,kc);
 if(a.yalnizEl)return elS;const ns=(sv,ac)=>sv?`<g transform="translate(${uc[0]},${uc[1]}) scale(${o.f/o.s},${1/o.s}) rotate(${ac||0})">${sv}</g>`:'';
 const kalem=a.kalem?ns(D('M-4.5,-50H4.5V25L0,36L-4.5,25Z',a.kalemRenk||'#D94B45',2)+D('M-4.5,25L0,36L4.5,25Z','#F3D9B1',1.6),a._v):'';
 return r+ns(a.nesne,a.nesneAci)+kalem+elS+ns(a.nesneUst,a.nesneAci)}
function bacakCiz(o,i){const b=o.B,s=i?1:-1,ten=o.ten||TEN,alt=o.altR||'#4A5F86',kz=o.alt||'pantolon';const h=o.yanG?[o.hipP[0]+(i?0:5)+(o.kivrim?Math.abs(o.ang)*.13*b.tl/80:0),o.hipP[1]-6]:[o.hipP[0]+s*b.hw*.5,o.hipP[1]-6];if(!o.ayakP[i])return'';let kn,ft=o.ayakP[i];
 if(o.dizP)kn=o.dizP[i];else{const c=[ik(h,ft,b.tl,b.sl,1),ik(h,ft,b.tl,b.sl,-1)];const p=k=>o.yanG?k.e[0]:s*k.e[0];const k=p(c[0])>=p(c[1])?c[0]:c[1];kn=k.e;ft=k.b}
 const kis=(u,v,m)=>{const L=Math.hypot(u[0]-v[0],u[1]-v[1])||1;return[u[0]-(u[0]-v[0])/L*Math.min(m,L*.8),u[1]-(u[1]-v[1])/L*Math.min(m,L*.8)]};const son=kis(ft,kn,kz=='pantolon'?.3*b.lw+4:10);
 const f=o.yanG?1:o.durus=='otur'?s:s,ak=o.ayakkabi||'#5A6470',at=o.ayakTip||'ayakkabi',kk=koy(alt,o.yanG&&!i?.84:1);
 const sho=at=='bot'?S('M-14,-34H12L14,-10C24,-8 36,-4 36,10H-15Z',ak)+R(-17,8,55,7,koy(ak,.6),2,2.2)+ln('M-13,-24H12',2.2):at=='terlik'?D('M-14,0C-14,-8 8,-10 24,-4C34,-2 34,8 28,10H-12Z',ten)+S('M4,-9C16,-12 28,-4 30,8H2Z',ak,-3,-2)+R(-17,7,52,6,koy(ak,.7),3,2.2):at=='corap'?S('M-12,-14H10L12,-4C24,-4 32,2 30,10H-13Z',ak):at=='ciplak'?S('M-10,-14H9L12,-4C24,-3 32,2 30,10H-13Z',ten,-3,-2):S('M-14,-12H9L13,-5C25,-3 34,1 34,9H-15Z',ak)+R(-16,6,52,6,'#F4F1EA',3,2.2)+ln('M4,-7l5,6M10,-4l4,5',2,'#fff');
 const as=`<g transform="translate(${ft[0]},${ft[1]-4}) rotate(${o.ayA[i]||0}) scale(${f*b.ay},${b.ay})">${sho}</g>`;const dizOn=o.durus=='dizOn';if(o.durus=='oturArka')return limb([h,kn,son],kz=='pantolon'||kz=='salvar'?b.lw:b.lw*.62,kz=='pantolon'||kz=='salvar'?kk:ten)+`<g transform="translate(${ft[0]},${ft[1]-4}) scale(${b.ay})">`+S('M-13,-13H13C17,-6 17,4 16,8H-16C-17,4 -17,-6 -13,-13Z',ak)+R(-17,6,34,6,'#F4F1EA',3,2.2)+'</g>';
 const alc=o.bacakAlci&&(o.bacakAlci=='sag'||o.bacakAlci=='yakin')==!!i?limb([[kn[0]+(ft[0]-kn[0])*.12,kn[1]+(ft[1]-kn[1])*.12],[ft[0],ft[1]-4]],b.lw*.98,'#FBFBF8')+S(`M${ft[0]-b.lw*.48},${ft[1]-14}H${ft[0]+b.lw*.48}L${ft[0]+(f>0?b.lw*.9:b.lw*.5)},${ft[1]+6}H${ft[0]-(f>0?b.lw*.5:b.lw*.9)}Z`,'#FBFBF8',0,-3):'';if(alc)return limb([h,kn],b.lw,kk)+alc;
 if(kz=='salvar')return salvarCiz(o,i,{h,kn,son,ft,as,b,kk,alt,s,dizOn});
 if(kz=='pantolon')return (dizOn?as:'')+limb([h,kn,son],b.lw,kk)+(dizOn?'':as)+(o.durus=='otur'?ln(`M${kn[0]-9},${kn[1]-6}q9,-6 18,0`,2,koy(alt)):'');
 let r=(dizOn?as:'')+limb([h,kn,son],b.lw*.62,ten);if(o.tayt)r+=limb([h,kn,son],b.lw*.66,o.tayt);if(o.corap)r+=limb([[kn[0]+(son[0]-kn[0])*.5,kn[1]+(son[1]-kn[1])*.5],son],b.lw*.66,o.corap);if(!dizOn)r+=as;
 if(kz=='sort')r+=limb([h,[h[0]+(kn[0]-h[0])*.8,h[1]+(kn[1]-h[1])*.8]],b.lw*1.02,kk);return r}
// şalvar: ayakta tek siluet (ağı düşük), diğer duruşlarda bol iki paça
function salvarCiz(o,i,{h,kn,son,ft,as,b,kk,alt,s,dizOn}){const m=b.lw/30;
 if(o.durus=='ayakta'&&!o.yanG){if(!i)return as;const w=b.hw+3,y=o.hipP[1],a=o.ayakP,p=[a[0][0],a[1][0]],an=-26*m,r=9*m,l=-y;return as+S(`M${-w},${y-10}C${-w-20*m},${y+l*.3} ${-w-26*m},${y+l*.68} ${p[0]-r-3},${an}H${p[0]+r+2}C${p[0]+r+6},${an-14*m} -4,${an-22*m} 0,${an-26*m}C4,${an-22*m} ${p[1]-r-6},${an-14*m} ${p[1]-r-2},${an}H${p[1]+r+3}C${w+26*m},${y+l*.68} ${w+20*m},${y+l*.3} ${w},${y-10}Z`,alt)+ln(`M${-w*.5},${y+22*m}Q${-w*.8},${y+l*.45} ${p[0]-2},${an-12}M${w*.5},${y+22*m}Q${w*.8},${y+l*.45} ${p[1]+2},${an-12}M0,${y+24*m}Q-4,${y+l*.4} 0,${an-34*m}`,2,koy(alt))+p.map(x=>ln(`M${x-r-1},${an}H${x+r+1}`,6.5)+ln(`M${x-r},${an}H${x+r}`,2.6,koy(alt,.7))).join('')}
 const uf=(u,v,q)=>[u[0]+(v[0]-u[0])*q,u[1]+(v[1]-u[1])*q],L=Math.hypot(son[0]-kn[0],son[1]-kn[1])||1,nx=-(son[1]-kn[1])/L,ny=(son[0]-kn[0])/L,e=uf(kn,son,.98),g=b.lw*.68,k=b.lw*.42;
 return as+limb([h,kn],b.lw*1.42,kk)+D(`M${kn[0]+nx*g},${kn[1]+ny*g}Q${uf(kn,son,.7)[0]+nx*g},${uf(kn,son,.7)[1]+ny*g} ${e[0]+nx*k},${e[1]+ny*k}L${e[0]-nx*k},${e[1]-ny*k}Q${uf(kn,son,.7)[0]-nx*g},${uf(kn,son,.7)[1]-ny*g} ${kn[0]-nx*g},${kn[1]-ny*g}`,kk)+ln(`M${h}L${kn}`,b.lw*1.42,kk)+ln(`M${e[0]+nx*k},${e[1]+ny*k}L${e[0]-nx*k},${e[1]-ny*k}`,6)+ln(`M${e[0]+nx*k*.9},${e[1]+ny*k*.9}L${e[0]-nx*k*.9},${e[1]-ny*k*.9}`,2.6,koy(alt,.65))}
// bel kıvrımı: gövde yolunun bütün noktalarını yay boyunca kaydırır
function bukD(d,fn){const t=d.match(/[a-zA-Z]|-?\d*\.?\d+(?:e-?\d+)?/g)||[];let i=0,c='',x=0,y=0,sx=0,sy=0,qx=0,qy=0,o='';const n=()=>+t[i++],pt=(a,b)=>fn(a,b).map(v=>v.toFixed(1)).join(','),cz=(a,b,k=6)=>{const x0=x,y0=y;for(let j=1;j<=k;j++)o+='L'+pt(x0+(a-x0)*j/k,y0+(b-y0)*j/k);x=a;y=b},bz=P=>{for(let j=1;j<=8;j++){let q=P,u=j/8;while(q.length>1)q=q.slice(1).map((p,k)=>[q[k][0]+(p[0]-q[k][0])*u,q[k][1]+(p[1]-q[k][1])*u]);o+='L'+pt(...q[0])}[x,y]=P[P.length-1]};
 while(i<t.length){if(/[a-zA-Z]/.test(t[i])){c=t[i++];if(c=='Z'||c=='z'){o+='Z';x=sx;y=sy;continue}}const C=c.toUpperCase(),r=c!=C,X=r?x:0,Y=r?y:0;
  if(C=='M'){x=X+n();y=Y+n();sx=x;sy=y;o+='M'+pt(x,y);c=r?'l':'L'}else if(C=='L')cz(X+n(),Y+n());else if(C=='H')cz(X+n(),y);else if(C=='V')cz(x,Y+n());else if(C=='C')bz([[x,y],[X+n(),Y+n()],[X+n(),Y+n()],[X+n(),Y+n()]]);
  else if(C=='Q'){qx=X+n();qy=Y+n();bz([[x,y],[qx,qy],[X+n(),Y+n()]])}else if(C=='T'){qx=2*x-qx;qy=2*y-qy;bz([[x,y],[qx,qy],[X+n(),Y+n()]])}else if(C=='A'){const a=[n(),n(),n(),n(),n()];x=X+n();y=Y+n();o+=`A${a.join(' ')} `+pt(x,y)}else i++}return o}
const bukSvg=(s,fn)=>s.replace(/<rect x="([^"]+)" y="([^"]+)" width="([^"]+)" height="([^"]+)" rx="[^"]*"/g,(_,x,y,w,h)=>`<path d="M${x},${y}h${w}v${h}h${-w}Z"`).replace(/ d="([^"]+)"/g,(_,d)=>` d="${bukD(d,fn)}"`).replace(/cx="([^"]+)" cy="([^"]+)"/g,(_,x,y)=>{const p=fn(+x,+y);return`cx="${p[0]}" cy="${p[1]}"`});
// ===== MESLEK ve YÖRE GİYSİSİ ===== yalnız varsayılan verir; çağrıdaki her seçenek üstün gelir
const MESLEK={doktor:{giysi:'#8FC3DE',yaka:'gomlek',palto:'#FDFDFD',stetoskop:1,altR:'#4A5F86'},hemsire:{giysi:'#5DB7B0',yaka:'v',kol:'kisa',altR:'#5DB7B0',ayakkabi:'#F4F1EA',yakaKart:1,saat:1},
 itfaiyeci:{palto:'#34405A',serit:'#F2D83B',itfaiye:'#D6403A',altR:'#34405A',ayakTip:'bot',ayakkabi:'#2B2F36',eldiven:null},polis:{giysi:'#2F4472',altR:'#26324F',siperli:'#2F4472',rozet:1,kemer:'#1f2430',apolet:1,ayakkabi:'#22262E',yaka:'gomlek',yakaR:'#3C5488'},
 zabita:{giysi:'#A9D0EA',altR:'#3A4560',yaka:'gomlek',yakaR:'#C4E0F2',kravat:'#26324F',kep:'#26324F',rozet:1,apolet:1,kemer:'#1f2430',ayakkabi:'#22262E'},asci:{giysi:'#FDFDFD',asci:1,cift:1,fular:'#D94B45',altR:'#5A6470',onluk:null},
 ciftci:{giysi:'#D9694F',ekose:'#F0B9A0',hasir:2,tulum:'#4F78A8',altR:'#4F78A8',ayakTip:'bot',ayakkabi:'#7B5B3A'},postaci:{giysi:'#F2C230',yaka:'gomlek',yakaR:'#F8DC7A',kep:'#2F4472',altR:'#2F4472',capraz:'#8A5A34'},
 isci:{giysi:'#5B87B5',yelek:'#F0813A',serit:'#F4F1C8',baret:'#F5C842',altR:'#4A5F86',ayakTip:'bot',ayakkabi:'#8A5A34'},ogretmen:{giysi:'#FDFDFD',yaka:'gomlek',yelek:'#6E7F9E',ceket:1,kolR:'#6E7F9E',altR:'#4B5468',gozluk:1},
 koyluKadin:{giysi:'#E9C9A0',puan:'#C0504A',yelek:'#8E3B4A',sirma:'#F5C842',yazma:'#F3EAD8',alt:'salvar',altR:'#5F6FA8',ayakkabi:'#7B4B2C'},koyluErkek:{giysi:'#F7F3E8',yaka:'gomlek',yakaR:'#F7F3E8',yelek:'#5A4636',kusak:'#C0504A',kasketK:'#7A6A55',alt:'salvar',altR:'#4B4F5C',ayakkabi:'#5A3A22',biyik:1}};
const giydir=o=>{const m=MESLEK[o.meslek];if(o.meslek&&!m)console.log('!! bilinmeyen meslek:',o.meslek);if(!m)return{...o};const r={yas:'yetiskin',...m,...o};if(r.alt=='etek'&&o.alt&&r.meslek=='ogretmen')r.altR=o.altR||m.altR;return r};
function govdeCiz(o){const b=o.B,g=o.giysi||'#4F8FCB',H=o.hl,sw=b.sh,hw=b.hw,ten=o.ten||TEN,Y=o.yanG,m=sw/44;
 const tp=Y?`M${-15*m},-7C${-28*m},-2 ${-33*m},16 ${-31*m},${H*.4}L${-29*m},${H+8}Q0,${H+15} ${27*m},${H+8}L${29*m},${H*.6}C${31*m},${H*.3} ${27*m},2 ${13*m},-7Q0,5 ${-15*m},-7Z`
  :`M${-sw*.42},-8C${-sw*.8},-6 ${-sw},0 ${-sw},14L${-hw-1},${H*.7}L${-hw-3},${H+8}Q0,${H+15} ${hw+3},${H+8}L${hw+1},${H*.7}L${sw},14C${sw},0 ${sw*.8},-6 ${sw*.42},-8Q0,6 ${-sw*.42},-8Z`;
 let q=S(tp,g),ic='';const bas0=-100;
 if(o.cizgi)for(let y=16;y<H+16;y+=22)ic+=R(-90,y,180,10,o.cizgi,0,0);
 if(o.ekose){for(let y=6;y<H+16;y+=26)ic+=R(-90,y,180,8,o.ekose,0,0);for(let x=-80;x<90;x+=26)ic+=R(x,-12,8,H+40,o.ekose,0,0,'opacity=".6"')}
 if(o.puan)for(let y=10,j=0;y<H+14;y+=17,j++)for(let x=-88+(j%2)*10;x<90;x+=20)ic+=O(x,y,3.4,o.puan,0);
 if(ic)q+=clip(tp,ic)+D(tp);const yx=Y?6*m:0;
 const ark=!o.arkadan;
 if(o.yaka=='gomlek'&&ark)q+=Y?D(`M${-13*m},-8L${8*m},14L${15*m},-8L${20*m},6L${10*m},22L${-14*m},6Z`,o.yakaR||'#fff',2.2)+ln(`M${11*m},18C${16*m},40 ${15*m},70 ${15*m},${H+10}`,2):D(`M-20,-7L0,14L20,-7L26,8L10,22L0,14L-10,22L-26,8Z`,o.yakaR||'#fff',2.2)+ln(`M0,16V${H+10}`,2)+[34,58,82,108,134,160].filter(y=>y<H).map(y=>O(5,y,2.2,'#fff',1.4)).join('');
 else if(o.yaka=='v'&&ark)q+=D(`M-16,-6L${yx},24L16,-6Q0,8 -16,-6Z`,ten,2.4);
 else if(ark)q+=ln(`M${-15*m-3},-6Q${yx},12 ${15*m+3},-6`,4.5)+ln(`M${-15*m-3},-6Q${yx},12 ${15*m+3},-6`,2,koy(g,.7));
 if(o.motif&&ark)q+=G(yx,H*.42,.42*m,o.motif);
 if(o.hirka&&ark)q+=Y?clip(tp,D(`M${8*m},-10L${17*m},${H+20}H${60*m}V-10Z`,o.hirka,2.4))+D(tp):clip(tp,D(`M-15,-9L-8,${H+20}H9L15,-9Z`,o.hirka,2.4))+D(tp)+[24,48,72,96,120,144,168].filter(y=>y<H).map(y=>O(16,y,2.8,'#fff',1.5)).join('');
 if(o.yelek&&ark)q+=(Y?clip(tp,D(`M${-60*m},-12H${8*m}L${17*m},${H+20}H${-60*m}Z`,o.yelek,2.4)):clip(tp,D(`M${-sw-4},-10H-14L-6,${H+20}H${-hw-10}ZM${sw+4},-10H14L6,${H+20}H${hw+10}Z`,o.yelek,2.4)))+D(tp);
 // etek / elbise
 let et='';const kz=o.alt||'pantolon';if(kz=='etek'||kz=='elbise'){const f=kz=='elbise'?g:(o.altR||'#4A5F86');const sil=o.durus;const w=hw+3;
  if(!Y&&(sil=='ayakta')){const L=o.etekBoy||(m>1?104:62);et=S(`M${-w},${H-6}L${-w-20},${H+L}Q0,${H+L+14} ${w+20},${H+L}L${w},${H-6}Z`,f)+ln(`M${-hw*.4},${H+14}L${-hw*.6},${H+L+4}M${hw*.4},${H+14}L${hw*.6},${H+L+4}`,2,koy(f))}
  else if(!Y&&sil=='otur'){const kx=o.dizP[1][0],ky=o.dizP[1][1]-o.hipP[1];et=S(`M${-w},${H-8}C${-w-14},${H} ${-kx-26},${H+ky-4} ${-kx-22},${H+ky+26}Q0,${H+ky+38} ${kx+22},${H+ky+26}C${kx+26},${H+ky-4} ${w+14},${H} ${w},${H-8}Z`,f)+ln(`M${-kx},${H+ky+10}l-3,20M${kx},${H+ky+10}l3,20`,2,koy(f))}
  else if(!Y&&sil=='dizOn'){et=S(`M${-w},${H-8}C${-w-22},${H+20} ${-w-26},${H+b.tl*.6} ${-w-24},${H+b.tl*.72}Q0,${H+b.tl*.8} ${w+24},${H+b.tl*.72}C${w+26},${H+b.tl*.6} ${w+22},${H+20} ${w},${H-8}Z`,f)}
  else if(Y){const dp=o.dizP;if(dp){const k=[dp[1][0]-o.boyunP[0],dp[1][1]-o.boyunP[1]],hp=[o.hipP[0]-o.boyunP[0],o.hipP[1]-o.boyunP[1]],L=Math.hypot(k[0]-hp[0],k[1]-hp[1]),ux=(k[0]-hp[0])/L,uy=(k[1]-hp[1])/L,v=b.lw*.75;et=rot(-o.ang,S(`M${hp[0]-29*m},${hp[1]-14}C${hp[0]-36*m},${hp[1]+8} ${hp[0]-24*m-uy*v},${hp[1]+ux*v+6} ${k[0]-uy*v},${k[1]+ux*v+4}C${k[0]+ux*v*1.1-uy*v},${k[1]+uy*v*1.1+ux*v} ${k[0]+ux*v*1.2+uy*v},${k[1]+uy*v-ux*v} ${k[0]+uy*v+ux*4},${k[1]-ux*v}L${hp[0]+27*m},${hp[1]-14}Z`,f))}
   else{const L=o.etekBoy||(m>1?104:60),u=o.durus=='yuru'||o.durus=='kos'?14:0;et=S(`M${-29*m},${H-6}L${-40*m-u},${H+L}Q0,${H+L+12} ${40*m+u},${H+L-2}L${27*m},${H-6}Z`,f)+ln(`M-4,${H+14}L-8,${H+L+4}`,2,koy(f))}}}
 let ust='';
 if(o.palto){const p=o.palto,L=m>1?84:46,oturur=o.dizP||o.durus=='bagdas'||o.durus=='comel';const kb=oturur?14:L;const pd=Y?`M${-16*m},-8C${-30*m},-3 ${-36*m},16 ${-34*m},${H*.4}L${-38*m},${H+kb}Q0,${H+kb+10} ${36*m},${H+kb}L${32*m},${H*.6}C${34*m},${H*.3} ${29*m},2 ${14*m},-8Z`:`M${-sw*.42},-9C${-sw*.8},-7 ${-sw-2},0 ${-sw-2},14L${-hw-5},${H*.7}L${-hw-14},${H+kb}Q0,${H+kb+10} ${hw+14},${H+kb}L${hw+5},${H*.7}L${sw+2},14C${sw+2},0 ${sw*.8},-7 ${sw*.42},-9Q0,8 ${-sw*.42},-9Z`;const cx=Y?18*m:4;
  ust+=S(pd,p);if(ark)ust+=ln(`M${cx-6},8L${cx-6+(Y?4:0)},${H+kb+6}`,2.2)+[30,62,94,126,158].filter(y=>y<H+kb-14).map(y=>O(cx+4,y,3.4,koy(p,.6),1.6)).join('')+(Y?ln(`M${-6*m},${H*.86}l${20*m},-4`,2.4):ln(`M${-hw},${H*.88}h${hw*.55}M${hw*.45},${H*.88}h${hw*.55}`,2.4))+(Y?S(`M${-18*m},-10L${2*m},16L${20*m},-10L${26*m},6L${8*m},24L${-20*m},8Z`,koy(p,.9),-2,-2):S(`M-24,-10L0,14L24,-10L32,8L10,26L0,14L-10,26L-32,8Z`,koy(p,.9),-2,-2))}
 if(o.onluk&&ark){const L=o.dizP?10:(m>1?74:38);ust+=Y?S(`M${6*m},18H${28*m}L${34*m},${H+L}H${-8*m}L${-4*m},${H*.55}Z`,o.onluk)+ln(`M${6*m},20L${-2*m},-5M${-4*m},${H*.6}H${-30*m}`,4.5)+ln(`M${6*m},20L${-2*m},-5M${-4*m},${H*.6}H${-30*m}`,1.8,o.onluk):S(`M${-24*m},20H${24*m}L${hw+2},${H*.55}V${H+L}Q0,${H+L+8} ${-hw-2},${H+L}V${H*.55}Z`,o.onluk)+ln(`M${-24*m},20L-18,-6M${24*m},20L18,-6`,5)+ln(`M${-24*m},20L-18,-6M${24*m},20L18,-6`,2,o.onluk)+R(-18*m,H*.64,36*m,22*m,o.onluk,3,2)}
 if(ark){const cx=Y?16*m:0;
  if(o.tulum)ust+=(Y?S(`M${2*m},34H${27*m}L${30*m},${H+12}H${-30*m}V${H*.62}Q${-6*m},${H*.58} ${2*m},34Z`,o.tulum):S(`M${-22*m},34H${22*m}L${26*m},${H*.6}L${hw+3},${H*.68}V${H+9}Q0,${H+16} ${-hw-3},${H+9}V${H*.68}L${-26*m},${H*.6}Z`,o.tulum)+R(-13*m,H*.5,26*m,18*m,koy(o.tulum,.88),3,2))+(Y?[4]:[-1,1]).map(k=>Y?ln(`M${6*m},38L${-8*m},-5`,10)+ln(`M${6*m},38L${-8*m},-5`,5.5,o.tulum)+O(8*m,40,3.4,'#F5C842',1.8):ln(`M${k*18*m},38L${k*22*m},-4`,10)+ln(`M${k*18*m},38L${k*22*m},-4`,5.5,o.tulum)+O(k*18*m,41,3.6,'#F5C842',1.8)).join('');
  if(o.ceket)ust+=Y?'':clip(tp,S(`M${-sw*.5},-10L-3,${H*.5}L-14,${H*.4}L-30,20Z M${sw*.5},-10L3,${H*.5}L14,${H*.4}L30,20Z`,koy(o.yelek||g,.88),0,0));
  if(o.kravat)ust+=D(`M${cx-5},10H${cx+5}L${cx+3},19H${cx-3}Z`,o.kravat,2)+S(`M${cx-3},19H${cx+3}L${cx+8},${H*.6}L${cx},${H*.6+10}L${cx-8},${H*.6}Z`,o.kravat,-2,-1,2);
  if(o.fular)ust+=S(Y?`M${-17*m},-12Q0,4 ${18*m},-10L${19*m},2Q${2*m},16 ${-19*m},2Z`:`M${-22*m},-12Q0,6 ${22*m},-12L${20*m},4Q0,18 ${-20*m},4Z`,o.fular,-2,-2)+(Y?'':S('M-6,8L-12,28L0,22L10,30L6,8Z',o.fular,-2,-2));
  if(o.cift)ust+=Y?ln(`M${10*m},8L${14*m},${H+6}`,2)+[34,66,98,130].filter(y=>y<H*.8).map(y=>O(20*m,y,3,'#8A939B',1.4)).join(''):ln(`M${16*m},4L${18*m},${H+10}`,2.2)+[34,64,94,124].filter(y=>y<H*.8).map(y=>O(-9*m,y,3.2,'#8A939B',1.5)+O(9*m,y,3.2,'#8A939B',1.5)).join('');
  if(o.stetoskop){const d=Y?`M${-14*m},-6C${2*m},20 ${10*m},30 ${14*m},${H*.34}`:`M${-17*m},-8C${-26*m},30 ${-14*m},${H*.3} ${-4*m},${H*.36}C${10*m},${H*.32} ${24*m},30 ${17*m},-8M${-4*m},${H*.36}C${-4*m},${H*.52} ${8*m},${H*.56} ${16*m},${H*.46}`,e=Y?[14*m,H*.36]:[16*m,H*.45];ust+=ln(d,6.5)+ln(d,3,'#5B7FA8')+O(e[0],e[1],6*m,'#D5DBE0',2.2)+O(e[0],e[1],2.4*m,'#8A939B',0)}
  if(o.rozet)ust+=D(`M${(Y?14:19)*m-7},${H*.2}l7,-4l7,4v7q-1,7 -7,10q-6,-3 -7,-10Z`,'#F5C842',2);
  if(o.yakaKart)ust+=R((Y?8:12)*m,H*.26,15*m,18*m,'#fff',2,2)+R((Y?11:15)*m,H*.29,6*m,7*m,'#E8A877',1,0)+ln(`M${(Y?11:15)*m},${H*.26+13*m}h${9*m}`,2,'#7B8894');
  if(o.sirma&&!Y)ust+=clip(tp,ln(`M-14,-6L-6,${H+10}M14,-6L6,${H+10}`,6,o.sirma)+ln(`M-20,16L-13,${H}M20,16L13,${H}`,2,o.sirma));
  if(o.apolet&&!Y)ust+=[-1,1].map(k=>D(`M${k*sw*.5},-6L${k*sw*.92},0L${k*sw*.9},9L${k*sw*.5},3Z`,koy(o.kep||o.siperli||'#26324F',.9),2)).join('');}
 if(o.serit){const c=o.serit,k0=o.palto?(o.dizP?14:(m>1?84:46)):0,w0=60*m+20,ser=(d,w)=>ln(d,w,koy(c,.75))+ln(d,w-4,c);const ys=o.palto?[H*.42,H*.92,H+k0-14]:[H*.52,H*.8];const s0=ys.map(y=>ser(`M${-w0},${y}Q0,${y+8} ${w0},${y}`,11*m)).join('')+(o.palto||Y?'':[-1,1].map(k=>ser(`M${k*sw*.6},-8L${k*sw*.62},${H*.5}`,9*m)).join(''));
  if(o.palto){const kb=k0;ust+=clip(Y?`M${-34*m},0L${-34*m},${H*.4}L${-38*m},${H+kb}H${36*m}L${32*m},${H*.6}L${29*m},0Z`:`M${-sw-1},0L${-hw-5},${H*.7}L${-hw-13},${H+kb+6}H${hw+13}L${hw+5},${H*.7}L${sw+1},0Z`,s0)}else ust+=o.yelek&&ark?clip(tp,(Y?clip(`M${-60*m},-12H${8*m}L${17*m},${H+20}H${-60*m}Z`,s0):clip(`M${-sw-4},-10H-14L-6,${H+20}H${-hw-10}ZM${sw+4},-10H14L6,${H+20}H${hw+10}Z`,s0)))+D(tp):clip(tp,s0)+D(tp)}
 if(o.kusak)ust+=clip(tp,D(`M${-60*m},${H*.76}Q0,${H*.76+10} ${60*m},${H*.76}V${H+4}Q0,${H+13} ${-60*m},${H+4}Z`,o.kusak)+ln(`M${-60*m},${H*.86}Q0,${H*.86+10} ${60*m},${H*.86}`,2,koy(o.kusak)))+D(tp);
 if(o.kemer)ust+=clip(tp,D(`M${-60*m},${H-3}Q0,${H+5} ${60*m},${H-3}V${H+9}Q0,${H+17} ${-60*m},${H+9}Z`,o.kemer,2))+(ark?R((Y?20:0)*m-7,H-1,14,12,'#F5C842',2,2):'');
 if(o.capraz){const c=o.capraz,k=Y?`M${10*m},-4C${22*m},30 ${6*m},${H*.6} ${-12*m},${H*.8}`:`M${-sw*.6},-4L${hw*.9},${H*.86}`;ust+=ln(k,10)+ln(k,5.5,c)+G(Y?-12*m:hw*1.02,H*.98,m,S('M-26,-18H26V22Q26,30 18,30H-18Q-26,30 -26,22Z',c)+S('M-28,-20H28L24,6Q0,14 -24,6Z',koy(c,1.15),-3,-2)+R(-5,2,10,10,'#F5C842',2,2))}
 let cn='',cnA='';if(o.canta){const c=o.canta;if(Y){cnA=S(`M${-26*m},8C${-70*m},2 ${-74*m},20 ${-72*m},${H*.8}Q${-70*m},${H*.96} ${-28*m},${H*.92}Z`,c)+S(`M${-72*m},${H*.5}H${-44*m}V${H*.82}H${-72*m}Z`,koy(c,1.12),-2,-2);cn=ln(`M${-4*m},-4C${20*m},20 ${18*m},${H*.5} ${-22*m},${H*.66}`,12)+ln(`M${-4*m},-4C${20*m},20 ${18*m},${H*.5} ${-22*m},${H*.66}`,7.5,koy(c,.8))}else if(o.arkadan)cn=S(rr(-sw*.86,2,sw*1.72,H*.92,16),c)+S(rr(-sw*.6,H*.48,sw*1.2,H*.36,10),koy(c,1.12),-3,-3)+ln(`M-10,2q10,-14 20,0`,4.5);else{cnA=S(rr(-sw-13,4,sw*2+26,H*.8,18),c);cn=[-1,1].map(k=>ln(`M${k*sw*.56},-7C${k*sw*.62},20 ${k*sw*.72},${H*.4} ${k*sw*.92},${H*.56}`,11)+ln(`M${k*sw*.56},-7C${k*sw*.62},20 ${k*sw*.72},${H*.4} ${k*sw*.92},${H*.56}`,6.5,koy(c,.8))).join('')}}
 if(o.atki)ust+=Y?S(`M${-20*m},-16Q0,2 ${20*m},-16L${23*m},4Q0,18 ${-23*m},4Z`,o.atki)+S(`M${6*m},4L${20*m},2L${24*m},52L${8*m},54Z`,o.atki):S(`M${-25*m},-15Q0,3 ${25*m},-15L${27*m},5Q0,20 ${-27*m},5ZM8,9L24,5L30,62L12,66Z`,o.atki)+ln('M13,56l3,10M22,54l3,10',2);
 const B0=s=>rot(o.ang,s,...o.boyunP),bk=o.kivrim,B=bk?s=>B0(bukSvg(s,(x,y)=>{const t=y/H;return[x-bk*4*t*(1-t),y]})):B0;const etUst=o.dizP||o.durus=='bagdas';
 return{arka:B(cnA),gv:(etUst?B(q)+B0(et):(bk?B0(rot(-o.ang*.8,G(0,-H,1,et),0,H)):B(et))+B(q))+B(ust)+B(cn)}}
const bagdasCiz=o=>{const c=o.alt=='pantolon'||o.alt=='salvar'||!o.alt?(o.altR||'#4A5F86'):null,ay=o.ayakkabi||'#5A6470',k=o.B.tl/80,f=c||o.ten||TEN,w=c?(o.alt=='salvar'?40:30):22;return `<g transform="translate(${o.hipP[0]},0) scale(${k})">`+(o.alt=='sort'||o.alt=='etek'||o.alt=='elbise'?'':'')+limb([[18,-24],[76,-20],[4,-6]],w,koy(f,.92))+limb([[-18,-24],[-76,-20],[-2,-6]],w,f)+(c?'':limb([[18,-26],[62,-22]],32,o.alt=='elbise'?o.giysi:o.altR||'#4A5F86')+limb([[-18,-26],[-62,-22]],32,o.alt=='elbise'?o.giysi:o.altR||'#4A5F86'))+S('M-8,-18C10,-22 36,-16 40,2H-6Z',ay,-2,-2)+S('M8,-15C-10,-20 -36,-14 -40,4H6Z',ay,-2,-2)+'</g>'};
// ===== 7. KİŞİ =====
// parcalar(o) → {arka, govde, bas, kol} (dünya koordinatında; araya nesne/kişi sokmak için)
function parcalar(o0){const o=coz(o0);const w=s=>s?`<g transform="translate(${o.x},${o.y}) scale(${o.s*o.f},${o.s})">${s}</g>`:'';
 const lkO={...o,lk:o.lk,ly:o.ly};const hd=(o.bas=='yan'?basY:o.arkadan?basA:bas)(lkO);const br=o.br;const hk=s=>s?`<g transform="translate(${o.bp[0]},${o.bp[1]}) rotate(${br})">${s}</g>`:'';
 const kat=i=>{if(o.durus=='oturArka')return'arka';const a=o.yanG?(i?o.yakin??o.sag:o.uzak??o.sol):(i?o.sag:o.sol);const kt=o.kollar&&KOLLAR[o.kollar]&&!a&&KOLLAR[o.kollar](o,i,i?1:-1,o.B).kat;return a?.kat||kt||(o.yanG&&!i?'arka':'on')};
 const g=govdeCiz(o);const bac=o.durus=='bagdas'?'':bacakCiz(o,0)+(o.araBacak||'')+bacakCiz(o,1);const ark=[0,1].filter(i=>kat(i)=='arka').map(i=>kolCiz(o,i)).join(''),on=[0,1].filter(i=>kat(i)=='on').map(i=>kolCiz(o,i)).join('');
 const gol=o.golge===false?'':E(o.durus=='bagdas'?0:(o.durus=='oturYan'?o.B.tl*.6:o.durus=='yuru'||o.durus=='kos'?0:4),1,(o.durus=='bagdas'?100:o.durus=='yuru'||o.durus=='kos'||o.durus=='diz'||o.durus=='topuk'?74:54)*(o.B.tl/80),8,'#000',0,'opacity=".14"');
 const kvB=o.arkadan&&['uzun','at','orgu','kut'].includes(o.stil);
 const gvd=o.arkadan?g.gv+(o.canta?'':''):g.gv;const dz=o.durus=='bagdas'?bagdasCiz(o):'';
 return{o,arka:w(gol+(o.arkadan?'':hk(hd[0]))+g.arka+ark),govde:w((o.dizP&&o.durus!='oturArka'&&o.alt!='etek'&&o.alt!='elbise'?gvd+bac:bac+gvd)+dz),bas:w(hk(hd[1])),kol:w(on)}}
const kisi=o=>{const p=parcalar(o);return p.arka+p.govde+p.bas+(o.onunde||'')+p.kol};
// nokta(o) → kişinin dünya koordinatındaki önemli noktaları (nesne yerleştirmek, başkasına hedef vermek için)
const nokta=o0=>{const o=coz(o0),k=[kolCoz(o,0),kolCoz(o,1)],q=o.l2w;return{bas:q(o.bp),burun:q([o.bp[0]+(o.lk||0)*20,o.bp[1]+17]),agiz:q([o.bp[0]+(o.lk||0)*15,o.bp[1]+32]),tepe:q([o.bp[0],o.bp[1]-74]),omuzSol:q(o.omuz[0]),omuzSag:q(o.omuz[1]),gogus:q(o.loc(0,o.hl*.45)),bel:q(o.hipP),elSol:q(k[0].uc),elSag:q(k[1].uc),elUzak:q(k[0].uc),elYakin:q(k[1].uc),dirsekSol:q(k[0].e),dirsekSag:q(k[1].e),bilekSol:q(k[0].bil),bilekSag:q(k[1].bil),diz:o.dizP&&q(o.dizP[1]),olcek:o.s}};

// ===== 8. ETKİLEŞİM ===== (a solda, b sağda; ikisi de kisi() seçenekleri)
const birlestir=(a,x)=>({...a,...x});
// saril: karşılıklı sarılma. Çocuk–yetişkin için yetişkini durus:'diz' yap.
function saril(a,b){const s1=a.s||1,s2=b.s||1;const A={yuz:'huzur',govde:'yan',yon:1,basKay:[-13,0],egBas:7,...a},B={yuz:'huzur',govde:'yan',yon:-1,basKay:[13,0],egBas:-7,...b};
 const nA=nokta(A),nB=nokta(B);A.yakin={hedef:[nB.omuzSag[0]+20*s2,nB.gogus[1]-16*s2],el:'acik',aci:-80};B.yakin={hedef:[nA.omuzSag[0]-20*s1,nA.gogus[1]+18*s1],el:'acik',aci:80};A.uzak=B.uzak={gizle:1};
 const p=parcalar(A),q=parcalar(B);return q.arka+p.arka+q.govde+p.govde+q.bas+p.bas+q.kol+p.kol}
// ver: a, b'ye nesneyi uzatır; nesne iki elin arasında. yer verilmezse iki göğsün ortası.
function ver(a,b,nesne,o={}){const A={govde:'yan',yon:1,...a},B={govde:'yan',yon:-1,...b};const nA=nokta(A),nB=nokta(B);const m=o.yer||[(nA.gogus[0]+nB.gogus[0])/2,(nA.gogus[1]+nB.gogus[1])/2+10];const w=o.en??40;
 A.yakin={hedef:[m[0]-w/2,m[1]+(o.dy||0)],el:o.elA||'tut',...A.yakin};B.yakin={hedef:[m[0]+w/2,m[1]+(o.dy||0)+(o.elB?0:12)],el:o.elB||'avuc',...B.yakin};A.uzak=A.uzak||(o.cift?{hedef:[m[0]-w/2+8,m[1]+6],el:'tut'}:{});B.uzak=B.uzak||(o.cift?{hedef:[m[0]+w/2-8,m[1]+6],el:'tut'}:{});
 const p=parcalar(A),q=parcalar(B);return p.arka+q.arka+p.govde+p.bas+q.govde+q.bas+`<g transform="translate(${m})">${nesne}</g>`+p.kol+q.kol}
// elele: yan yana duran iki kişinin bitişik elleri birleşir (ayakta önden ya da aynı yöne yürürken)
function elele(a,b){const nA=nokta(a),nB=nokta(b),yk=[nA.elSag[1],nB.elSol[1]],kr=yk[0]<yk[1]-14?.3:yk[1]<yk[0]-14?.7:.5,m=[nA.omuzSag[0]+(nB.omuzSol[0]-nA.omuzSag[0])*kr,Math.min(...yk)*.55+Math.max(...yk)*.45-4];const A={...a,sag:{hedef:[m[0]-3,m[1]],el:'tut'}},B={...b,sol:{hedef:[m[0]+3,m[1]],el:'tut'}};if(A.durus=='yuru'){A[A.yon<0?'uzak':'yakin']=A.sag;B[B.yon<0?'yakin':'uzak']={...B.sol,kat:'on'}}return kisi(A)+kisi(B)}
// omuzunaEl: a, b'nin omzuna elini koyar (teselli, dostluk). İkisi de önden; a solda.
function omuzunaEl(a,b){const n=nokta(b);const p=parcalar({...a,sag:{hedef:[n.omuzSag[0]+2*(b.s||1),n.omuzSag[1]-2],el:'kavra',aci:0,kat:'arka'}}),q=parcalar(b),r=nokta(b);
 const A={...a,sag:{hedef:[r.omuzSol[0]+4*(b.s||1),r.omuzSol[1]-6*(b.s||1)],el:'kavra',aci:-20}};const pa=parcalar(A);return pa.arka+pa.govde+pa.bas+kisi(b)+pa.kol}
// ===== 8b. HAZIR SAHNE PARÇALARI =====
const yerel=(o,s)=>`<g transform="translate(${o.x},${o.y}) scale(${(o.s||1)*(o.yon<0?-1:1)},${o.s||1})">${s}</g>`;
const yetMi=o=>o.yas=='yetiskin'||o.yas=='yasli'||(!!o.meslek&&!o.yas);
// yatakta: yatak + kişi. o.y = zemin, o.x = yatağın ortası. yon:1 baş solda, -1 baş sağda.
function yatakta(o0,k={}){const o={yuz:'huzur',ayakTip:'corap',ayakkabi:'#EDEFF2',golge:false,...o0},s=o.s||1,Y=yetMi(o),q=Y?1.45:1,U=Y?1.32:1,yt=k.yukseklik||84,g=k.gorunum||'yan',bt=k.battaniye===undefined?'#6E9BC8':k.battaniye,yr=k.yatak||'#B97F48';
 const sol=-(Y?345:235),sag=Y?300:210,des=(d,c)=>clip(d,[...Array(12)].map((_,i)=>R(sol+i*70*q-8,-300,16,420,koy(c,.88),0,0)).join(''));const ay=(x,h,t)=>RS(x-9,-h,18,h,yr,3)+(t||'');
 const bas0=o.yon<0?-1:1,E0={x:o.x,y:o.y,s,yon:bas0};
 if(g=='ust'){const d=(Y?186:150);// hafif üstten: yüz bize dönük, yatağın üst yüzü görünür
  const yA=-yt-d*.72,yO=-yt+4,ust=`M${sol+16},${yA}H${sag-6}L${sag+8},${yO}H${sol}Z`;
  let r=E(0,2,(sag-sol)/2+20,9,'#000',0,'opacity=".14"')+RS(sol-20,yA-58,24,-yA+58,yr,5)+S(ust,'#FBFBFB',0,-3)+RS(sol,yO,sag-sol+8,26,'#EFF1F3',4)+RS(sol-8,yO+22,sag-sol+20,22,yr,3)+RS(sag-8,yA+24,22,-yA-24,yr,5);
  r+=S(`M${sol+20},${yA+16}Q${sol+60*U},${yA+4} ${sol+112*U},${yA+16}Q${sol+122*U},${(yA+yO)/2} ${sol+108*U},${yO-12}Q${sol+56*U},${yO-2} ${sol+12},${yO-12}Q${sol+2},${(yA+yO)/2} ${sol+20},${yA+16}Z`,'#fff',-5,-5,W,'#DCE3EA');
  const boy=Y?574:426,hx=sol+72*U+0;const ff=kisi({...o,x:0,y:0,s:1,yon:1,egBas:(o.egBas||0)+8,sol:k.kolUst?{yer:[26,78*q*.9],el:'normal'}:{kat:'arka'},don:o.don??.25});
  r+=rot(-90,ff,hx+(Y?505:356),(yA+yO)/2+2);
  if(bt){const bx=hx+(Y?122:106),p=`M${bx},${yA+4}C${bx-12},${yA+d*.25} ${bx+10},${yA+d*.5} ${bx-6},${yO+34}C${bx+90},${yO+44} ${sag-120},${yO+30} ${sag+4},${yO+38}Q${sag+12},${yO-20} ${sag-8},${yA+2}Q${(bx+sag)/2},${yA-14} ${bx},${yA+4}Z`;r+=S(p,bt,-5,-6)+(k.desen===0?'':clip(p,[...Array(8)].map((_,i)=>ln(`M${bx+50+i*62},${yA-20}q-14,${d*.5} 4,${d+60}`,7,koy(bt,1.18))).join('')))+D(p)+S(`M${bx},${yA+4}C${bx-12},${yA+d*.25} ${bx+10},${yA+d*.5} ${bx-6},${yO+34}L${bx+26},${yO+37}C${bx+38},${yA+d*.5} ${bx+18},${yA+d*.25} ${bx+30},${yA}Z`,'#fff',-3,0,W,'#DCE3EA')+ln(`M${bx+70},${(yA+yO)/2-24}Q${(bx+sag)/2},${(yA+yO)/2-40} ${sag-60},${(yA+yO)/2-14}`,2.2,koy(bt,.7))}
  return yerel(E0,r)}
 const otr=g=='otur',px=otr?sol+92*U:sol+(Y?362:252),pk={...o,durus:otr?'uzunOtur':'yat',x:o.x+px*s*bas0,y:o.y-yt*s,s,yon:bas0};if(otr&&o0.yuz==null)pk.yuz='mutlu';if(otr)pk.eg=o.eg??-14;
 const p=parcalar(pk);let r=E(0,2,(sag-sol)/2+20,9,'#000',0,'opacity=".14"')+RS(sol-22,-yt-(otr?120*U:92),24,yt+(otr?120*U:92),yr,5)+RS(sag-2,-yt-34,20,yt+34,yr,5)+RS(sol,-yt,sag-sol,36,'#FBFBFB',9)+RS(sol-4,-yt+32,sag-sol+8,24,yr,3);
 r+=otr?S(`M${sol+4},${-yt-4}C${sol-2},${-yt-60*U} ${sol+2},${-yt-112*U} ${sol+22},${-yt-116*U}C${sol+44*U},${-yt-112*U} ${sol+58*U},${-yt-40} ${sol+64*U},${-yt-2}Z`,'#fff',-5,-4,W,'#DCE3EA'):S(`M${sol+8},${-yt+2}C${sol-2},${-yt-24} ${sol+20},${-yt-34} ${sol+60*U},${-yt-28}C${sol+104*U},${-yt-32} ${sol+128*U},${-yt-20} ${sol+118*U},${-yt+2}Z`,'#fff',-5,-4,W,'#DCE3EA');
 let b='';if(bt){const L=otr?px+4*U:px-(Y?96:52),t=(Y?120:79)*2,fx=px+(Y?232:158),h0=(otr?58:72)*U,u=`M${L},${-yt-h0}C${L+60*U},${-yt-h0-4} ${px+60*U},${-yt-(otr?62:72)*U} ${fx-60*U},${-yt-(otr?48:62)*U}C${fx-30*U},${-yt-(otr?46:60)*U} ${fx-18*U},${-yt-70*U} ${fx+4},${-yt-66*U}C${fx+24*U},${-yt-60*U} ${fx+26*U},${-yt-20} ${Math.min(sag-6,fx+34*U)},${-yt+20}Q${(L+fx)/2},${-yt+34} ${L-14},${-yt+22}C${L-20},${-yt-16} ${L-14},${-yt-h0+12} ${L},${-yt-h0}Z`;b=S(u,bt,-5,-6)+(k.desen===0?'':des(u,bt)+D(u))+D(`M${L},${-yt-h0}C${L-14},${-yt-h0+12} ${L-20},${-yt-16} ${L-14},${-yt+22}L${L+10},${-yt+25}C${L+6},${-yt-16} ${L+12},${-yt-h0+16} ${L+24},${-yt-h0-1}Z`,'#fff',2.4)}
 return yerel(E0,r)+p.arka+p.govde+p.bas+yerel(E0,b)+p.kol}
// bebek: 'kundak' (x,y=ortası, aci) | 'otur' | 'emekle' (x,y=zemin)
function bebek(o={}){const c=o.giysi||'#F3B7C0',t=o.ten||TEN,d=o.durus||'kundak',yz=o.yuz||(d=='kundak'?'huzur':'guler');const h=bas({stil:'bebek',sac:o.sac||KS,yuz:yz,lk:o.don??(d=='emekle'?.7:.15),ly:o.ly||0,ten:t,boyunsuz:1,...(o.sapka?{bere2:o.sapka}:{})}).join('');let r='';
 if(d=='kundak'){r=S('M-52,-34C-22,-44 40,-34 78,-14C96,-2 94,16 74,22C36,36 -24,40 -54,34C-84,28 -86,-24 -52,-34Z',c)+G(-46,-1,.56,rot(-68+(o.basAci||0),h))+S('M-34,-37C-6,-42 44,-34 78,-14C96,-2 94,16 74,22C36,36 0,40 -34,38C-12,18 -10,-14 -34,-37Z',c,-3,-5)+ln('M-10,30C10,16 34,-6 40,-30M22,30C40,20 56,2 62,-20',2.2,koy(c,.72));r=rot(o.aci||0,r)}
 if(d=='otur')r=(o.golge===false?'':E(0,1,56,7,'#000',0,'opacity=".14"'))+[-1,1].map(k=>limb([[k*18,-16],[k*46,-12]],22,c)+ES(k*56,-14,9,13,t,-2,-2)).join('')+S('M-26,-74C-42,-50 -42,-6 -28,-2Q0,6 28,-2C42,-6 42,-50 26,-74Q0,-64 -26,-74Z',c)+O(0,-46,2.6,'#fff',1.5)+O(0,-28,2.6,'#fff',1.5)+[-1,1].map(k=>limb([[k*26,-62],[k*42,-42],[k*(o.elUst?50:34),o.elUst?-74:-26]],14,c)+O(k*(o.elUst?51:32),o.elUst?-81:-21,8,t,2.2)).join('')+G(0,-104,.72,h);
 if(d=='emekle')r=(o.golge===false?'':E(0,1,74,7,'#000',0,'opacity=".14"'))+limb([[36,-52],[46,-28],[50,-8]],15,koy(c,.86))+O(54,-6,8,t,2.2)+limb([[-34,-44],[-12,-14],[-46,-9]],22,koy(c,.86))+S('M-52,-62C-34,-80 10,-74 40,-78C58,-74 58,-48 42,-40C16,-32 -18,-26 -40,-26C-66,-26 -68,-50 -52,-62Z',c)+limb([[-40,-42],[-26,-14],[-62,-9]],23,c)+ES(-72,-9,11,8,t,-2,-2)+limb([[32,-58],[28,-32],[30,-10]],15,c)+O(33,-6,8.5,t,2.2)+G(66,-92,.7,rot(6,h));
 return`<g transform="translate(${o.x||0},${o.y||0}) scale(${(o.s||1)*(o.yon<0?-1:1)},${o.s||1})">${r}</g>`}
// kucakta: a yetişkin (önden). b.durus yoksa kundaklı bebek; {tip:'cocuk'} küçük çocuk (ayakta: kalçada, otur: dizde)
function kucakta(a0,b={}){const a={yas:'yetiskin',ly:.55,don:-.3,...a0},s=a.s||1,o=coz(a);
 if(b.tip!='cocuk'){const p=o.l2w(o.loc(15,o.B.ua*.92));const{tip,...bb}=b;return kisi({...a,kollar:'kucak',onunde:bebek({s:s*.9,aci:5,...bb,x:p[0],y:p[1]})})}
 const ot=o.durus=='otur',cs=b.s||(ot?.6:.7)*s,{tip,...bb}=b,h=o.l2w(o.hipP);const c={durus:'otur',golge:false,otur:96,...bb,s:cs,x:ot?a.x+4*s:a.x+40*s,y:h[1]+(ot?-22*s:-14*s)+(108)*cs};if(!b.sol)c.sol=ot?undefined:{gizle:1};
 const t=nokta(c),A={ly:.2,...a,don:a0.don??.35,sag:{dirsek:'asagi',hedef:ot?[t.bel[0]+4*s,t.bel[1]-12*cs]:[t.bel[0]+20*cs,t.bel[1]-26*cs],el:'kavra',aci:60,...a0.sag},sol:{dirsek:'asagi',hedef:ot?[t.bel[0]-8*s,t.bel[1]-4*cs]:[t.bel[0]+2*cs,t.bel[1]+16*cs],el:'kavra',aci:-80,...a0.sol}};
 const p=parcalar(ot?A:{...A,sol:{gizle:1}}),k2=ot?p.kol:parcalar({...A,sag:{gizle:1}}).kol;return p.arka+p.govde+p.bas+(ot?'':p.kol)+kisi(c)+k2}
// sarilCocuk: ayakta yetişkin (a, solda) beline sarılan çocuğa (b, sağda) sarılır. b.x verilmezse yerini kendi bulur. a.yon:-1 → yetişkin sağda.
function sarilCocuk(a,b){const s=a.s||1,y=a.yon<0?-1:1;const A={yas:'yetiskin',yuz:'huzur',govde:'yan',...a,yon:y,durus:'bukul',eg:a.eg??15,kivrim:a.kivrim??12},B={yuz:'huzur',govde:'yan',s,...b,yon:-y};B.y=b.y??a.y;B.x=b.x??a.x+y*95*s;B.basKay=b.basKay||[y*7,0];B.egBas=b.egBas??-5*y*1;
 const n=nokta(A),m=nokta(B);A.yakin={hedef:[m.gogus[0]+y*20*s,m.gogus[1]-14*s],el:'acik',aci:-55*1,...a.yakin};A.uzak={gizle:1};B.yakin={hedef:[n.bel[0]-y*8*s,m.omuzSag[1]+34*s],el:'acik',aci:-80,...b.yakin};B.uzak={gizle:1};
 const p=parcalar(A),q=parcalar(B);return p.arka+q.arka+p.govde+q.govde+q.bas+p.bas+q.kol+p.kol}
// omzunaDokun: yetişkin (a) yanındaki çocuğun (b) omzuna elini koyar, ona bakar; çocuk iki yanda da olabilir.
function omzunaDokun(a,b){const sg=b.x>a.x?1:-1,n=nokta(b),bs=b.s||1,om=sg>0?n.omuzSag:n.omuzSol;const el={hedef:[(sg>0?n.omuzSol:n.omuzSag)[0]+sg*2*bs,om[1]-6*bs],el:'kavra',aci:-24*sg,...a.el};const A={yas:'yetiskin',eg:sg*4,bakis:n.bas,...a};A[sg>0?'sag':'sol']=el;delete A.el;const B={bakis:nokta(A).bas,...b};const p=parcalar(A);const ek=parcalar({...A,[sg>0?'sol':'sag']:{gizle:1},[sg>0?'sag':'sol']:{...el,yalnizEl:1}}).kol;return p.arka+p.govde+p.bas+p.kol+kisi(B)+ek}
// bisiklet: o.y zemin, o.x iki tekerin ortası. yon ±1. {renk, sepet, kask kişide}
function bisiklet(o0,k={}){const Y=yetMi(o0),q=Y?1.42:1,s=o0.s||1,c=k.renk||'#D94B45',yn=o0.yon<0?-1:1;const V=([x,y])=>[x*q,y*q],arka=[-90,-60],on=[94,-60],pd=[-2,-56],se=[-34,-140],gd=[60,-164],kd=[66,-142];const M=(...p)=>'M'+p.map(a=>a.join(',')).join('L');
 const tk=([x,y])=>O(x,y,58,'none',9)+O(x,y,58,'none',4,'')+O(x,y,52,'none',2)+ln([0,45,90,135].map(a=>{const u=Math.cos(a/57.3)*51,v=Math.sin(a/57.3)*51;return`M${x-u},${y-v}L${x+u},${y+v}`}).join(''),1.6,'#9AA3AA')+O(x,y,6,'#C9CDD1',2);const bo=(d,w=6.5)=>ln(d,w+5)+ln(d,w,c);
 const P1=[pd[0]+17,pd[1]+15],P0=[pd[0]-17,pd[1]-15];let bk=tk(arka)+tk(on)+bo(M(arka,pd))+bo(M(arka,[-28,-122]))+bo(M(pd,se))+bo(M([-28,-124],kd))+bo(M(pd,[70,-126]))+bo(M(on,[74,-120],kd))+ln(M(kd,gd),7)+ln(M(kd,gd),3,'#C9CDD1')+ln(`M${gd}q10,-8 20,-2`,8,'#333')+S('M-60,-148C-50,-154 -28,-150 -14,-146Q-10,-140 -22,-139C-34,-138 -46,-134 -56,-136Q-64,-142 -60,-148Z','#4A3A32')+O(pd[0],pd[1],15,'#C9CDD1',2.4)+ln(M(P0,P1),5)+ln(`M${P0[0]-9},${P0[1]}h18M${P1[0]-9},${P1[1]}h18`,6)+ln('M-128,-104Q-90,-142 -46,-108',4,koy(c,.7))+(k.sepet?S('M82,-172H130L122,-132H90Z','#D9A860')+ln('M84,-160H128M87,-146H125M98,-172L102,-132M114,-172L110,-132',1.8,'#8A5A34'):'');
 const o={eg:20,yuz:'guler',...o0,s,yon:yn,durus:'ayakta',govde:'yan',hip:[-34*q,Y?-222:-160],ayak:[[P0[0]*q-4,P0[1]*q-10],[P1[0]*q-4,P1[1]*q-10]],ayakAci:[0,0],golge:false,araBacak:G(0,0,q,bk)};
 const w=p=>[o.x+p[0]*q*s*yn,o.y+p[1]*q*s];const el={hedef:w([gd[0]+12,gd[1]-4]),el:'tut'};o.yakin=o0.yakin||el;o.uzak=o0.uzak||{...el,hedef:w([gd[0]+17,gd[1]-5])};
 return yerel({...o},E(0,1,150*q,8,'#000',0,'opacity=".14"'))+kisi(o)}
// tekerlekli: tekerlekli sandalyede oturan. Önden: durus:'otur' (varsayılan); yandan: durus:'oturYan', yon ±1. {renk, sur:1 el tekerde}
function tekerlekli(o0,k={}){const Y=yetMi(o0),q=Y?1.32:1,s=o0.s||1,c=k.renk||'#3E6FA8',yan=o0.durus=='oturYan'||!!o0.yon,h=o0.otur||(Y?126:96),b=BOY[Y?'yetiskin':'cocuk'];const o={...o0,durus:yan?'oturYan':'otur',otur:h,golge:false};const gr='#8A939B',bo=(d,w=5)=>ln(d,w+4.5)+ln(d,w,'#C9CDD1');
 if(yan){const r=h*.62,cx=-8*q,fy=Math.min(-8,-h-8+b.sl),kx=b.tl*.94;const tk=O(cx,-r-2,r,'none',8)+O(cx,-r-2,r-7,'none',2.4,'')+ln([0,30,60,90,120,150].map(a=>{const u=Math.cos(a/57.3)*(r-8),v=Math.sin(a/57.3)*(r-8);return`M${cx-u},${-r-2-v}L${cx+u},${-r-2+v}`}).join(''),1.6,'#9AA3AA')+O(cx,-r-2,7*q,'#C9CDD1',2.4);
  const ar=E(20*q,1,100*q,8,'#000',0,'opacity=".14"')+bo(`M${-34*q},${-h+4}L${-44*q},${-h-92*q}H${-62*q}`)+ln(`M${-52*q},${-h-92*q}H${-66*q}`,9,'#333')+S(`M${-33*q},${-h}L${-43*q},${-h-84*q}L${-31*q},${-h-84*q}L${-21*q},${-h}Z`,c,-2,-2);
  const on=RS(-34*q,-h+2,b.tl*.94+22*q,11*q,c,4)+bo(`M${b.tl*.7},${-h+14*q}L${kx+4},${fy+16}H${kx+38*q}M${b.tl*.62},${-h+14*q}V-22`)+O(b.tl*.62,-13*q,12*q,'#fff',5)+O(b.tl*.62,-13*q,3,'#333',0)+tk+bo(`M${-30*q},${-h-34*q}H${26*q}V${-h}`)+R(-20*q,-h-40*q,46*q,9*q,'#333',4,0);
  if(k.sur&&!o.yakin)o.yakin={hedef:[o.x+(cx+r*.5)*s*(o.yon<0?-1:1),o.y-(r*1.86)*s],el:'kavra'};const p=parcalar(o);return p.arka.replace(/^/,yerel(o,ar))+p.govde+p.bas+yerel(o,on)+p.kol}
 const w=b.hw+16*q,r=h*.66;const tk=x=>E(x,-r-2,10*q,r,'#fff',7)+E(x,-r-2,4*q,r-9,'none',1.8);const ar=E(0,1,96*q,9,'#000',0,'opacity=".14"')+RS(-b.hw-8,-h-94*q,2*b.hw+16,96*q,c,8)+bo(`M${-b.hw-8},${-h}V${-h-104*q}M${b.hw+8},${-h}V${-h-104*q}`)+tk(-w)+tk(w)+RS(-b.hw-6,-h-6,2*b.hw+12,20*q,koy(c,.85),4);
 const on=[-1,1].map(i=>bo(`M${i*w},${-h+4}V${-h-34*q}`)+R(i*w-7*q,-h-42*q,14*q,16*q,'#333',5,0)).join(''),fy=Math.min(-8,-h+6+b.sl);
 if(k.sur){o.sol=o.sol||{hedef:[o.x-w*s,o.y-(h+2)*s],el:'kavra'};o.sag=o.sag||{hedef:[o.x+w*s,o.y-(h+2)*s],el:'kavra'}}
 const p=parcalar(o);return yerel({...o,yon:1},ar+bo(`M${-b.hw*.62},${-h}V${fy+10}M${b.hw*.62},${-h}V${fy+10}`)+R(-b.hw*.62-22*q,fy+5,38*q,8,'#5B6670',3,2.2)+R(b.hw*.62-16*q,fy+5,38*q,8,'#5B6670',3,2.2)+[-1,1].map(i=>E(i*b.hw*.95,-12*q,5*q,12*q,'#fff',4)).join(''))+p.arka+p.govde+p.bas+yerel({...o,yon:1},on)+p.kol}
// degnekli: önden, iki koltuk değneği; alci:'sag'|'sol' alçılı ve hafif kalkık bacak
function degnekli(o0,k={}){const o={...o0},b=BOY[yetMi(o)?'yetiskin':'cocuk'],s=o.s||1,m=b.sh/44,al=k.alci===undefined?'sag':k.alci;const g=b.hy+4,X=b.sh+15*m;const dg=i=>{const t=[i*(b.sh-1),b.sy+40*m],a=[i*(X+12*m),-3],c='#C98F52',l=(d,w=6)=>ln(d,w+5)+ln(d,w,c);const f=(k,d)=>[t[0]+(a[0]-t[0])*k+i*d,t[1]+(a[1]-t[1])*k];const u=.72;return l(`M${f(.02,-8*m)}L${f(.5,-7*m)}L${f(u,0)}M${f(.02,9*m)}L${f(.5,7*m)}L${f(u,0)}L${a}`)+ln(`M${f(.42,-9*m)}L${f(.42,9*m)}`,9,'#6A4630')+ln(`M${f(.0,-13*m)}L${f(.0,14*m)}`,12*m)+ln(`M${f(.0,-12*m)}L${f(.0,13*m)}`,7*m,'#7E8890')+R(a[0]-6*m,-9,12*m,10,'#333',3,0)};
 const h=i=>{const t=[i*(b.sh-1),b.sy+40*m],a=[i*(X+12*m),-3];return[o.x+(t[0]+(a[0]-t[0])*.42)*s,o.y+(t[1]+(a[1]-t[1])*.42)*s]};
 if(al){o.bacakAlci=al;const n=al=='sag'?1:0;o.ayak=o.ayak||[[-b.hw*.5,-8],[b.hw*.5,-8]];o.ayak=o.ayak.map((p,i)=>i==n?[p[0]+(n?6:-6)*m,-26*m]:p)}
 o.sol={hedef:h(-1),el:'tut',aci:0,...o0.sol};o.sag={hedef:h(1),el:'tut',aci:0,...o0.sag};const p=parcalar(o),W0={...o,yon:1};return p.arka+yerel(W0,dg(-1)+dg(1))+p.govde+p.bas+p.kol}
// bastonlu: {beyaz:1} görme engelli (beyaz baston, ucu kırmızı, koyu gözlük); yoksa ahşap baston (yaşlı)
function bastonlu(o0,k={}){const y=o0.yon<0?-1:1,b=BOY[yetMi(o0)?'yetiskin':'cocuk'],s=o0.s||1,m=b.sh/44,B=k.beyaz,o={durus:'yuru',...(B?{kara:1}:{}),...o0,yon:y};const e=[o.x+y*(B?52:46)*m*s,o.y+(b.hy-(B?8:-18*m))*s],u=[o.x+y*(B?142:62)*m*s,o.y+(B?6:-2)*s];
 const l=(a,c,w,r)=>ln(`M${a}L${c}`,(w+4.5)*s)+ln(`M${a}L${c}`,w*s,r),f=t=>[e[0]+(u[0]-e[0])*t,e[1]+(u[1]-e[1])*t];o.yakin={hedef:e,el:'tut',...(B?{aci:-60}:{aci:-10}),...o0.yakin};
 const bs=B?l(f(-.08),u,5,'#fff')+l(f(.76),f(.9),5,'#D94B45'):(d=>ln(d,10.5*s)+ln(d,6*s,'#9A6A3C'))(`M${e[0]-y*14*s},${e[1]+4*s}Q${e[0]-y*8*s},${e[1]-10*s} ${e[0]+y*2*s},${e[1]-2*s}L${u}`);const p=parcalar(o);return p.arka+p.govde+p.bas+bs+p.kol}
// sırtı dönük oturan için: p.arka öncesi .arka, p.bas sonrası .on
const sanArka=(x,y,s=1,f='#B97F48')=>({arka:G(x,y,s,E(0,1,56,8,'#000',0,'opacity=".14"')+RS(-40,-92,80,14,koy(f,.88),3)+RS(-38,-80,10,74,koy(f,.8),1)+RS(28,-80,10,74,koy(f,.8),1)),on:G(x,y,s,RS(-44,-176,11,176,f,2)+RS(33,-176,11,176,f,2)+RS(-46,-178,92,22,f,5)+RS(-36,-138,72,16,f,2)+RS(-44,-90,88,12,f,2)+RS(-36,-40,72,8,f,1))});
const bankArka=(x,y,w=340,s=1,f='#B97F48')=>({arka:G(x,y,s,E(0,1,w/2,9,'#000',0,'opacity=".14"')+RS(-w/2,-100,w,18,koy(f,.86),3)),on:G(x,y,s,[-1,1].map(i=>RS(i*(w/2-34)-7,-184,14,184,'#5B6670',3)).join('')+RS(-w/2,-186,w,22,f,4)+RS(-w/2,-156,w,22,f,4)+RS(-w/2,-126,w,22,f,4))});
// ===== 9. BASKI ===== bas_({KOD:()=>[w,h,svg]},'/klasör') → PNG (2x)
async function baski(is,klasor,sec){const{chromium}=require('/opt/node-tools/node_modules/playwright');require('fs').mkdirSync(klasor,{recursive:true});const b=await chromium.launch();try{const p=await b.newPage({viewport:{width:1000,height:1000},deviceScaleFactor:2});for(const[k,f]of Object.entries(is)){if(sec&&!k.includes(sec))continue;const[w,h,s]=f();const m=s.match(/.{80}(NaN|undefined).{40}/);if(m)console.log('!!',k,m[0]);await p.setContent(`<style>*{margin:0}body{background:#fff}svg{display:block}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${s}</svg>`);await(await p.$('svg')).screenshot({path:`${klasor}/${k}.png`})}}finally{await b.close()}}
module.exports={K,W,TEN,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,ik,scal,kisi,parcalar,nokta,saril,ver,elele,omuzunaEl,yatakta,bebek,kucakta,sarilCocuk,omzunaDokun,bisiklet,tekerlekli,degnekli,bastonlu,sanArka,bankArka,MESLEK,baski};
