import sys; sys.path.insert(0,'/home/claude/scripts'); from etiket_bindir import yap
G='/mnt/project-files/gemini_kuyruk/sosyal/'; T=sys.argv[1]; Y=sys.argv[2]
L=lambda *a:list(a)
E={}
E['T01']=[{'kutu':(236,116,608,84),'satirlar':[('Sabah',1,1)]},{'kutu':(1204,116,608,84),'satirlar':[('Okulda',1,1)]},
 {'kutu':(236,1088,612,80),'satirlar':[('Öğleden sonra',1,1)]},{'kutu':(1204,1088,608,80),'satirlar':[('Hafta sonu',1,1)]}]
E['T02']=[{'kutu':(188,188,644,364),'satirlar':[('Aile',1,.9),('Rol: ağabey',0,.75)]},{'kutu':(1504,188,644,364),'satirlar':[('5/B sınıfı',1,.9),('Rol: sınıf başkanı',0,.75)]},
 {'kutu':(968,1128,400,108),'satirlar':[('Kerem',1,1)]},{'kutu':(184,1228,668,336),'satirlar':[('Basketbol takımı',1,.9),('Rol: kaptan',0,.75)]},
 {'kutu':(1484,1228,664,336),'satirlar':[('Okul korosu',1,.9),('Rol: müzik kulübü',0,.75)]}]
xs=[364,1072,1780]; ys=[308,824]; words=['Torun','İzci grubu','Kaleci','Aile','Okul meclisi','Nöbetçi öğrenci']
E['T03']=[]
for i,wd in enumerate(words):
    x,y=xs[i%3],ys[i//3]
    E['T03'].append({'kutu':(x+20,y+20,120,110),'satirlar':[(str(i+1),1,1)]})
    E['T03'].append({'kutu':(x,y+90,580,280),'satirlar':[(wd,1,.55)]})
cards=[('1','Kütüphane Görevlisi','Okul Kütüphanesi',364,816,401,269),('2','Takım Kaptanı','Mahalle Futbol Takımı',1180,816,1223,269),
       ('3','Gönüllü','Yeşil Doğa Derneği',364,1804,401,1252),('4','Koro Üyesi','Okul Korosu',1180,1804,1223,1252)]
E['T04']=[]
for n,r,g,x,y,cx,cy in cards:
    E['T04'].append({'kutu':(x,y-4,504,100),'satirlar':[(r,1,.62),(g,0,.5)]})
    E['T04'].append({'kutu':(cx-50,cy-50,100,100),'satirlar':[(n,1,1)],'renk':'#ffffff'})
E['T07']=[{'kutu':(116,940,920,120),'satirlar':[('Evde: ağabey',1,1)]},{'kutu':(1268,940,920,120),'satirlar':[('Okulda: nöbetçi öğrenci',1,1)]},{'kutu':(2420,940,920,120),'satirlar':[('Mahallede: kaleci',1,1)]}]
ev=[('2022: İlkokula başladı','Rol: öğrenci'),('2024: Kardeşi doğdu','Rol: abla'),('Eylül 2026: Ortaokula başladı','Rol: 5/C öğrencisi'),('Ekim 2026: Okul gazetesi kulübüne girdi','Rol: muhabir')]
E['T08']=[{'kutu':(336,y,900,324),'satirlar':[(a,1,.5),(b,0,.5)],'hiza':'start','pad':40} for (a,b),y in zip(ev,[316,776,1236,1696])]
notes=[('Sınıf başkanı: Ece','İstek ve önerileri öğretmene iletir.'),('Nöbetçiler: Can, Mina','Teneffüste pencereyi açar, tahtayı siler.'),('Kütüphane sorumlusu: Arda','Kitapların kaydını tutar.'),('Geri dönüşüm sorumlusu: Selin','Atık kutularını haftada bir boşaltır.')]
E['T09']=[{'kutu':(310,357,1125,354),'satirlar':[('5/B SINIFI',1,.6),('GÖREV ÇİZELGESİ',1,.6)],'renk':'#ffffff'}]+[{'kutu':(560,y,840,216),'satirlar':[(a,1,.55),(b,0,.5)],'hiza':'start'} for (a,b),y in zip(notes,[820,1137,1454,1761])]
E['Y03']=[{'kutu':(148,109,1064,144),'satirlar':[('İlkokulda (4. sınıf)',1,1)],'renk':'#ffffff'},{'kutu':(1508,109,1057,144),'satirlar':[('Ortaokulda (5. sınıf)',1,1)],'renk':'#ffffff'},
 {'kutu':(196,1004,972,332),'satirlar':[('Grup: 4/A sınıfı',0,.55),('Rol: nöbetçi öğrenci',0,.55)],'hiza':'start'},
 {'kutu':(1552,1004,972,332),'satirlar':[('Gruplar: 5/C sınıfı, satranç kulübü',0,.42),('Roller: sınıf temsilcisi, kulüp üyesi',0,.42)],'hiza':'start'}]
for k,e in E.items():
    for x in e:
        if 'pad' in x: pass
    yap(G+f'SB.5.1.1_{k}.png',[{kk:v for kk,v in x.items() if kk!='pad'} for x in e],(Y if k=='Y03' else T)+f'/SB.5.1.1_{k}.svg')
print('ok')
