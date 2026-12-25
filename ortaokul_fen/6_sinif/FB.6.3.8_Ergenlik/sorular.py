KOD="FB.6.3.8"; AD="Çocukluktan ergenliğe geçişte oluşan bedensel ve ruhsal değişimleri genelleyebilme"
from ciz import *
import textwrap
from matplotlib.patches import FancyBboxPatch, Ellipse, Polygon
MV,AC,TR,GR="#1f4e8c","#dfeaf7","#e08a2e","#555555"
def tuval(w,h):
    """0-10w x 0-10h birimlik boş çizim alanı (1 birim = 0,1 inç)"""
    def sar(f):
        def g(ax): ax.set_xlim(0,10*w); ax.set_ylim(0,10*h); ax.axis("off"); f(ax)
        return (g,(w,h))
    return sar
def yz(ax,x,y,s,fs=10,n=0,**k):
    k.setdefault("ha","center"); k.setdefault("va","center")
    ax.text(x,y,"\n".join(textwrap.fill(p,n) for p in s.split("\n")) if n else s,fontsize=fs,**k)
def kutu(ax,x,y,w,h,s="",fs=10,n=0,fc="white",ec="#333",r=.8,**k):
    ax.add_patch(FancyBboxPatch((x+r,y+r),w-2*r,h-2*r,boxstyle=f"round,pad={r}",fc=fc,ec=ec,lw=1.3))
    if s: yz(ax,x+w/2,y+h/2,s,fs,n,**k)
def cizelge(bas,sat,gen,fs=9.5,n=None,sol=True):
    """bas: başlıklar, sat: satırlar, gen: sütun genişlikleri (birim), n: sütun başına sarma"""
    n=n or [0]*len(bas); W=sum(gen)
    def sar(v,j): return textwrap.fill(v,n[j]) if n[j] else v
    hs=[max(sar(v,j).count("\n")+1 for j,v in enumerate(r))*1.75+1.5 for r in [bas]+sat]; H=sum(hs)
    @tuval(W/10+.1,H/10+.1)
    def f(ax):
        y=H+.5
        for i,(r,h) in enumerate(zip([bas]+sat,hs)):
            x=.5; y-=h
            for j,(v,g) in enumerate(zip(r,gen)):
                ax.add_patch(Rectangle((x,y),g,h,fc="#cfe0f3" if i==0 else ("#f6f9fd" if i%2==0 else "white"),ec="#444",lw=.9))
                a="left" if sol and j==0 and i>0 else "center"
                ax.text(x+(1 if a=="left" else g/2),y+h/2,sar(v,j),ha=a,va="center",fontsize=fs,weight="bold" if i==0 else "normal")
                x+=g
    return f
def konusma(liste,n=52,w=5.8):
    """liste: [(ad, söz)] sıra ile konuşma balonları"""
    b=[textwrap.fill(s,n) for _,s in liste]; hs=[(t.count("\n")+1)*1.8+2.2 for t in b]; H=sum(h+1.2 for h in hs)
    @tuval(w,H/10)
    def f(ax):
        y=H
        for (ad,_),t,h in zip(liste,b,hs):
            y-=h+1.2
            ax.add_patch(Circle((3.6,y+h/2+.8),1.5,fc="#b9cde4",ec="#333")); yz(ax,3.6,y+h/2-1.7,ad,9,weight="bold")
            kutu(ax,8.5,y+.3,10*w-9.5,h,t,9.5,fc="#fbfbf4"); ax.add_patch(Polygon([(8.7,y+h/2+1.2),(8.7,y+h/2-.2),(6.6,y+h/2+.5)],fc="#fbfbf4",ec="#333",lw=1))
    return f
def eks(ax,xl="",yl=""):
    ax.spines[["top","right"]].set_visible(False); ax.set_xlabel(xl,fontsize=10); ax.set_ylabel(yl,fontsize=10); ax.tick_params(labelsize=9.5)
def okc(ax,a,b,c="#333",rad=0): ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=14,color=c,lw=1.6,shrinkA=0,shrinkB=0,connectionstyle=f"arc3,rad={rad}"))
def agac(kok,alt,cik=("1. çıkış","2. çıkış","3. çıkış","4. çıkış"),n=(44,24)):
    """tanılayıcı dallanmış ağaç: kök ifade, (doğru dalı, yanlış dalı) ifadeleri"""
    @tuval(5.8,3.5)
    def f(ax):
        kutu(ax,12,27.5,34,6,kok,9.5,n[0],fc="#eaf2fb")
        for i,(x,h) in enumerate([(1,"D"),(30,"Y")]):
            kutu(ax,x,13,27,8.6,alt[i],9.5,n[1],fc="#fdf6ea"); okc(ax,(29,27.5),(x+13.5,21.7)); yz(ax,19 if i==0 else 39,25.6,h,11,weight="bold")
            for j in (0,1):
                cx=x+6.5+14*j; okc(ax,(x+13.5,13),(cx,6)); yz(ax,cx+(-.6 if j==0 else .6)*1.5+(0),9.6,"DY"[j],11,weight="bold",ha="right" if j==0 else "left"); kutu(ax,cx-5.5,1.5,11,4.3,cik[2*i+j],9.5,fc="#eeeeee")
    return f
def q(tip,kalip,kurgu,z,k,s,cel,coz,g=None,islev=None,dogru=None,baglam=True):
    d=dict(tip=tip,kalip=kalip,kurgu=kurgu,z=z,k=k,s=s,cel=cel,coz=coz)
    if g: d.update(g=g,islev=islev)
    if dogru: d.update(sira=True,dogru=dogru)
    if not baglam: d["baglam"]=False
    return d
def o(tip,kurgu,z,k,p,g=None,islev=None):
    d=dict(tip=tip,kurgu=kurgu,z=z,k=k,p=p)
    if g: d.update(g=g,islev=islev)
    return d
CIZ,GEM,T,O={},{},[],[]
# ---- kodla çizilen görseller
def _hiz(ax):
    y=range(8,18); ax.plot(y,[5.5,5.5,6.5,8,7,4.5,2.5,1.2,.6,.3],"-o",c=MV,label="X grubu"); ax.plot(y,[5.2,5,5,5.2,6,8,9.2,7,4,2],"--s",c=TR,label="Y grubu")
    ax.set_xticks(list(y)); ax.set_ylim(0,10.5); ax.grid(alpha=.3); eks(ax,"Yaş","Bir yıldaki uzama (cm)"); ax.legend(fontsize=9.5,frameon=False)
CIZ["P02"]=(_hiz,(5.6,3.1))
@tuval(4.4,4.2)
def _kapi(ax):
    ax.add_patch(Rectangle((6,0),7,41,fc="#d8b98d",ec="#7a5a30")); ax.add_patch(Rectangle((13,0),2,41,fc="#b98f58",ec="#7a5a30"))
    for c in range(130,161,5):
        y=(c-128)*1.2; ax.plot([3.5,6],[y,y],c="k",lw=1); yz(ax,3,y,str(c),9,ha="right")
    yz(ax,1.6,40.3,"cm",9)
    for a,c in [(9,132),(10,137),(11,142),(12,151),(13,156)]:
        y=(c-128)*1.2; ax.plot([6,16],[y,y],c="#b00020",lw=2); yz(ax,17,y,f"{a}. yaş günü: {c} cm",10,ha="left")
CIZ["P03"]=_kapi
@tuval(5.8,3)
def _venn(ax):
    ax.add_patch(Ellipse((21,14),36,25,fc="#cfe0f3",ec="k",alpha=.6,lw=1.5)); ax.add_patch(Ellipse((37,14),36,25,fc="#fbe3c4",ec="k",alpha=.6,lw=1.5))
    for x,a,t in [(10.5,"1. bölge","Adet kanamasının başlaması"),(29,"2. bölge","Boyun hızla uzaması"),(47.5,"3. bölge","Sakal ve bıyık çıkması")]:
        yz(ax,x,20,a,10,weight="bold"); yz(ax,x,13,t,9.5,13)
CIZ["P04"]=_venn
CIZ["P06"]=konusma([("Bora","Ergenliğe giren herkes bu değişimleri aynı yaşta ve aynı sırayla yaşar."),("Seda","Ergenlikte yalnız bedenimiz değişmez; duygularımız ve ilgilerimiz de değişir."),("Alp","Ergenlikteki değişimlerin bir kısmı kızlarda, bir kısmı erkeklerde görülür; ortak değişim yoktur."),("Işık","Ergenlik, çocukluktan yetişkinliğe geçişte yaşanan doğal bir dönemdir.")])
CIZ["P07"]=cizelge(["Son bir yılda yaşanan değişim","Kızlar (30 kişi)","Erkekler (30 kişi)"],[["Boyun hızla uzaması","24","21"],["Yüzde sivilce çıkması","17","18"],["Adet kanamasının başlaması","16","0"],["Omuzların belirgin genişlemesi","0","13"],["Duyguların çabuk değişmesi","25","23"]],[25,15,16])
def _nokta(ax):
    K=[("Ada",9),("Bige",10),("Ceyda",11),("Derin",11),("Esma",13)]; E=[("Fuat",12),("Gökay",13),("Halil",13),("İlker",14),("Kaan",14)]
    for y,L_,c,m in [(1,K,MV,"o"),(0,E,TR,"s")]:
        s={}
        for a,v in L_:
            j=s.get(v,0); s[v]=j+1; ax.plot(v,y+.28*j,m,c=c,ms=9); ax.text(v+.12,y+.28*j,a,fontsize=9.5,va="center")
    ax.set_yticks([0,1]); ax.set_yticklabels(["Erkekler","Kızlar"]); ax.set_ylim(-.4,1.6); ax.set_xlim(8.6,15); ax.set_xticks(range(9,15)); ax.grid(axis="x",alpha=.3); eks(ax,"Ergenliğin başladığı yaş")
CIZ["P10"]=(_nokta,(5.6,2.5))
@tuval(5.8,2.5)
def _hormon(ax):
    kutu(ax,.5,9,12,7,"Hipofiz bezi",10,9,fc="#eaf2fb"); kutu(ax,22,9,14,7,"Eşeysel bezler",10,9,fc="#eaf2fb"); kutu(ax,45.5,9,12,7,"Vücudun bölümleri",10,10,fc="#eaf2fb")
    okc(ax,(12.7,12.5),(21.8,12.5)); okc(ax,(36.2,12.5),(45.3,12.5)); yz(ax,17.2,14.7,"K",12,weight="bold",color="#b00020"); yz(ax,40.7,14.7,"L",12,weight="bold",color="#b00020")
    yz(ax,17.2,6,"uyarıcı hormonlar",9,10); yz(ax,40.7,6,"eşeysel hormonlar",9,10); yz(ax,51.5,5.4,"ergenlik değişimleri",9,11,style="italic")
    yz(ax,29,21.5,"Oklar, hormonların kan yoluyla taşındığını gösterir.",9.5)
CIZ["P12"]=_hormon
CIZ["P15"]=agac("Koltuk altında kıllanma hem kızlarda hem erkeklerde görülür.",("Sivilce çıkması yalnız erkeklere özgü bir değişimdir.","Bağımsız olma isteği ruhsal bir değişimdir."))
def _gant(ax):
    v=[("Kız: hızlı boy uzaması",9.5,14,MV),("Kız: göğüslerin gelişmeye başlaması",8,13,MV),("Kız: ilk adet kanaması",10,15,MV),("Erkek: hızlı boy uzaması",11,16,TR),("Erkek: sesin kalınlaşması",11.5,15,TR),("Erkek: bıyıkların çıkmaya başlaması",12.5,16,TR)]
    for i,(a,b,c,r) in enumerate(v): ax.barh(5-i,c-b,left=b,color=r,ec="k",height=.55,hatch=None if r==MV else "//")
    ax.set_yticks(range(5,-1,-1)); ax.set_yticklabels([x[0] for x in v]); ax.set_xticks(range(8,18)); ax.set_xlim(7.5,17); ax.grid(axis="x",alpha=.4); eks(ax,"Çoğu kişide görüldüğü yaş aralığı")
CIZ["P19"]=(_gant,(5.9,2.9))
def _kutu26(ax):
    a=["Sivilceler ve cilt bakımı","Boyun hızla uzaması","Duyguların çabuk değişmesi","Adet kanaması","Sesin kalınlaşması","Sakal ve bıyık çıkması"]; d=[14,11,9,8,6,4]
    ax.barh(a[::-1],d[::-1],color="#7fa6d3",ec="k",height=.6)
    for i,v in enumerate(d[::-1]): ax.text(v+.25,i,str(v),va="center",fontsize=10)
    ax.set_xlim(0,16); eks(ax,"Kutudan çıkan soru sayısı")
CIZ["P26"]=(_kutu26,(5.8,2.7))
def _duygu(ax):
    g=["Pzt","Sal","Çar","Per","Cum","Cmt","Paz"]
    ax.plot(g,[4,1,5,2,4,1,5],"-o",c=MV,label="Naz (13 yaş)"); ax.plot(g,[3,3,4,3,3,4,4],"--s",c=TR,label="Eren (8 yaş)")
    ax.set_yticks([1,2,3,4,5]); ax.set_yticklabels(["1 (çok üzgün)","2","3","4","5 (çok mutlu)"]); ax.set_ylim(.6,6.3); ax.grid(alpha=.3); eks(ax,"","Duygu puanı"); ax.legend(fontsize=9.5,frameon=False,ncol=2,loc="upper center")
CIZ["P28"]=(_duygu,(5.7,2.8))
def _bas(ax):
    y=np.arange(4); k=[30,55,85,95]; e=[10,25,50,80]
    ax.bar(y-.2,k,.38,color="#7fa6d3",ec="k",label="Kızlar"); ax.bar(y+.2,e,.38,color="#f3c48b",ec="k",hatch="//",label="Erkekler")
    for i in range(4): ax.text(i-.2,k[i]+2,k[i],ha="center",fontsize=9.5); ax.text(i+.2,e[i]+2,e[i],ha="center",fontsize=9.5)
    ax.set_xticks(y); ax.set_xticklabels(["10 yaş","11 yaş","12 yaş","13 yaş"]); ax.set_ylim(0,122); eks(ax,"","Ergenliği başlamış olanlar\n(100 öğrencide)"); ax.legend(fontsize=9.5,frameon=False,ncol=2,loc="upper left")
CIZ["P29"]=(_bas,(5.5,2.9))
CIZ["P30"]=cizelge(["Değişim","Bedensel","Ruhsal"],[["1. Ter bezlerinin daha çok çalışması","X",""],["2. Yalnız kalmak isteme","","X"],["3. Beğenilmeye önem verme","X",""],["4. Koltuk altında kıllanma","X",""],["5. Çabuk alınma ve öfkelenme","","X"]],[32,11,11])
@tuval(5.6,3.5)
def _form(ax):
    ax.add_patch(Rectangle((.5,.5),55,34,fc="#fffdf5",ec="#444",lw=1.4)); yz(ax,28,31.8,"ANKET FORMU",11,weight="bold"); yz(ax,28,28.8,"Amaç: Ergenlikte ilgi ve duygularda görülen değişimleri öğrenmek",9.5)
    for i,s in enumerate(["1. Adınız, soyadınız ve ev adresiniz nedir?","2. Son bir yılda arkadaşlarınızla geçirdiğiniz süre nasıl değişti?","3. Gün içinde duygularınız ne sıklıkla değişiyor?","4. Kararlarınızı kendiniz vermek istediğiniz konular nelerdir?"]):
        yz(ax,3,24-6*i,s,9.8,ha="left"); ax.plot([5,52],[21.2-6*i]*2,c="#999",lw=.8,ls=":")
CIZ["P31"]=_form
CIZ["P32"]=cizelge(["Değişim","Aylin (K)","Burcu (K)","Cihan (E)","Doruk (E)","Ezgi (K)","Ferit (E)"],[["Boy uzaması","var","var","var","var","var","var"],["Sivilce","var","yok","var","yok","yok","var"],["Sesin belirgin\nkalınlaşması","yok","yok","var","var","yok","var"],["Kalçaların belirgin\ngenişlemesi","var","var","yok","yok","var","yok"]],[16,7.2,7.2,7.2,7.2,7.2,7.2],fs=9,n=[0,6,6,6,6,6,6])
def _terzi(ax):
    x=[0,1,2.6,3.6]; a=[31,68,31,68]; b=[41,75,35,86]
    ax.bar([i-.19 for i in x],a,.36,color="#d9d9d9",ec="k",label="10 yaş"); ax.bar([i+.19 for i in x],b,.36,color="#7fa6d3",ec="k",label="15 yaş")
    for i,u,v in zip(x,a,b): ax.text(i-.19,u+1.5,u,ha="center",fontsize=9.5); ax.text(i+.19,v+1.5,v,ha="center",fontsize=9.5)
    ax.set_xticks(x); ax.set_xticklabels(["Omuz\ngenişliği","Kalça\nçevresi"]*2); ax.set_ylim(0,112); ax.text(.5,95,"K dansçısı",ha="center",weight="bold",fontsize=10.5); ax.text(3.1,95,"L dansçısı",ha="center",weight="bold",fontsize=10.5); eks(ax,"","Ölçü (cm)"); ax.legend(fontsize=9.5,frameon=False,ncol=2,loc="upper center",bbox_to_anchor=(.5,1.12))
CIZ["P34"]=(_terzi,(5.6,3.2))
@tuval(5.8,2.9)
def _kilit(ax):
    for i,s in enumerate(["Ergenlikte ter bezleri çocukluktakinden daha çok çalışır.","Arkadaşa daha çok önem verme bedensel değişimdir.","Üreme yeteneği ergenlik döneminde kazanılır.","Ergenliğin başlama yaşı herkes için aynıdır."]):
        yz(ax,2.5,25-6*i,f"{i+1}. halka",10,ha="left",weight="bold"); kutu(ax,11.5,22.6-6*i,46,5,s,9.5,fc="#f6f9fd")
CIZ["P35"]=_kilit
CIZ["P36"]=cizelge(["Bakım işi","Pzt","Sal","Çar","Per","Cum","Cmt","Paz"],[["Yüzünü yıkadı","+","+","+","+","+","+","+"],["Dişlerini fırçaladı","+","+","+","+","+","+","+"],["Duş aldı","","","","","","","+"],["İç çamaşırını değiştirdi","+","+","+","+","+","+","+"],["Spor yaptı","+","","+","","+","",""]],[21]+[5]*7)
# OYSS
CIZ["P51"]=cizelge(["Öğrenci","Boy uzaması","Bıyık çıkması","Adet kanaması","Terlemenin artması","Yalnız kalma isteği"],[["Kız 1","var","yok","var","var","var"],["Kız 2","var","yok","yok","var","yok"],["Erkek 1","var","var","yok","var","var"],["Erkek 2","var","yok","yok","var","var"]],[9,9,9,10,11.5,10],fs=9.5,n=[0,8,8,9,10,9])
def _kardes(ax):
    y=range(9,17); a=[133,138,144,152,158,161,162,163]; b=[132,137,142,147,153,161,169,173]
    ax.plot(y,a,"-o",c=MV,label="Hale"); ax.plot(y,b,"--s",c=TR,label="Hakan"); ax.set_xticks(list(y)); ax.set_ylim(126,178); ax.grid(alpha=.3)
    for i,v in zip(y,a): ax.annotate(str(v),(i,v),xytext=(0,7 if i<14 else -13),textcoords="offset points",ha="center",fontsize=9,color=MV)
    for i,v in zip(y,b): ax.annotate(str(v),(i,v),xytext=(0,-14 if i<14 else 7),textcoords="offset points",ha="center",fontsize=9,color="#a3560b")
    eks(ax,"Yaş","Boy (cm)"); ax.legend(fontsize=9.5,frameon=False,loc="upper left")
CIZ["P53"]=(_kardes,(5.8,3.4))
@tuval(5.8,3.2)
def _harita(ax):
    kutu(ax,19,25,20,6,"Ergenlik değişimleri",10.5,14,fc="#cfe0f3")
    for x,t,l in [(1,"Yalnız kızlarda",["Kalçaların genişlemesi","Sivilce çıkması"]),(20.5,"Yalnız erkeklerde",["Sperm üretiminin başlaması","Sakal çıkması"]),(40,"Ortak",["Boyun hızla uzaması","Adet kanaması"])]:
        kutu(ax,x,15.5,17,5,t,10,fc="#fdf6ea",weight="bold"); okc(ax,(29,25),(x+8.5,20.7))
        for j,s in enumerate(l): kutu(ax,x,8-7*j,17,5.6,s,9.5,17); 
        ax.plot([x+8.5]*2,[15.5,13.7],c="k",lw=1.2)
CIZ["P55"]=_harita
CIZ["P57"]=konusma([("Melis","Ergenlikteki değişimler hormonların etkisiyle olur. Bu yüzden herkesin aynı şeyi aynı zamanda yaşaması gerekir."),("Onat","Hormonlar herkeste etkilidir ama başlama zamanı ve değişimin hızı kişiden kişiye farklı olabilir.")])
def _once(ax):
    a=["Sivilceleri\nsıkmak zararlıdır","Ergenlik herkeste\naynı yaşta başlamaz","Duygu değişimleri\nolağandır"]; x=np.arange(3); o_=[12,9,15]; s=[27,24,17]
    ax.bar(x-.19,o_,.36,color="#d9d9d9",ec="k",label="Seminerden önce"); ax.bar(x+.19,s,.36,color="#7fa6d3",ec="k",label="Seminerden sonra")
    for i in range(3): ax.text(i-.19,o_[i]+.5,o_[i],ha="center",fontsize=9.5); ax.text(i+.19,s[i]+.5,s[i],ha="center",fontsize=9.5)
    ax.set_xticks(x); ax.set_xticklabels(a); ax.set_ylim(0,36); eks(ax,"","Doğru bilen öğrenci\n(30 kişide)"); ax.legend(fontsize=9.5,frameon=False,ncol=2,loc="upper center")
CIZ["P59"]=(_once,(5.8,3))
@tuval(5.8,2.6)
def _kopru(ax):
    for x,t in [(0,"Çocukluk"),(44,"Yetişkinlik")]: ax.add_patch(Rectangle((x,0),14,11,fc="#b7d3a0",ec="k")); yz(ax,x+7,5.5,t,10.5,weight="bold")
    ax.add_patch(Rectangle((14,0),30,3,fc="#a9cdea",ec="none")); ax.add_patch(Rectangle((14,10),30,1.4,fc="#c79a5b",ec="k"))
    for x in (15,20,25,30,35,40,43): ax.plot([x,x],[11.4,15],c="#7a5a30",lw=2)
    ax.plot([15,43],[15,15],c="#7a5a30",lw=2)
    for x,y,h in [(18,11.4,5),(29,11.4,6.3),(40,11.4,7.6)]:
        ax.add_patch(Circle((x,y+h),1.1,fc="#f1c9a0",ec="k")); ax.add_patch(Polygon([(x-1.2,y+h*.35),(x+1.2,y+h*.35),(x+.8,y+h-1),(x-.8,y+h-1)],fc="#4a78b0",ec="k")); ax.plot([x-.7,x-.7],[y,y+h*.35],c="k",lw=2.4); ax.plot([x+.7,x+.7],[y,y+h*.35],c="k",lw=2.4)
    yz(ax,29,23.6,"Köprü = ergenlik dönemi",10.5)
CIZ["P61"]=_kopru
@tuval(5.8,3)
def _gunluk(ax):
    v=[("Pazartesi","Tuna benimle oynamadı.\nBütün gün üzgündüm."),("Salı","Sınavdan iyi not aldım.\nÇok mutluyum!"),("Çarşamba","Annem saçımı sordu,\nnedense öfkelendim."),("Perşembe","Odamda tek başıma\nmüzik dinlemek istedim.")]
    for i,(g,t) in enumerate(v): 
        x,y=(1+28.7*(i%2)),(15.5 if i<2 else .8); kutu(ax,x,y,27.3,13.4,fc="#fffbe9"); yz(ax,x+13.6,y+10.8,g,10.5,weight="bold"); yz(ax,x+13.6,y+5.2,t,10)
CIZ["P63"]=_gunluk
def _pasta(ax):
    d=[40,25,20,15]; l=["İnternet\nvideoları","Arkadaşlar","Aile","Öğretmen ve\nsağlık çalışanı"]
    ax.pie(d,labels=l,colors=["#7fa6d3","#f3c48b","#cfe3c0","#e8e8e8"],autopct=lambda p:f"%{p:.0f}",startangle=90,labeldistance=1.18,counterclock=False,wedgeprops=dict(ec="k"),textprops=dict(fontsize=10))
CIZ["P65"]=(_pasta,(5,3))
# ---- Gemini / ChatGPT görselleri
GEM["P01"]=("Two panels side by side, same scale, same eye-level full-body front view against a plain light wall. Both show the SAME twelve-year-old girl (same face, same dark ponytail) wearing the SAME long grey trousers and the SAME long-sleeved green sweater. Left panel: the trouser hems reach the top of her shoes and the sleeves reach her wrists. Right panel: she is clearly taller (about one head-half taller relative to the same wall skirting board and light switch that appear in both panels), the same trousers now end clearly above her ankles showing her socks, and the sleeves end well above her wrists. Her skin is clear and her expression is calm and identical in both panels. No text, no measuring tape.",["Ekim","Nisan"])
GEM["P05"]=("Four equal panels in one row, each showing a different thirteen-year-old in a bright school-camp washroom, fully clothed in T-shirt and trousers. Panel 1: a boy leaning to a mirror squeezing a pimple on his cheek with two fingernails. Panel 2: a girl gently washing her face with water and foam over a sink. Panel 3: a boy handing his own used damp towel to another boy, who is wiping his face with it. Panel 4: a girl taking a clean folded T-shirt out of her bag while putting the sweaty one into a laundry sack. No text anywhere, no check marks or crosses.",["1. Alper","2. Beste","3. Çağan","4. Dilara"])
GEM["P08"]=("Science model on a wooden table, two panels side by side, same camera angle and same scale. Each panel shows an open wooden box with ONE rubber band stretched over its opening and a child's index finger plucking the band; faint blur lines show the band vibrating. Left panel: a short box with a short, very thin rubber band, with many tight, narrow vibration blur lines. Right panel: a box twice as long with a rubber band twice as long and about four times thicker, with few, wide vibration blur lines. Nothing else on the table. No text, no musical notes, no people's faces.",["1. düzenek","2. düzenek"])
GEM["P09"]=("Comic-like strip of four equal panels in one row showing the SAME thirteen-year-old girl (curly brown hair, yellow hoodie, jeans) during a single day; a window with changing daylight in every panel. Panel 1, morning light: she laughs at the breakfast table. Panel 2, noon light: she sits on a school bench with tears in her eyes, nobody near her, nothing broken or injured. Panel 3, afternoon light: she jumps with joy while listening to music in her room. Panel 4, evening light: she frowns with crossed arms on a sofa. Her height, skin and clothes are exactly the same in all panels. No text, no emoji.",["Sabah","Öğle","İkindi","Akşam"])
GEM["P11"]=("Four cafeteria trays seen from directly above, in one row, equal size. Tray 1: french fries, a chocolate bar and a glass of cola. Tray 2: grilled fish fillet, a bowl of green salad with tomato, a small portion of bulgur pilaf and a glass of white yogurt drink. Tray 3: only a large bowl of green salad and a glass of water. Tray 4: a big plate of plain pasta, two slices of white bread and a glass of orange juice. All food clearly recognisable. No text, no labels, no cutlery patterns.",["1. tepsi","2. tepsi","3. tepsi","4. tepsi"])
GEM["P14"]=("Five sixth-grade classmates standing side by side against a plain school corridor wall for a class photo, full body, front view, all smiling, all in similar school polo shirts and trousers, all looking the same age (12). From left to right: a short boy, a clearly tall girl (the tallest), a medium-height boy, a short girl, a medium-tall girl. The height difference between the tallest and the shortest is about one full head. A small birthday cake with candles is held by the child in the middle. No text, no numbers, no height scale.",[])
GEM["P16"]=("Four equal panels in one row showing the same woman at four different ages, deliberately in shuffled order, full body, fully clothed, plain background. Panel 1: about 13 years old, slim, school backpack, holding a volleyball. Panel 2: a one-year-old baby sitting on a rug with a rattle. Panel 3: about 35 years old, wearing an office jacket. Panel 4: about 6 years old with a missing front tooth and a toy bucket. The same mole on the left cheek and the same dark curly hair link all four. No text, no arrows.",["1","2","3","4"])
GEM["P17"]=("One wide classroom scene at a school poetry reading. At the front a thirteen-year-old boy stands with a sheet of paper, one hand on his throat, looking surprised and a little embarrassed. Four classmates sit in the front row, clearly separated from left to right: first, a boy pointing at him and laughing; second, a girl secretly filming him with a phone; third, a girl listening attentively with a kind encouraging smile; fourth, a boy covering his ears with both hands with an annoyed face. The teacher is not visible. No text on the board or on the paper.",["1. öğrenci","2. öğrenci","3. öğrenci","4. öğrenci"])
GEM["P18"]=("Textbook cross-section of facial skin in three equal panels in one row, same scale, showing one hair pore with a yellow oil gland at its side. Panel 1: a small oil gland, the pore channel open, a thin film of oil reaching the smooth skin surface. Panel 2: a clearly larger oil gland, much yellow oil in the channel, and a dark plug of oil and dead skin flakes closing the pore opening. Panel 3: the same closed pore, the channel swollen, the surrounding skin red and raised into a bump, with small rod-shaped bacteria inside. No arrows, no text, no labels.",["1","2","3"])
GEM["P20"]=("An open family photo album lying flat, two pages. Left page, three photos of the same boy aged about seven: holding his father's hand at a park, baking with his mother, sitting between both parents at a picnic. Right page, three photos of the same boy aged about thirteen, recognisable by the same red hair and freckles: laughing with three friends on a school step, playing table football with friends, listening to music alone on his bed. In every photo everybody looks calm or happy; no quarrel. No text, no dates.",["7 yaş","13 yaş"])
GEM["P21"]=("Three equal panels in one row, each showing the same twin siblings, a girl (long black hair, red dress over leggings) and a boy (short black hair, blue shirt, jeans), standing back to back, full body, side by side in front of the same garden fence with the same fence height in all panels. Panel 1, both about 9 years old: exactly the same height. Panel 2, both about 12: the girl is clearly taller than the boy, by about half a head. Panel 3, both about 17: the boy is clearly taller than the girl, by about half a head. Relative to the fence, both twins grow from panel to panel; in panel 3 the girl is also clearly taller than she was in panel 2. No text, no measuring marks.",["9 yaş","12 yaş","17 yaş"])
GEM["P22"]=("Inside a clothing shop, one scene. A thirteen-year-old girl holds up a plain purple hooded jacket in front of herself, looks determined and points to it with her other hand. Next to her, her father holds out a frilly pink coat to her on a hanger with a questioning, kind look. A shop assistant waits in the background. The girl's clothes fit her well; nobody is crying or shouting. No text, no price tags.",[])
GEM["P23"]=("Four open sports bags in one row on a changing-room bench, seen from above at an angle so all contents are visible; no people. Bag 1: a folded clean T-shirt, a small towel and a bar of soap in a box. Bag 2: a crumpled wet sweaty T-shirt and a perfume spray bottle. Bag 3: a ball, a phone and a bag of crisps. Bag 4: a thick wool sweater and a big scarf. No text or logos on any item.",["1. çanta","2. çanta","3. çanta","4. çanta"])
GEM["P24"]=("Four equal panels in one row, each showing the same fourteen-year-old boy (short blond hair, striped T-shirt) after a sad day. Panel 1: he sits on a park bench talking with his grandfather, who listens with a hand on his shoulder. Panel 2: he kicks over a chair and shouts at his little sister. Panel 3: he plays basketball outdoors with two friends. Panel 4: he sits in a dark room with curtains closed at noon, untouched food on a tray, turning his back to his mother standing at the door. No text.",["1","2","3","4"])
GEM["P25"]=("View of a home corridor. A closed bedroom door is in the centre; the wall on the right of the door is cut away so that the inside of the room is also visible. Inside, a thirteen-year-old boy sits calmly at his desk drawing in a notebook, relaxed face. In the corridor his mother stands in front of the closed door, gently knocking with one hand and waiting, holding a plate of fruit in the other hand. A small toy train and toddler drawings are packed in a cardboard box beside the door. No text, no sign on the door.",[])
GEM["P52"]=("Family dinner table in the evening, four people: a father, a mother, a thirteen-year-old girl and a six-year-old boy. The girl sits sideways with crossed arms, looking away from the table, her plate full; on the empty chair beside her lies a theatre-club bag with two masks printed as a picture. The father holds out a wall calendar page with coloured, blank squares towards her, looking concerned; the mother raises an open palm as if calming everyone. The little boy happily eats. No text, no numbers.",[])
GEM["P56"]=("Outdoor basketball court after a match, one scene with three thirteen-year-old players in sportswear. Left: a girl with a large sweat patch on her T-shirt is pulling a thick closed jacket over the wet T-shirt. Middle: a boy wipes his face with a small towel, with a clean dry T-shirt lying ready on his knee and a water bottle beside him. Right: a boy sprays body spray over his wet T-shirt. An open door to showers is visible in the background, empty. No text.",["1. oyuncu","2. oyuncu","3. oyuncu"])
GEM["P60"]=("Two thirteen-year-old boys, close friends, standing side by side at a school barber-mirror for a theatre costume rehearsal, waist up, front view, fully clothed. Left boy: noticeably taller, broader shoulders, a light shadow of moustache above his lip, a few pimples on the forehead. Right boy: half a head shorter, narrow shoulders, smooth childlike face without moustache or pimples; he touches his own upper lip with a finger and looks worried. Both wear the same school sweatshirt. No text.",["Kuzey","Rüzgâr"])
GEM["P64"]=("Top view of a classroom group-work table. Four students' hands around a large blank white poster board divided by drawn lines into three empty columns. Around the board lie eight small picture cards: a growing height mark, a razor with foam, a sanitary pad pack, a water drop on skin, a face half smiling half sad, two friends side by side, a pimple on a cheek, a microphone with a deep sound wave. Glue and coloured pens are at one corner. The three columns are completely empty. No text, no numbers.",[])
# ---- TEST
T+=[
q("neden_sonuc","görselli","KG17","kolay","Yazlık giysileri ayıran bir anne, on iki yaşındaki kızının altı ay arayla çekilmiş iki fotoğrafını yan yana koyuyor. Kız iki fotoğrafta da aynı kazağı ve aynı pantolonu giymektedir. Giysiler yıkanırken çekmemiştir.\n\n**Fotoğraflar arasındaki fark, kızda görülen hangi değişimin kanıtıdır?**",
 ["Boyunun kısa sürede belirgin biçimde uzaması","Ter bezlerinin eskisinden daha çok çalışması","Duygularının gün içinde sık sık değişmesi","Yüzünde ve alnında sivilcelerin oluşması"],
 [None,"Terlemenin artması kazak ve pantolonun boyuna göre kısa kalmasını açıklamaz.","İki fotoğrafta yüz ifadesi aynıdır; duygu değişimi giysilerin kısa kalmasıyla anlaşılmaz.","Sivilce de ergenlikte görülebilir ama iki fotoğrafta da cilt pürüzsüzdür."],
 "Aynı pantolonun paçaları ekimde ayakkabıya değerken nisanda ayak bileğinin üstünde kalmış, kazağın kolları da kısalmış görünmektedir. Giysiler çekmediğine göre değişen, kızın kol ve bacak uzunluğudur. Bu, ergenlikte boyun hızlı uzadığını gösterir.",
 "P01","Öğrenci giysilerin kısa kaldığı bilgisini yalnız görselden alır."),
q("grafik_yorumlama","grafikli","KG3","zor","Bir sağlık merkezi, 8-17 yaş arasındaki iki grubun bir yıldaki ortalama uzama miktarını izlemiştir. Gruplardan biri yalnız kızlardan, öteki yalnız erkeklerden oluşmaktadır. Grafikte grup adları gizlenmiştir.\n\n**Kızlardan oluşan grup hangisidir ve bunu gösteren veri nedir?**",
 ["X grubu; çünkü en hızlı uzadığı yaş, öteki grubunkinden daha erkendir.","Y grubu; çünkü bir yıldaki en büyük uzama değeri öteki gruptan fazladır.","X grubu; çünkü 8-17 yaş arasındaki her yaşta öteki gruptan az uzamıştır.","Y grubu; çünkü hızlı uzaması öteki gruptan daha geç yaşta başlamıştır."],
 [None,"En büyük uzama değerine bakıp grubu kız sayar; oysa ölçüt hızlı büyümenin başladığı yaştır.","Grubu doğru bulur ama veriyi yanlış okur; X, 12 yaşına kadar Y'den daha çok uzamıştır.","Y'nin geç hızlandığını doğru okur ancak hızlı büyümenin erkeklerde önce başladığını sanır."],
 "Hızlı büyüme kızlarda genellikle erkeklerden daha erken başlar. Grafikte X en çok 11 yaşında (8 cm), Y ise 14 yaşında (yaklaşık 9 cm) uzamıştır. Erken hızlanan X, kızlardan oluşan gruptur. Y'nin en büyük değerinin fazla olması cinsiyeti tek başına göstermez.",
 "P02","Öğrenci hızlı uzamanın hangi yaşta olduğunu yalnız grafikten okur."),
q("veri_yorumlama","görselli","KG1","kolay","Doğum günlerinde Mete'nin boyu, evdeki kapının kenarına çizgi çekilerek işaretlenmiştir. Babası, Mete'nin hangi yıl hızla büyümeye başladığını bu çizgilerden bulmak istiyor.\n\n**Mete'nin boyu hangi iki doğum günü arasında en çok uzamıştır?**",
 ["9 ve 10","10 ve 11","11 ve 12","12 ve 13"],
 ["Bu aralıkta 132 cm'den 137 cm'ye çıkmış, yalnız 5 cm uzamıştır.","Çizgiler arası 5 cm'dir; önceki yılla aynı hızda uzamıştır.",None,"En uzun olduğu yılı en çok uzadığı yıl sanır; bu aralıkta 5 cm uzamıştır."],
 "Her aralıkta iki çizginin farkına bakılır: 137 − 132 = 5, 142 − 137 = 5, 151 − 142 = 9 ve 156 − 151 = 5 cm. En büyük fark 11. ve 12. yaş günleri arasındadır. 13. yaş gününde boyu en uzundur ama o yıl uzaması daha azdır.",
 "P03","Öğrenci boy değerlerini yalnız kapıdaki işaretlerden okur.",dogru="11 ve 12"),
q("siniflandirma","görselli","KG14","orta","Fen dersinde Zümra, ergenlik değişimlerini iki kümeli bir şemaya yerleştiriyor. Her bölgeye bir örnek yazıyor ama bölgelerin adını yazmayı unutuyor. Elinde \"koltuk altında kıllanma\", \"sesin belirgin kalınlaşması\" ve \"göğüslerin gelişmesi\" kartları kalıyor.\n\n**Kartlar sırasıyla hangi bölgelere konulmalıdır?**",
 ["2 - 3 - 1","1 - 3 - 2","3 - 2 - 1","2 - 1 - 3"],
 [None,"Kıllanmayı yalnız kızlara özgü, göğüs gelişmesini ortak sayan yerleştirmedir.","Kıllanmayı yalnız erkeklere özgü sanır, belirgin ses kalınlaşmasını ortak bölgeye koyar.","1. ve 3. bölgelerdeki örneklere bakmadan kız ve erkek bölgelerini yer değiştirir."],
 "Örneklerden 1. bölgenin yalnız kızlara, 3. bölgenin yalnız erkeklere, 2. bölgenin ortak değişimlere ait olduğu anlaşılır. Koltuk altında kıllanma ortaktır (2). Belirgin ses kalınlaşması erkeklerde (3), göğüslerin gelişmesi kızlarda (1) görülür.",
 "P04","Öğrenci bölgelerin anlamını yalnız şemadaki örneklerden çıkarır."),
q("karar","görselli","KG8","kolay","Yaz kampının sağlık görevlisi, sabah bakımı sırasında dört gencin davranışını izliyor. Daha sonra cilt sağlığı ve mikropların yayılması konusunda uyarması gerekenlerle konuşacaktır.\n\n**Görevli hangi iki genci uyarmalıdır?**",
 ["Alper ve Çağan","Alper ve Beste","Beste ve Dilara","Çağan ve Dilara"],
 [None,"Alper için doğrudur ama yüzünü köpükle nazikçe yıkayan Beste'nin davranışı uygundur.","İkisi de temizliğe uygun davranmaktadır; yüz yıkama ve temiz giysi giyme önerilir.","Çağan'ın havlusunu paylaşması yanlıştır fakat Dilara terli tişörtünü değiştirerek doğru davranmıştır."],
 "Alper sivilcesini tırnaklarıyla sıkmaktadır; bu, cildin yaralanmasına ve iltihabın yayılmasına yol açabilir. Çağan kullandığı havluyu başkasına vermektedir; mikroplar havluyla geçebilir. Beste yüzünü nazikçe yıkamakta, Dilara kirli tişörtünü torbaya koyup temizini hazırlamaktadır; bu iki davranış uygundur.",
 "P05","Öğrenci her gencin ne yaptığını yalnız görselden görür."),
q("gorus_degerlendirme","görselli","KG18","orta","Rehberlik saatinde öğretmen \"Ergenlik deyince aklınıza ne geliyor?\" diye soruyor. Dört öğrencinin söyledikleri konuşma balonlarında yer alıyor.\n\n**Hangi öğrencilerin sözleri bilimsel bilgilerle uyumludur?**",
 ["Seda ve Işık","Bora ve Seda","Alp ve Işık","Bora ve Alp"],
 [None,"Bora \"herkes aynı yaşta\" dediği için yanılır; başlama yaşı ve değişimlerin hızı kişiye göre farklıdır.","Alp ortak değişim olmadığını söyler; oysa boy uzaması ve sivilce iki cinsiyette de görülür.","İki söz de aşırı genellemedir; biri kişisel farkları, öteki ortak değişimleri yok sayar."],
 "Seda, bedensel değişimlerin yanında duygu ve ilgilerin de değiştiğini; Işık, ergenliğin doğal bir geçiş dönemi olduğunu söyler. Bunlar doğrudur. Bora'nın sözü kişiden kişiye değişen başlama yaşını, Alp'in sözü ise boy uzaması gibi ortak değişimleri dikkate almaz.",
 "P06","Öğrenci dört görüşü yalnız balonlardan okur."),
q("oncullu_cikarim","öncüllü","KG3","zor","Bir ortaokulun sağlık kulübü, 30 kız ve 30 erkek öğrenciye son bir yılda hangi değişimleri yaşadıklarını soruyor. Yanıtlar tabloya işleniyor.\n\nI. Boyun hızla uzaması ve sivilce çıkması bu grupta iki cinsiyette de görülmüştür.\nII. Adet kanaması başlamayan 14 kızın sağlık sorunu vardır.\nIII. Omuzların belirgin genişlemesi bu grupta yalnız erkeklerde görülmüştür.\n\n**Tablodaki verilerden hangilerine ulaşılabilir?**",
 ["Yalnız I","I ve II","I ve III","I, II ve III"],
 ["III'ü atlar; omuz genişlemesi satırında kızlar 0, erkekler 13'tür.","Başlamamış olmayı hastalık sayar; tablo sağlık durumu hakkında bilgi vermez.",None,"II'yi de doğru sayar; oysa başlama yaşı kişiden kişiye değişebilir."],
 "I doğrudur: boy uzaması 24 kız ve 21 erkekte, sivilce 17 kız ve 18 erkekte görülmüştür. III doğrudur: omuz genişlemesi kızlarda 0, erkeklerde 13 kişidir. II'ye ulaşılamaz: 30 − 16 = 14 kızda adet kanaması başlamamıştır ama bu, başlama yaşının farklı olmasından kaynaklanabilir.",
 "P07","Öğrenci kız ve erkek sayılarını yalnız tablodan alır.",dogru="I ve III"),
q("model_benzetme","görselli","KG12","orta","Müzik öğretmeni, ergenlikte bazı öğrencilerin sesinin neden değiştiğini göstermek için kutulara birer paket lastiği geriyor. Lastikleri çektiğinde 1. düzenekten ince, 2. düzenekten kalın ses çıkıyor.\n\n**2. düzenekteki lastik, ergenlikteki bir erkeğin hangi özelliğini temsil eder?**",
 ["Uzayan ve kalınlaşan ses tellerini","Daha çok çalışan ter bezlerini","Hızla uzayan bacak kemiklerini","Genişleyen omuz kaslarını"],
 [None,"Ter bezleri ses üretmez; model titreşen bir yapıyı göstermektedir.","Lastiğin uzun olmasına takılıp boy uzamasını düşünür; oysa kemikler titreşip ses çıkarmaz.","Kasların gelişmesi ergenlikte görülür ama ses farkını oluşturan yapı ses telleridir."],
 "İkinci düzenekte lastik daha uzun ve daha kalındır, daha kalın ses çıkarır. Erkeklerde ergenlikte ses telleri uzayıp kalınlaşır ve ses belirgin biçimde kalınlaşır. Modeldeki titreşen lastik bu nedenle ses tellerine karşılık gelir.",
 "P08","Öğrenci lastiklerin uzunluk ve kalınlık farkını yalnız görselden görür."),
q("genelleme","görselli","KG14","kolay","On üç yaşındaki Yaren'in ablası, onun bir gününü dört resimle anlatıyor. O gün Yaren'i çok etkileyecek önemli bir olay yaşanmamıştır.\n\n**Resimlerin ortak konusu ergenlikte görülen hangi değişimdir?**",
 ["Duyguların kısa aralıklarla değişmesi","Kararlarını kendi başına vermek istemesi","Arkadaşlarının görüşüne önem vermesi","Dış görünüşüne eskisinden çok özenmesi"],
 [None,"Resimlerin hiçbirinde bir seçim ya da karar durumu yer almamaktadır.","Dört sahnede de Yaren tek başınadır; arkadaşlarıyla ilgili bir ipucu yoktur.","Kıyafeti ve saçı bütün sahnelerde aynıdır; görünüşüyle ilgilendiğini gösteren bir şey yoktur."],
 "Aynı gün içinde Yaren sabah gülmekte, öğle üzgün durmakta, ikindi neşeyle zıplamakta, akşam ise kızgın görünmektedir. Dört resimde değişen yalnız duygudur. Ergenlikte duyguların çabuk değişmesi olağan bir ruhsal değişimdir.",
 "P09","Öğrenci duyguların sırasını yalnız yüz ifadelerinden çıkarır."),
q("genelleme","grafikli","KG10","zor","Okul hemşiresi, on lise öğrencisine ergenliğin kendilerinde kaç yaşında başladığını sorup yanıtları noktalarla gösteriyor. Grafiğe bakan bir öğrenci, \"Demek ki her kız, her erkekten daha önce ergenliğe girer.\" diyor.\n\n**Bu genellemeyi hangi iki öğrencinin verisi çürütür?**",
 ["Esma ve Fuat","Ada ve Kaan","Derin ve Fuat","Ceyda ve Gökay"],
 [None,"Ada 9, Kaan 14 yaşında başlamıştır; bu çift genellemeyi çürütmez, destekler.","Derin 11, Fuat 12 yaşında başlamıştır; kız yine önce olduğundan karşı örnek değildir.","Ceyda 11, Gökay 13 yaşındadır; bu çiftte de kız daha önce başlamıştır."],
 "\"Her\" sözcüğüyle kurulan genellemeyi bozmak için bir erkekten daha geç başlayan bir kız bulmak yeterlidir. Esma'da ergenlik 13, Fuat'ta 12 yaşında başlamıştır. Kızlarda ergenlik genellikle daha erken başlar; ancak bu her kız ve her erkek için geçerli değildir.",
 "P10","Öğrenci her kişinin başlama yaşını yalnız grafikten okur."),
q("karar","görselli","KG8","kolay","Boyu hızla uzayan Rıfat için diyetisyen, öğle yemeğinde üç koşul arıyor: protein içeren bir ana yiyecek, bir süt ürünü ve sebze. Kantinde dört hazır tepsi bulunuyor.\n\n**Diyetisyenin koşullarını hangi tepsi sağlar?**",
 ["1. tepsi","2. tepsi","3. tepsi","4. tepsi"],
 ["Kızarmış patates, çikolata ve kolada süt ürünü ile protein kaynağı bir ana yiyecek yoktur.",None,"Yalnız salata içerir; sebze koşulu sağlansa da protein ve süt ürünü eksiktir.","Makarna, ekmek ve meyve suyu enerji verir ama sebze ve süt ürünü bulunmaz."],
 "Üç koşul aynı tepside birlikte aranır. 2. tepside balık (protein), ayran (süt ürünü) ve salata (sebze) vardır. 3. tepsideki salata yalnız bir koşulu sağlar; sağlıklı görünmesi, hızla büyüyen bir gencin öğünü için yeterli olduğu anlamına gelmez.",
 "P11","Öğrenci tepsilerdeki yiyecekleri yalnız görselden belirler.",dogru="2. tepsi"),
q("varsayim","görselli","KG5","zor","Bilim söyleşisinde bir doktor, ergenliğin başlamasını şemayla anlatıyor. Sonra \"K ile gösterilen hormonların salgılanması çok gecikseydi ne olurdu?\" diye soruyor.\n\n**Şemaya göre doktorun sorusunun yanıtı hangisidir?**",
 ["Eşeysel hormonlar artmaz, ergenlik değişimleri de gecikir.","Eşeysel hormonlar artar, yalnız ruhsal değişimler gecikir.","Eşeysel bezler uyarıyı beklemez, değişimler zamanında başlar.","Eşeysel hormonlar hipofizden salgılanır, değişimler hızlanır."],
 [None,"K oku eşeysel bezleri uyarır; uyarı yokken eşeysel hormonların artması beklenmez.","Şemadaki sırayı göz ardı eder; eşeysel bezler hipofizden gelen uyarıyla çalışmaya başlar.","Şemada eşeysel hormonların çıktığı yer hipofiz değil, eşeysel bezlerdir."],
 "Şemada K okuyla hipofizden çıkan hormonlar eşeysel bezleri uyarır; eşeysel bezler de L okuyla eşeysel hormonları kana verir. İlk halka gecikirse eşeysel hormonlar yeterince artmaz ve buna bağlı ergenlik değişimleri de gecikir.",
 "P12","Öğrenci hormonların hangi yoldan etki ettiğini yalnız şemadan izler."),
q("oncullu_cikarim","öncüllü","KG2","kolay","Okul gazetesi için \"Hepimizin Yaşadıkları\" başlıklı bir köşe hazırlanıyor. Köşede yalnız hem kızlarda hem erkeklerde görülen ergenlik değişimleri yer alacaktır.\n\nI. Vücut ağırlığının artması\nII. Sperm üretiminin başlaması\nIII. Terlemenin artması\n\n**Bu köşede hangi değişimler yer almalıdır?**",
 ["Yalnız II","I ve II","I ve III","II ve III"],
 ["Köşenin koşulunu ters okur; sperm üretimi ortak değil, erkeklere özgüdür.","Vücut ağırlığı ortaktır fakat sperm üretimi yalnız erkeklerde başlar.",None,"Terleme ortaktır ama sperm üretimi kızlarda görülmez, köşenin koşuluna uymaz."],
 "Vücut ağırlığının artması ve terlemenin artması kızlarda da erkeklerde de görülür. Sperm üretiminin başlaması ise yalnız erkeklere özgüdür. Ortak değişimler köşesine I ve III yazılmalıdır.",dogru="I ve III"),
q("genelleme","görselli","KG10","kolay","Aynı ay içinde 12 yaşına giren beş arkadaş, doğum günlerini birlikte kutlarken fotoğraf çektiriyor.\n\n**Fotoğraf, hangi düşüncenin doğru olmadığını gösterir?**",
 ["Yaşları aynı olan çocukların boyları da aynıdır.","Ergenlikte boy, çocukluktakinden hızlı uzar.","Aynı sınıftaki çocuklar birbirine destek olur.","Büyüme hızı kişiden kişiye farklılık gösterir."],
 [None,"Tek bir fotoğrafta uzama hızı görülmez; bu düşünce doğrudur ve fotoğrafla çürütülemez.","Çocukların bir arada gülümsemesi bu düşünceyi yanlış göstermez.","Bu düşünce fotoğrafla uyumludur; yaşları aynı olanların boyları farklı çıkmıştır."],
 "Beş arkadaş aynı yaştadır ama aralarında neredeyse bir baş boyu fark vardır. Bu, \"aynı yaş, aynı boy\" düşüncesini çürütür. Büyüme hızının kişiden kişiye değişmesi ise fotoğraftaki farkı açıklayan doğru düşüncedir.",
 "P14","Öğrenci aynı yaştaki çocukların boy farkını yalnız fotoğraftan görür."),
q("dallanmis_agac","görselli","KG15","zor","Sağlık yarışmasında yarışmacılar, dallanmış ağaçtaki her cümleye \"doğru\" ya da \"yanlış\" diyerek bir çıkışa ulaşıyor. Bütün kararları doğru verenler ödül kazanıyor.\n\n**Ödül kazanan bir yarışmacı hangi çıkışa ulaşır?**",
 ["1. çıkış","2. çıkış","3. çıkış","4. çıkış"],
 ["Sivilcenin yalnız erkeklere özgü olduğunu sanan yarışmacı bu çıkışa gider.",None,"Kıllanmanın ortak olduğunu yanlış sayan ama bağımsızlık isteğini doğru sınıflandıran yarışmacı buraya gider.","Kıllanmanın ortak olduğunu yanlış sayar, bağımsızlık isteğini de ruhsal saymaz."],
 "Koltuk altında kıllanma iki cinsiyette de görülür; ilk karar \"D\" olmalıdır. Sivilce kızlarda da erkeklerde de çıkabildiği için ikinci cümle yanlıştır; \"Y\" seçilir. Bu yol 2. çıkışa götürür.",
 "P15","Öğrenci cümleleri ve yolları yalnız ağaçtan okur.",dogru="2. çıkış"),
q("surec_siralama","görselli","KG16","kolay","Bir halk eğitim merkezindeki sergide Nermin Hanım'ın dört fotoğrafı yanlışlıkla karışık sırayla asılmıştır. Görevli, fotoğrafları yaşam dönemlerine göre baştan sona sıralayacaktır.\n\n**Doğru sıralama hangisidir?**",
 ["2 - 4 - 1 - 3","4 - 2 - 1 - 3","2 - 1 - 4 - 3","2 - 4 - 3 - 1"],
 [None,"Çocukluğu bebeklikten önceye koyar; oysa 2. fotoğraf bebeklik dönemidir.","Ergenliği çocukluktan önceye koyar; ergenlik çocukluktan sonra gelir.","Yetişkinliği ergenlikten önce sayar; ergenlik yetişkinliğe geçiş dönemidir."],
 "2. fotoğrafta bebeklik, 4. fotoğrafta çocukluk, 1. fotoğrafta ergenlik, 3. fotoğrafta yetişkinlik görülmektedir. Ergenlik, çocukluk ile yetişkinlik arasındaki dönemdir; bu yüzden 1. fotoğraf 4 ile 3'ün arasına gelir.",
 "P16","Öğrenci dönemleri yalnız fotoğraflardaki kişinin görünüşünden belirler."),
q("karar","görselli","KG8","orta","Şiir dinletisinde Efe'nin sesi birdenbire çatallanıyor. Öndeki dört arkadaşı buna farklı tepkiler veriyor. Öğretmen, saygılı davranan öğrenciyi ve bu davranışın bilimsel dayanağını soruyor.\n\n**Öğretmenin beklediği yanıt hangisidir?**",
 ["3. öğrenci; çünkü sesin çatallanması ergenlikte olağan bir değişimdir.","3. öğrenci; çünkü sesin çatallanması bulaşıcı bir boğaz hastalığıdır.","2. öğrenci; çünkü ses değişiminin kaydedilmesi tedavi için gereklidir.","4. öğrenci; çünkü kalınlaşan ses dinleyenlerin kulağına zarar verir."],
 [None,"Davranışı doğru seçer ama nedeni yanlıştır; ses değişimi hastalık değil, ergenlik sürecinin parçasıdır.","İzinsiz çekim yapmak saygılı bir davranış değildir; ayrıca ses değişimi tedavi gerektirmez.","Kulak kapatmak kırıcıdır; ergenlikte değişen ses kulağa zarar vermez."],
 "3. öğrenci gülümseyerek dinlemekte ve Efe'ye destek olmaktadır. 1. öğrenci alay etmekte, 2. öğrenci gizlice çekim yapmakta, 4. öğrenci kulaklarını kapatmaktadır. Ses tellerinin değişmesiyle sesin bir süre çatallanması ergenlikte olağandır.",
 "P17","Öğrenci dört arkadaşın tepkisini yalnız görselden görür."),
q("neden_sonuc","uzun şıklı","KG17","orta","Bir cilt doktoru, ergenlikte sık görülen sivilcenin nasıl oluştuğunu üç aşamalı bir deri kesitiyle anlatıyor.\n\n**Deri kesitindeki aşamaları doğru sırayla anlatan açıklama hangisidir?**",
 ["Yağ bezi çok çalışır, gözenek yağ ve ölü deriyle tıkanır, bölge iltihaplanıp kabarır.","Bölge iltihaplanıp kabarır, yağ bezi küçülür, gözenek açılarak yağı dışarı atar.","Ter bezi çok çalışır, gözenek terle yıkanır, deri kuruduğu için kabarır.","Gözenek açılır, yağ yüzeye çıkıp deriyi örter, yağ bezi çalışmadığı için kabarır."],
 [None,"Sırayı tersten kurar; ikinci aşamada yağ bezi küçülmez, büyümüş görünür.","Yağ bezini ter bezi sanır; kesitte gözeneği tıkayan madde yağ ve ölü deridir.","İkinci kesitte gözenek açık değil tıkalıdır; yağ bezi de durmamış, daha çok yağ üretmiştir."],
 "1. kesitte gözenek açıktır. 2. kesitte yağ bezi büyümüş, fazla yağ ve ölü deri gözeneği kapatmıştır. 3. kesitte kapalı gözenekte bakteriler çoğalmış, bölge kızarıp kabarmıştır. Ergenlikte yağ bezlerinin daha çok çalışması bu yüzden sivilceye yol açabilir.",
 "P18","Öğrenci gözenekteki değişimin aşamalarını yalnız kesitten izler."),
q("veri_yorumlama","grafikli","KG15","zor","Aile hekimi, ergenlik değişimlerinin çoğu kişide hangi yaşlar arasında görüldüğünü bir çizelgeyle açıklıyor. Dört aile, çocukları için endişelenip hekime danışıyor.\n\n**Çizelgeye göre hangi çocuğun durumu, çoğu kişide görülen yaş aralığının dışındadır?**",
 ["17 yaşında olup boyu henüz hızlı uzamaya başlamamış erkek","14 yaşında olup ilk adet kanaması henüz başlamamış kız","12 yaşında olup sesi henüz kalınlaşmaya başlamamış erkek","10 yaşında olup göğüsleri gelişmeye başlamış olan kız"],
 [None,"İlk adet kanaması çubuğu 15 yaşına kadar uzanır; 14 yaşında başlamamış olması aralığın içindedir.","Ses kalınlaşması çubuğu 15 yaşına kadar sürer; 12 yaş henüz erken bir yaştır.","Göğüs gelişmesi çubuğu 8 yaşında başlar; 10 yaş bu aralığın içindedir."],
 "Erkeklerde hızlı boy uzamasını gösteren çubuk 11-16 yaş arasındadır; 17 yaşında hâlâ başlamamış olması aralığın dışındadır ve hekime danışılması uygundur. Öteki üç çocuğun yaşı, ilgili çubuğun içinde kalır; bu farklar kişisel gelişim farkıdır.",
 "P19","Öğrenci her değişimin yaş aralığını yalnız çizelgeden okur."),
q("oncullu_cikarim","öncüllü","KG3","orta","Eski fotoğraf albümünü karıştıran bir baba, oğlunun yedi ve on üç yaşındaki fotoğraflarını karşılaştırıyor.\n\nI. Oğlunun arkadaşlarıyla geçirdiği zamana verdiği önem artmıştır.\nII. Oğlu artık ailesini sevmemektedir.\nIII. Oğlu zaman zaman tek başına kalmak istemektedir.\n\n**Albümdeki fotoğraflar bu düşüncelerden hangilerini destekler?**",
 ["Yalnız I","I ve II","I ve III","II ve III"],
 ["Yatağında tek başına müzik dinlediği fotoğrafı değerlendirmeye katmaz.","Arkadaşa önem vermeyi aileden uzaklaşma sayar; fotoğraflarda aileyle ilgili olumsuz bir durum yoktur.",None,"Arkadaşlarıyla çekilmiş iki fotoğrafı atlar, sevgisizlik yargısını ise kanıtsız kurar."],
 "Yedi yaş sayfasında çocuk hep anne ve babasıyladır. On üç yaş sayfasında iki fotoğrafta arkadaşlarıyla, birinde odasında yalnızdır. Bunlar I ve III'ü destekler. Aile fotoğrafı olmaması ailesini sevmediğini göstermez; II kanıtsız bir yargıdır.",
 "P20","Öğrenci çocuğun kimlerle zaman geçirdiğini yalnız albümden görür.",dogru="I ve III"),
q("karsilastirma","görselli","KG1","zor","İkiz kardeşler Nisan ve Poyraz, üç farklı yaşta aynı bahçe çitinin önünde fotoğraf çektirmiştir.\n\n**Fotoğraflardan ikizlerin büyümesiyle ilgili hangi sonuç çıkarılır?**",
 ["Nisan daha erken hızlı büyümüş, Poyraz sonradan onu geçmiştir.","Poyraz daha erken hızlı büyümüş, Nisan sonradan ona yetişmiştir.","Nisan 12 yaşından sonra hiç uzamamış, Poyraz sürekli uzamıştır.","İkizler oldukları için ikisi de her yaşta eşit miktarda uzamıştır."],
 [None,"İkinci fotoğrafta uzun olanın Nisan olduğunu gözden kaçırır, sırayı ters kurar.","Poyraz'ın onu geçmesini Nisan'ın büyümesinin durması sayar; oysa Nisan da çite göre uzamıştır.","İkiz olmayı aynı hızda büyüme sanır; 12 ve 17 yaşında boyları farklıdır."],
 "9 yaşında boyları eşittir. 12 yaşında Nisan daha uzundur; demek ki hızlı büyümesi önce başlamıştır. 17 yaşında Poyraz daha uzundur; onun hızlı büyümesi daha geç başlayıp aradaki farkı kapatmıştır. Çite göre bakıldığında Nisan'ın da uzamaya devam ettiği görülür.",
 "P21","Öğrenci ikizlerin boy sırasını her yaş için yalnız fotoğraflardan alır."),
q("neden_sonuc","görselli","KG18","kolay","Bir mağazada baba ile kızı kışlık giysi seçiyor. Baba, kızının iki yıl öncesine kadar her giysisini kendisinin seçtiğini söylüyor.\n\n**Mağazadaki durum, kızın hangi isteğinin arttığını gösterir?**",
 ["Kendi kararlarını verme isteğinin","Yalnız başına kalma isteğinin","Ailesinden ayrı yaşama isteğinin","Duygularını gizleme isteğinin"],
 [None,"Kız odasına çekilmemiş, babasıyla birlikte alışverişe çıkmıştır.","Farklı bir giysi seçmeyi aileden kopmak sayar; sahnede bunu gösteren bir durum yoktur.","Kız ne istediğini açıkça göstermektedir; duygusunu ya da düşüncesini saklamamaktadır."],
 "Babası pembe paltoyu uzatırken kız kendi seçtiği mor montu göstermektedir. Eskiden seçimi babası yaparken şimdi kendisi karar vermek istemektedir. Bağımsız olma ve kendi kararını verme isteği ergenlikte görülen ruhsal değişimlerdendir.",
 "P22","Öğrenci baba ile kızın farklı seçimlerini yalnız görselden görür."),
q("karar","uzun şıklı","KG8","orta","Voleybol antrenörü, oyuncularından antrenman sonrasında ter kokusunu önleyecek bir çanta hazırlamalarını istiyor. Dört oyuncunun çantası soyunma odasında açık duruyor.\n\n**Antrenörün isteğine uygun çanta ve gerekçesi hangisidir?**",
 ["1. çanta; ter ve kir yıkanıp kurulanır, terli giysi temiziyle değiştirilir.","2. çanta; parfüm sıkılınca terli tişörtteki kir ve bakteriler yok olur.","4. çanta; kalın kazak ter bezlerinin çalışmasını durdurup kokuyu önler.","3. çanta; telefon ve atıştırmalık dinlenmeyi sağlayıp terlemeyi bitirir."],
 [None,"Kokuyu bastırmayı temizlenmek sanır; parfüm teri ve giysideki kiri uzaklaştırmaz.","Kalın giysi vücudu daha çok ısıtır; ter bezlerini durdurmaz, terlemeyi artırır.","Dinlenmek terlemeyi azaltsa da vücuttaki ve giysideki teri temizlemez."],
 "Ergenlikte ter bezleri daha çok çalışır; ter deride kalınca bakterilerin etkisiyle koku oluşur. 1. çantadaki sabun ve havlu teri ve kiri uzaklaştırmaya, temiz tişört de ıslak giysiyi değiştirmeye yarar. 2. çantadaki parfüm yalnız kokuyu bir süre örter.",
 "P23","Öğrenci çantaların içindekileri yalnız görselden belirler."),
q("olumsuz_kok","görselli","KG8","orta","Rehber öğretmen, üzüntülü bir günün ardından aynı gencin yapabileceği dört davranışı resimlerle gösteriyor. Öğrencilerden, duygularla baş etmenin sağlıklı olmayan yollarını bulmalarını istiyor.\n\n**Hangi resimlerdeki davranışlar sağlıklı bir yol <u>değildir</u>?**",
 ["2 ve 4","1 ve 3","1 ve 4","2 ve 3"],
 [None,"Olumsuz soruyu gözden kaçırır; dedesiyle konuşmak ve spor yapmak sağlıklı yollardır.","4. resim için doğrudur ama güvenilen bir büyükle konuşmak rahatlatıcı ve sağlıklıdır.","2. resim için doğrudur; ancak arkadaşlarıyla spor yapmak sağlıklı bir yoldur."],
 "2. resimde genç öfkesini sandalyeye ve kardeşine yöneltmekte, 4. resimde yemek yemeden karanlık odaya kapanıp yardımı geri çevirmektedir. Bunlar sağlıklı yollar değildir. 1. resimdeki gibi güvenilen biriyle konuşmak ve 3. resimdeki gibi spor yapmak ise önerilir.",
 "P24","Öğrenci gencin dört davranışını yalnız resimlerden belirler."),
q("neden_sonuc","görselli","KG18","kolay","Arda on üç yaşına girdiğinden beri annesi evde yeni bir kural uyguluyor. Arda ile annesinin arasında bir sorun yoktur.\n\n**Annenin görseldeki davranışı, Arda'nın hangi gereksinimine saygı duyduğunu gösterir?**",
 ["Kendine ait bir alanının olmasına","Arkadaşlarıyla daha sık buluşmasına","Boyuna uygun bir oda almasına","Duygularını günlüğe yazmasına"],
 [None,"Odada arkadaşı yoktur; anne kapıda yalnız Arda'dan izin beklemektedir.","Kapıyı çalıp beklemek odanın büyüklüğüyle ya da boy uzamasıyla ilgili değildir.","Arda defterine çizim yapmaktadır; annenin beklemesi defterle değil, odaya izinsiz girmemekle ilgilidir."],
 "Anne kapalı kapıyı açıp girmemekte, çalıp beklemektedir. Arda odasında sakin sakin kendi işiyle uğraşmaktadır. Ergenlikte kişi kendine ait bir alan ister ve zaman zaman yalnız kalmak isteyebilir; kapıyı çalmak bu gereksinime saygıdır.",
 "P25","Öğrenci annenin kapıyı çalıp beklediğini yalnız görselden görür."),
]
T+=[
q("veri_yorumlama","grafikli","KG15","zor","Okulun soru kutusundan ergenlikle ilgili 52 soru çıkıyor. Rehber öğretmen önce bütün öğrencilere ortak bir seminer verecek ve bu seminerde yalnız kızlarla erkeklerde ortak görülen değişimlere ait soruları yanıtlayacaktır.\n\n**Ortak seminerde kaç soru yanıtlanacaktır?**",
 ["25","34","42","52"],
 ["Yalnız bedensel ortak konuları toplar (14 + 11); duyguların çabuk değişmesini ortak saymaz.",None,"Adet kanamasını da ortak konu sayar: 34 + 8 = 42 bulur.","Konuları ayırmadan kutudan çıkan bütün soruları seminere katar."],
 "Önce ortak konular seçilir: sivilceler, boyun hızla uzaması ve duyguların çabuk değişmesi. Bu konulardaki sorular 14 + 11 + 9 = 34'tür. Adet kanaması kızlara; sesin belirgin kalınlaşması ile sakal ve bıyık çıkması erkeklere ait konulardır.",
 "P26","Öğrenci konulara ait soru sayılarını yalnız grafikten okur.",dogru="34"),
q("karar","bağlam","KG8","kolay","Tatilde kuzenlerinde kalan Koray, ilk kez tıraş olmak istiyor. Kuzeninin kullandığı tıraş bıçağını lavaboda görüyor ve onu kullanıp kullanamayacağını dayısına soruyor.\n\n**Dayısının vermesi gereken en uygun yanıt hangisidir?**",
 ["Kendine ait yeni bir tıraş bıçağı kullanmalısın.","Bıçağı suyla durulayıp sonra kullanabilirsin.","Akraba olduğunuz için bıçağı paylaşabilirsiniz.","Bıçağı yalnız bir kez kullanırsan sorun olmaz."],
 [None,"Suyla durulamak bıçaktaki kan ve mikropları tümüyle uzaklaştırmaz.","Mikropların bulaşması akraba olup olmamaya bağlı değildir.","Tek kullanım sırasında oluşan küçük bir kesik bile mikrobun geçmesine yetebilir."],
 "Tıraş bıçağı deride gözle zor görülen kesikler açabilir. Ortak kullanılan bıçakla kandaki mikroplar bir kişiden ötekine geçebilir. Bu yüzden tıraş bıçağı, havlu ve diş fırçası gibi eşyalar kişiye özel olmalıdır."),
q("olumsuz_kok","grafikli","KG3","zor","Bir psikolog, 13 yaşındaki Naz ile 8 yaşındaki kardeşi Eren'den bir hafta boyunca her akşam duygularına 1 ile 5 arasında puan vermelerini istiyor.\n\n**Bu grafikten hangi sonuca <u>ulaşılamaz</u>?**",
 ["Bütün 13 yaşındakilerin duyguları Naz'ınki kadar değişir.","Naz'ın puanları Eren'in puanlarından daha çok dalgalanmıştır.","Eren'in verdiği en düşük puan, Naz'ınkinden yüksektir.","Naz bir hafta içinde iki kez en düşük puanı vermiştir."],
 [None,"Naz'ın puanları 1 ile 5, Eren'inkiler 3 ile 4 arasında değişmiştir; bu sonuca ulaşılır.","Eren'in en düşük puanı 3, Naz'ınki 1'dir; bu sonuç grafikten okunur.","Naz salı ve cumartesi günleri 1 puan vermiştir; bu sonuç grafikte vardır."],
 "Grafikte yalnız iki çocuğun bir haftalık puanı vardır. Tek kişiden yola çıkarak aynı yaştaki herkes için yargıya varılamaz; bunun için çok sayıda gençten veri toplamak gerekir. Öteki üç sonuç doğrudan grafikteki noktalardan çıkarılır.",
 "P28","Öğrenci iki kardeşin puanlarını yalnız grafikten okur."),
q("grafik_yorumlama","grafikli","KG13","zor","İlçe sağlık müdürlüğü, ergenlik seminerini öğrencilerin yarısından çoğunda ergenlik başlamadan önce vermek istiyor. Kızlar ve erkekler için seminer yaşı ayrı ayrı belirlenecektir.\n\n**Seminer en geç hangi yaşlarda verilmelidir?**",
 ["Kızlara 10, erkeklere 12 yaşında","Kızlara 11, erkeklere 13 yaşında","Kızlara 12, erkeklere 10 yaşında","Kızlara 10, erkeklere 11 yaşında"],
 [None,"Yarısından çoğunda başlamış olan ilk yaşları seçer (55 kız, 80 erkek); seminer bunlardan önce olmalıdır.","Kızların sütunuyla erkeklerin sütununu karıştırır; 12 yaşında 85 kızda ergenlik başlamıştır.","50 erkeği \"yarısından çok\" sayar; 50, tam yarısıdır ve 12 yaş koşula uyar."],
 "100 kızdan 10 yaşında 30'unda, 11 yaşında 55'inde ergenlik başlamıştır; yarıyı aşmadan önceki son yaş 10'dur. Erkeklerde 12 yaşında 50, 13 yaşında 80 kişi vardır; 50 yarısından çok olmadığı için en geç yaş 12'dir.",
 "P29","Öğrenci yaşa göre öğrenci sayılarını yalnız grafikten okur."),
q("hata_bulma","tablolu","KG4","kolay","Ders sonunda Melike, beş ergenlik değişimini çizelgeye işaretleyip öğretmenine gösteriyor. Öğretmeni işaretlerden birinin yanlış yere konduğunu söylüyor.\n\n**Melike hangi satırı düzeltmelidir?**",
 ["1. satır","2. satır","3. satır","4. satır"],
 ["Ter bezleri vücudun bir yapısıdır; bedensel olarak işaretlenmesi doğrudur.","Yalnız kalma isteği duygu ve düşünceyle ilgilidir; ruhsal işareti yerindedir.",None,"Kıllanma vücutta gözle görülen bir değişimdir; bedensel işareti doğrudur."],
 "Beğenilmeye önem verme, kişinin duygu ve düşünceleriyle ilgili olduğundan ruhsal bir değişimdir. Çizelgede ise bedensel sütuna işaretlenmiştir. Ter bezlerinin çalışması ve kıllanma bedensel, yalnız kalma isteği ve çabuk öfkelenme ruhsaldır.",
 "P30","Öğrenci işaretlerin yerini yalnız çizelgeden görür.",dogru="3. satır"),
q("arastirma_tasarimi","görselli","KG9","orta","Pelin, sınıf arkadaşlarına uygulayacağı anketin formunu hazırlıyor. Öğretmeni, anketin adsız doldurulmasını ve yalnız amaca hizmet eden soruların kalmasını istiyor.\n\n**Pelin formdan hangi soruyu çıkarmalıdır?**",
 ["1. soru","2. soru","3. soru","4. soru"],
 [None,"Arkadaşlara ayrılan sürenin değişmesi ilgilerdeki değişimi gösterir; amaca uygundur.","Duyguların değişme sıklığı anketin amacında açıkça yer alan konudur.","Kendi kararını verme isteği ruhsal bir değişimdir ve kimliği açığa çıkarmaz."],
 "Anketin amacı ilgi ve duygulardaki değişimi öğrenmektir. Ad, soyadı ve ev adresi bu amaca katkı sağlamaz; üstelik öğrencilerin kimliğini açığa çıkarır. Kişisel bilgilerin istenmesi, gençlerin içten yanıt vermesini de zorlaştırabilir.",
 "P31","Öğrenci anketin amacını ve sorularını yalnız formdan okur.",dogru="1. soru"),
q("genelleme","tablolu","KG14","zor","Poster grubundaki altı gönüllü öğrenci, yaşadıkları değişimleri tabloya yazıyor (K: kız, E: erkek). Grup, posterin sonuç bölümüne tablodaki altı kişinin verisine uyan tek bir cümle yazacaktır.\n\n**Sonuç bölümüne hangi cümle yazılmalıdır?**",
 ["Boy uzaması ortaktır; belirgin ses kalınlaşması erkeklerde görülmüştür.","Sivilce yalnız erkeklerde, boy uzaması ise yalnız kızlarda görülmüştür.","Belirgin kalça genişlemesi ortaktır; sivilce ise hiç kimsede görülmemiştir.","Bütün değişimler kızlarda ve erkeklerde aynı biçimde görülmüştür."],
 [None,"Aylin'in satırına bakmaz; bir kızda da sivilce vardır ve boy uzaması herkeste görülmüştür.","Kalça genişlemesi yalnız üç kızda vardır; sivilce de üç öğrencide görülmüştür.","Ses ve kalça satırlarını göz ardı eder; bu değişimler tek bir cinsiyette toplanmıştır."],
 "Boy uzaması altı öğrencinin tamamında \"var\"dır; ortaktır. Sesin belirgin kalınlaşması Cihan, Doruk ve Ferit'te, yani yalnız erkeklerde görülmüştür. Sivilce hem Aylin'de hem Cihan ve Ferit'te olduğundan tek cinsiyete özgü değildir.",
 "P32","Öğrenci her öğrencinin değişimlerini yalnız tablodan alır."),
q("karsilastirma","bağlam","KG2","zor","Sekiz yaşındaki Yiğit ile on dört yaşındaki ağabeyi, son bir yılda kendilerinde neyin değiştiğini konuşuyor. Anneleri şöyle diyor: \"Bu değişim ikinizde de var. Ama ağabeyinde ergenlikle birlikte çok daha hızlandı.\"\n\n**Anne hangi değişimden söz ediyor olabilir?**",
 ["Boyun uzamasından","Sakal çıkmasından","Sperm üretiminden","Sesin çatallanmasından"],
 [None,"Sakal ergenlikte çıkmaya başlar; sekiz yaşındaki Yiğit'te görülmesi beklenmez.","Sperm üretimi ergenlikle başlar; çocuklukta var olan bir değişim değildir.","Ses telleri ergenlikte belirgin değişir; sekiz yaşında çatallanma beklenmez."],
 "Annenin sözünde iki koşul vardır: değişim çocuklukta da görülecek ve ergenlikte hızlanacaktır. Boy, bebeklikten beri uzar; ergenlikte ise uzama hızı artar. Sakal çıkması, sperm üretimi ve sesin çatallanması ergenlikte yeni ortaya çıkan değişimlerdir."),
q("veri_yorumlama","grafikli","KG7","zor","Halk oyunları ekibinin terzisi, K ve L adlı iki dansçının 10 ve 15 yaşındaki ölçülerini karşılaştırıyor. Dansçılardan biri kız, öteki erkektir ve ölçüleri ergenliğe özgü tipik değişimleri göstermektedir.\n\n**Terzinin ölçülerine göre dansçılarla ilgili hangi yorum doğrudur?**",
 ["K erkektir; omuz genişliği L'ninkinden daha çok artmıştır.","K kızdır; kalça çevresi L'ninkinden daha az artmıştır.","L erkektir; kalça çevresi K'ninkinden daha çok artmıştır.","L kızdır; omuz genişliği K'ninkinden daha çok artmıştır."],
 [None,"Ölçüyü doğru okur ama kalçanın belirgin genişlemesinin kızlarda görüldüğünü ters yorumlar.","Artışı doğru okur; ancak kalçaların belirgin genişlemesini erkeklere özgü sanır.","Cinsiyeti doğru bulur, veriyi yanlış okur; L'nin omzu 4 cm, K'nınki 10 cm artmıştır."],
 "K'nın omzu 31 cm'den 41 cm'ye (10 cm), L'ninki 35 cm'ye (4 cm) çıkmıştır. Kalça çevresi K'da 7 cm, L'de 18 cm artmıştır. Ergenlikte omuzların belirgin genişlemesi erkeklerde, kalçaların belirgin genişlemesi kızlarda görülür; K erkek, L kızdır.",
 "P34","Öğrenci dansçıların ölçülerini yalnız grafikten okur."),
q("dy_dizisi","görselli","KG8","kolay","Bilim kampındaki sandığın dört halkalı bir kilidi vardır. Her halka, karşısındaki cümle doğruysa \"D\", yanlışsa \"Y\" harfine getirilince sandık açılmaktadır.\n\n**Sandığı açan harf sırası hangisidir?**",
 ["D - Y - D - Y","D - D - D - Y","Y - Y - D - D","D - Y - Y - D"],
 [None,"Arkadaşa önem vermeyi bedensel sayar; oysa bu, ruhsal bir değişimdir.","Ter bezlerinin daha çok çalıştığını yanlış, başlama yaşının aynı olduğunu doğru sayar.","Üreme yeteneğinin ergenlikte kazanıldığını yanlış sanır, kişisel farkları da göz ardı eder."],
 "Ter bezleri ergenlikte daha çok çalışır (D). Arkadaşa daha çok önem verme ruhsal bir değişimdir (Y). Üreme yeteneği ergenlikte kazanılır (D). Ergenliğin başlama yaşı kişiden kişiye değişir (Y).",
 "P35","Öğrenci halkalara ait cümleleri yalnız görselden okur."),
q("karar","tablolu","KG3","orta","Badminton oynayan Sarp, haftalık bakım çizelgesini okul hemşiresine gösteriyor. Yaptığı işleri \"+\" ile işaretlemiştir. Hemşire, çizelgeye bakarak yalnız eksik olan alışkanlık için öneride bulunuyor.\n\n**Hemşirenin önerisi hangisidir?**",
 ["Spor yaptığın günlerde de duş almalısın.","Yüzünü yıkamayı her güne yaymalısın.","İç çamaşırını daha sık değiştirmelisin.","Terlememek için sporu bırakmalısın."],
 [None,"Yüz yıkama satırında yedi gün de işaretlidir; bu alışkanlık eksik değildir.","İç çamaşırı satırında her gün işaret vardır; bu konuda eksik görünmez.","Terlemeyi önlemek için sporu bırakmak sağlıklı değildir; çözüm spordan sonra temizlenmektir."],
 "Sarp pazartesi, çarşamba ve cuma günleri spor yapmış, ancak bu günlerin hiçbirinde duş almamıştır; duş işareti yalnız pazar günündedir. Yüz yıkama, diş fırçalama ve iç çamaşırı değiştirme satırları tamdır. Ergenlikte terleme arttığı için spor sonrası duş önemlidir.",
 "P36","Öğrenci hangi alışkanlığın eksik olduğunu yalnız çizelgeden bulur."),
q("gorus_degerlendirme","uzun şıklı","KG18","orta","Sağlık dergisinin okur köşesine şu mektup gelmiştir: \"Ben 12 yaşında bir kızım. Arkadaşlarımın çoğunda adet kanaması başladı, bende başlamadı. Kendimi onlardan geride hissediyorum.\"\n\n**Dergideki uzmanın vereceği en uygun yanıt hangisidir?**",
 ["Başlama yaşı kişiden kişiye değişir; merak ettiklerini ailenle ya da okul hemşiresiyle konuşabilirsin.","Arkadaşlarından geç kalman hastalıktır; bir an önce onların kullandığı ilaçları kullanmalısın.","Bu değişim yalnız bazı kızlarda görülür; bu yüzden konuyu kimseyle konuşmana gerek yoktur.","Başlama yaşı beslenmeyle ayarlanır; arkadaşlarınla aynı yemekleri yersen fark kapanır."],
 [None,"Kişisel farkı hastalık sayar; doktora danışmadan ilaç kullanmak ise zararlı olabilir.","Adet kanaması sağlıklı gelişen kızlarda beklenen bir değişimdir; soru sormak da yararlıdır.","Aynı yemekleri yemek başlama yaşını eşitlemez; hormonlar ve kalıtım gibi etkenler de rol oynar."],
 "Ergenlik değişimleri ortak olsa da başlama yaşı kişiden kişiye değişir. 12 yaşında adet kanamasının başlamamış olması olağandır. Uygun yanıt hem bu bilgiyi verir hem de merak edilenlerin aileye ya da sağlık çalışanına sorulmasını önerir."),
q("olumsuz_kok","bağlam","KG8","kolay","Belediyenin gençlik merkezi, \"Ergenliği Sağlıklı Geçirelim\" başlıklı bir pano hazırlıyor. Panoya asılacak öneriler asılmadan önce bir hekim tarafından inceleniyor.\n\n**Hekim hangi önerinin panoya asılmasını <u>istemez</u>?**",
 ["Hızlı kilo vermek için öğün atlayın.","Boyunuz uzarken süt ürünleri tüketin.","Düzenli olarak spor yapın ve hareket edin.","Sizi üzen konuları bir büyüğünüze anlatın."],
 [None,"Süt ürünlerindeki kalsiyum, hızla uzayan kemikler için gereklidir; öneri uygundur.","Hareket etmek kas ve kemik gelişimine katkı sağlar; hekim bu öneriyi destekler.","Duyguları güvenilen biriyle paylaşmak ruh sağlığını korur; öneri yerindedir."],
 "Ergenlikte vücut hızla büyüdüğü için yeterli enerji ve besin alınmalıdır. Öğün atlamak büyümeyi ve günlük yaşamı olumsuz etkileyebilir. Süt ürünleri tüketmek, spor yapmak ve sorunları güvenilen biriyle konuşmak ise sağlıklı önerilerdir."),
q("arastirma_tasarimi","bağlam","KG11","zor","Gökçe, \"Ergenliğe girenler, arkadaşlarının düşüncesine ergenliğe girmeyenlerden daha çok önem verir.\" hipotezini sınamak istiyor. Katılımcılara giysi seçerken kime danıştıklarını soracaktır.\n\n**Hipotezi sınamak için hangi iki grubu karşılaştırması en uygundur?**",
 ["8 yaşındaki 40 çocuk ile 14 yaşındaki 40 genç","14 yaşındaki 40 kız ile 14 yaşındaki 40 erkek","14 yaşındaki 40 genç ile 40 yaşındaki 40 yetişkin","8 yaşındaki 5 çocuk ile 14 yaşındaki 75 genç"],
 [None,"Bu karşılaştırma cinsiyetin etkisini gösterir; iki grup da ergenlik dönemindedir.","Yetişkinler ergenliği tamamlamıştır; hipotez ergenliğe girmemiş çocuklarla karşılaştırma ister.","Yaşlar uygundur ama 5 çocuk çok azdır; grupların kişi sayıları arasındaki fark karşılaştırmayı zorlaştırır."],
 "Hipotezde değişen, ergenliğe girmiş olup olmamaktır. Bu yüzden bir grup ergenlik öncesinden, öteki ergenlik döneminden seçilmeli, kişi sayıları da yeterli ve eşit olmalıdır. 8 yaşındaki 40 çocuk ile 14 yaşındaki 40 genç bu koşulları sağlar."),
q("oncullu_cikarim","öncüllü","KG2","kolay","Drama kulübü, ergenlik döneminden üç kısa sahne hazırlıyor.\n\nI. Genç, arkadaşının küçük bir şakasına çok alınıyor.\nII. Gencin sesi telefonda konuşurken birden çatallanıyor.\nIII. Genç, hafta sonu planını kendisi yapmak istiyor.\n\n**Hangi sahneler ruhsal değişimleri canlandırmaktadır?**",
 ["Yalnız I","I ve II","I ve III","II ve III"],
 ["Kendi planını yapma isteğinin de ruhsal değişim olduğunu gözden kaçırır.","Sesin çatallanmasını duyguyla ilgili sanır; bu, ses tellerindeki bedensel değişimin sonucudur.",None,"Çabuk alınmayı atlar, ses tellerindeki bedensel değişimi ise ruhsal sayar."],
 "Çabuk alınma duygularla, kendi planını yapma isteği bağımsızlıkla ilgilidir; ikisi de ruhsal değişimdir. Sesin çatallanması ise ses tellerinin büyümesinden kaynaklanan bedensel bir değişimdir. Bu nedenle I ve III seçilir.",dogru="I ve III"),
q("hata_bulma","bağlam","KG10","zor","Tolga, posterine \"Ergenlikte herkesin yüzünde sivilce çıkar.\" yazıyor. Yirmi arkadaşına sorduğunda ise on ikisi sivilcesi olduğunu, sekizi olmadığını söylüyor.\n\n**Tolga'nın cümlesini topladığı veriye uygun duruma getiren düzeltme hangisidir?**",
 ["\"Herkesin\" yerine \"birçok gencin\" yazmak","\"Herkesin\" yerine \"hiç kimsenin\" yazmak","\"Ergenlikte\" yerine \"yalnız çocuklukta\" yazmak","\"Sivilce çıkar\" yerine \"kırışıklık oluşur\" yazmak"],
 [None,"On iki kişide sivilce olduğunu göz ardı eder; bu cümle de veriyle çelişir.","Veri ergenlik dönemindeki gençlerden toplanmıştır; dönemi değiştirmek hatayı gidermez.","Kırışıklık veride hiç geçmez; hatalı olan değişimin adı değil, \"herkes\" genellemesidir."],
 "20 kişiden 8'inde sivilce olmaması \"herkes\" sözcüğünü geçersiz kılar. 12 kişide görülmesi ise sivilcenin sık rastlanan bir değişim olduğunu gösterir. Veriye uygun genelleme \"Ergenlikte birçok gencin yüzünde sivilce çıkar.\" biçimindedir."),
q("siniflandirma","bağlam","KG2","kolay","**Aşağıdakilerden hangisi ergenlikte ilk kez kazanılan bir özelliktir?**",
 ["Üreme yeteneği","Boy uzaması","Dişlerin çıkması","Yürüme becerisi"],
 [None,"Boy bebeklikten beri uzar; ergenlikte yalnız uzama hızı artar.","Süt dişleri bebeklikte, kalıcı dişlerin çoğu çocuklukta çıkar.","Yürüme becerisi bebekliğin sonuna doğru kazanılır, ergenlikle ilgili değildir."],
 "Ergenlikte eşeysel hormonların artmasıyla üreme hücreleri olgunlaşır ve üreme yeteneği kazanılır. Boy uzaması çocuklukta da vardır, ergenlikte yalnız hızlanır. Diş çıkarma ve yürüme ise daha erken dönemlerde gerçekleşir.",baglam=False),
q("oncullu_cikarim","öncüllü","KG8","orta","I. Göğüslerin gelişmesi\nII. Koltuk altında kıllanma\nIII. Adet kanamasının başlaması\n\n**Yukarıdaki ergenlik değişimlerinden hangileri yalnız kızlarda beklenir?**",
 ["Yalnız I","I ve II","I ve III","I, II ve III"],
 ["Adet kanamasının da yalnız kızlarda görüldüğünü gözden kaçırır.","Kıllanmayı kızlara özgü sanır; koltuk altında kıllanma erkeklerde de görülür.",None,"Üç değişimin de kızlarda görülmesine bakar; oysa kıllanma ortak bir değişimdir."],
 "Göğüslerin gelişmesi ve adet kanamasının başlaması kızlara özgü ergenlik değişimleridir. Koltuk altında kıllanma kızlarda görülür ama erkeklerde de görüldüğü için ortaktır. \"Yalnız\" sözcüğü bu yüzden II'yi dışarıda bırakır.",dogru="I ve III",baglam=False),
q("siniflandirma","uzun şıklı","KG7","orta","**Hangi seçenekte bir ortak bedensel, bir ortak ruhsal ve bir de yalnız erkeklerde görülen değişim bu sırayla verilmiştir?**",
 ["Terlemenin artması - çabuk öfkelenme - sakal çıkması","Çabuk öfkelenme - terlemenin artması - sakal çıkması","Kalçaların genişlemesi - yalnız kalma isteği - sivilce çıkması","Boyun hızla uzaması - sivilce çıkması - sperm üretimi"],
 [None,"Değişimler doğrudur ama bedensel olanla ruhsal olanın yeri değişmiştir.","Kalçaların belirgin genişlemesi kızlarda görülür, sivilce ise yalnız erkeklere özgü değildir.","Sivilce ruhsal değil bedensel bir değişimdir; ikinci sıraya duyguyla ilgili bir değişim gelmelidir."],
 "Terlemenin artması kızlarda ve erkeklerde görülen bedensel, çabuk öfkelenme iki cinsiyette görülen ruhsal bir değişimdir. Sakal çıkması ise erkeklere özgüdür. Sıralama istenen \"ortak bedensel - ortak ruhsal - erkeklere özgü\" düzenine uyar.",baglam=False),
q("varsayim","bağlam","KG5","orta","Yüzme takımında 12 yaşındaki Nehir, aynı yaştaki Batu'dan daha uzundur ve yarışları önde bitirmektedir. İkisi de aynı sayıda antrenman yapmaktadır. Batu \"Demek ki hep geride kalacağım.\" diye üzülmektedir.\n\n**Antrenörün Batu'ya yapacağı en doğru açıklama hangisidir?**",
 ["Hızlı büyümen daha sonra başlayabilir; aradaki fark zamanla değişebilir.","Kızların boyu her yaşta erkeklerden uzundur; aradaki fark hiç değişmez.","Boyun ilk ergenlikte belirlenir; bu yaştan sonra daha fazla uzamazsın.","Hızlı büyümen ancak antrenmanı bırakırsan başlar; bu yıl dinlenmelisin."],
 [None,"12 yaşındaki durumu her yaşa geneller; erkeklerde hızlı büyüme genellikle daha geç başlar.","12 yaş erkeklerde çoğunlukla hızlı uzamanın başıdır; boy uzaması yıllarca sürer.","Spor yapmak büyümeyi durdurmaz; düzenli hareket sağlıklı gelişime katkı sağlar."],
 "Hızlı büyüme kızlarda çoğunlukla erkeklerden daha erken başlar. Nehir'in 12 yaşında daha uzun olması bununla açıklanabilir. Batu'nun hızlı büyümesi ilerleyen yıllarda başlayabileceği için bugünkü fark kalıcı sayılmaz."),
q("veri_yorumlama","bağlam","KG9","orta","Ergenlik dönemindeki üç gencin son bir yılda yaşadığı değişimlerden bazıları şöyledir:\nX: Boyu 8 cm uzadı, yüzünde sivilceler çıktı.\nY: Adet kanaması başladı, terlemesi arttı.\nZ: Sakalları çıktı, daha çabuk öfkelenmeye başladı.\n\n**Bu bilgilerle cinsiyeti belirlenemeyen kişi ya da kişiler hangi seçenekte verilmiştir?**",
 ["Yalnız X","Yalnız Y","X ve Z","X, Y ve Z"],
 [None,"Adet kanaması yalnız kızlarda görüldüğü için Y'nin kız olduğu bellidir.","Z'nin çabuk öfkelenmesine takılır; oysa sakal çıkması onun erkek olduğunu gösterir.","Her gençte ortak bir değişim bulunmasına bakar, cinsiyete özgü değişimleri değerlendirmez."],
 "X'in iki değişimi de (boy uzaması ve sivilce) kızlarda ve erkeklerde görülür; bu bilgi cinsiyetini belirlemeye yetmez. Y'de adet kanaması, Z'de sakal çıkması cinsiyete özgü değişimlerdir. Y kız, Z erkektir."),
q("karar","bağlam","KG18","orta","Yeni arkadaş grubuna girmek isteyen Ozan'a gruptakiler, \"Bizden olmak istiyorsan sigarayı denemelisin.\" diyor. Ozan hem gruba girmek istiyor hem de sağlığına zarar vermek istemiyor.\n\n**Ozan'ın durumunu ve yapması gerekeni doğru anlatan açıklama hangisidir?**",
 ["Gruba girme isteği olağandır; zararlı öneriye \"hayır\" demelidir.","Gruba girme isteği hastalıktır; arkadaşlarından uzak durmalıdır.","Gruba girme isteği olağandır; bir kez denemesinde sakınca yoktur.","Gruba girme isteği yanlıştır; durumu herkesten gizlemelidir."],
 [None,"Ergenlikte arkadaş grubuna ait olmak istemek hastalık değil, sık görülen ruhsal bir değişimdir.","İsteği doğru yorumlar ama öneri zararlıdır; sigara ilk denemeden başlayarak sağlığa zarar verir.","Bu istek yanlış değildir; baskı gördüğünde güvendiği bir yetişkine anlatması gerekir."],
 "Ergenlikte arkadaşlara ve bir gruba ait olmaya verilen önem artar; Ozan'ın isteği olağandır. Ancak bu istek zararlı bir davranışı kabul etmeyi gerektirmez. Ozan \"hayır\" diyebilir, gerekirse güvendiği bir yetişkinden destek alabilir."),
q("neden_sonuc","bağlam","KG17","orta","Ortaokula giden Ceylin, bir yılda 8 cm uzamış ve 5 kg almıştır. Bunun üzerine akşam yemeklerini bırakmayı düşünüyor. Diyetisyen, boyuna göre ağırlığının uygun olduğunu söylüyor.\n\n**Diyetisyen, Ceylin'deki kilo artışını nasıl açıklamalıdır?**",
 ["Kemik, kas ve diğer dokuların büyümesiyle vücut ağırlığı da artar.","Boy uzadıkça vücut ağırlığı azalır; bu artış bir ölçüm hatasıdır.","Ağırlık artışı yalnız erkeklerde beklenir; kızlarda hastalık belirtisidir.","Ağırlık artışı yalnız su birikmesinden olur; yemekle ilgisi yoktur."],
 [None,"Büyüyen vücutta doku miktarı artar; bu yüzden boyla birlikte ağırlığın artması beklenir.","Ağırlık artışı kızlarda da erkeklerde de görülen ortak bir ergenlik değişimidir.","Artışın temelinde dokuların büyümesi vardır; büyüme için yeterli beslenmek gerekir."],
 "Ergenlikte hızla uzayan vücutta kemik, kas ve diğer dokular da büyür; ağırlık bunun doğal sonucu olarak artar. Ceylin'in ağırlığı boyuna uygundur. Akşam yemeğini bırakmak, büyümek için gereken besinlerin eksik alınmasına yol açabilir."),
q("neden_sonuc","bağlam","KG7","kolay","Sude, arkadaşlarının göreceği bir fotoğrafı paylaşmadan önce saçını üç kez düzeltiyor. \"Acaba nasıl görünüyorum, ne derler?\" diye defalarca aynaya bakıyor. Geçen yıl ise fotoğraflarına hiç aldırmıyordu.\n\n**Sude'nin davranışı hangi ruhsal değişime örnektir?**",
 ["Beğenilmeye ve dış görünüşe önem verme","Tek başına kalmayı ve sessizliği isteme","Kararlarında ailesinden bağımsız olma","Üzüntü ve sevinci art arda yaşama"],
 [None,"Sude yalnız kalmaya çalışmamakta, tersine fotoğrafını arkadaşlarına göstermek istemektedir.","Metinde ailesinin karıştığı ya da Sude'nin karşı çıktığı bir karar yoktur.","Anlatılan, duyguların hızla değişmesi değil, başkalarının düşüncesini merak etmesidir."],
 "Sude saçını tekrar tekrar düzeltmekte ve arkadaşlarının ne diyeceğini düşünmektedir. Geçen yıl önemsemediği görünüşüne bu yıl önem vermesi, ergenlikte beğenilme isteğinin artmasına örnektir."),
q("hata_bulma","uzun şıklı","KG9","zor","Deniz, futbol takımındaki 6 erkek arkadaşıyla görüşüyor. Hepsinde ergenlik 13 yaşında başlamıştır. Deniz raporuna \"Türkiye'deki bütün gençlerde ergenlik 13 yaşında başlar.\" yazıyor.\n\n**Deniz'in raporundaki temel sorun ve çözümü hangisidir?**",
 ["Az sayıda ve tek cinsiyetten kişiyle görüşmüştür; farklı okullardan kız ve erkeklere sormalıdır.","Gençlerle yüz yüze görüşmüştür; aynı 6 arkadaşına bu kez yazılı bir anket uygulamalıdır.","Yaşları sayıyla yazmıştır; raporda \"13 yaş\" yerine \"ergenlik yaşı\" sözünü kullanmalıdır.","Aynı yaşı bulmuştur; sonuçlar farklı çıkana kadar yalnız takımdaki arkadaşlarına sormalıdır."],
 [None,"Aynı 6 kişiye başka bir araçla sormak, grubun küçük ve tek cinsiyetten olmasını değiştirmez.","Sayısal veri yazmak hata değildir; sorun, verinin bütün gençleri temsil etmemesidir.","Sonucu istediği gibi çıkarmaya çalışmak bilimsel değildir; grup yine aynı takımla sınırlı kalır."],
 "Genelleme yapılan grup \"Türkiye'deki bütün gençler\", veri toplanan grup ise yalnız 6 erkektir. Kızlar ve başka yerlerdeki gençler hiç temsil edilmemiştir. Farklı okullardan çok sayıda kız ve erkekle görüşülürse daha güvenilir bir genelleme yapılabilir."),
]
# ---- OYSS
O+=[
o("genelleme","KG14","orta","Bir araştırma grubu, on üç yaşındaki dört öğrencinin son bir yılda yaşadığı değişimleri tabloya yazmıştır.",[
 ("Tablodaki dört öğrencinin tamamında görülen değişimleri yazınız.","Boy uzaması ve terlemenin artması.",2,"Değişimlerden yalnız birini yazan ya da ikisinin yanına yalnız kalma isteğini de ekleyen cevap 1 puan (yalnız kalma isteği Kız 2'de yoktur)."),
 ("Tablodaki değişimlerden hangilerinin cinsiyete özgü olduğunu belirleyiniz ve kararınızı bir veriyle destekleyiniz.","Bıyık çıkması erkeklere, adet kanaması kızlara özgüdür. Bıyık çıkması yalnız Erkek 1'de, adet kanaması yalnız Kız 1'de \"var\"dır.",3,"İki değişimi doğru cinsiyetle eşleyip tablodan veri göstermeyen cevap 2 puan; yalnız birini doğru eşleyen cevap 1 puan."),
 ("Kız 2'de adet kanamasının, Erkek 2'de bıyık çıkmasının henüz görülmemesinden yararlanarak ergenlikle ilgili bir genelleme yazınız.","Ergenlik değişimleri aynı yaştaki kişilerde aynı zamanda başlamaz; başlama zamanı kişiden kişiye değişir.",2,"Yalnız \"Kız 2 ve Erkek 2'de daha başlamamıştır\" diyerek genellemeye ulaşmayan cevap 1 puan.")],
 "P51","Öğrenci dört öğrencinin değişimlerini yalnız tablodan alır."),
o("neden_sonuc","KG17","orta","On üç yaşındaki Defne, hafta sonu için tiyatro kulübüne yazılmak istemekte, babası ise takvimi göstererek kendi hazırladığı planı önermektedir. Akşam yemeğinde görseldeki durum yaşanmıştır.",[
 ("Defne'nin bu durumda yaşadığı ruhsal değişimlerden ikisini görseldeki ipuçlarıyla açıklayınız.","Bağımsız olma/kendi kararını verme isteği: babasının planına karşı kendi seçtiği tiyatro kulübünü istemektedir. Çabuk öfkelenme ya da alınma: kollarını kavuşturmuş, yemeğini yemeden yüzünü çevirmiştir.",3,"İki değişimi yazıp yalnız birini görseldeki ipucuyla açıklayan cevap 2 puan; ipucu göstermeden bir değişim yazan cevap 1 puan."),
 ("Defne'nin isteğini kırıcı olmadan anlatabileceği iki cümle yazınız.","Örnek: \"Baba, tiyatroyu çok seviyorum, bu kulübe katılmak beni mutlu edecek. Planı birlikte yapsak olur mu?\" Suçlamadan duygusunu söyleyen ve uzlaşma öneren benzer cümleler kabul edilir.",2,"Duygusunu ya da isteğini suçlamadan anlatan tek cümle yazan cevap 1 puan; \"Bana karışamazsın\" gibi suçlayıcı cümlelere puan verilmez.")],
 "P52","Öğrenci aile bireylerinin tutumunu ve Defne'nin tepkisini yalnız görselden görür."),
o("grafik_yorumlama","KG1","zor","Hale ile kuzeni Hakan'ın 9-16 yaş arasındaki boyları doğum günlerinde ölçülmüş ve grafikte gösterilmiştir.",[
 ("Hale'nin ve Hakan'ın en çok uzadığı yaş aralıklarını, uzama miktarlarını hesaplayarak bulunuz.","Hale 11-12 yaş arasında 152 − 144 = 8 cm; Hakan 13-14 (161 − 153 = 8 cm) ve 14-15 yaş aralıklarında (169 − 161 = 8 cm) uzamıştır.",3,"İki kuzenden birinin aralığını ve uzama miktarını doğru bulan cevap 1 puan; ikisini de bulup Hakan için aralıklardan yalnız birini yazan cevap 2 puan."),
 ("Bu iki kuzenin hızlı büyüme zamanlarını karşılaştırınız.","Hale'nin hızlı büyümesi Hakan'ınkinden yaklaşık iki yıl önce olmuştur.",2,"Hale'nin önce hızlandığını yazıp aradaki süreyi belirtmeyen cevap 1 puan."),
 ("\"12 yaşında kız kuzen daha uzunsa yetişkinken de daha uzun olur.\" düşüncesinin doğruluğunu grafikteki verilerle değerlendiriniz.","Doğru değildir. 12 yaşında Hale 152 cm, Hakan 147 cm'dir; 14 yaşında boyları eşitlenmiş, 16 yaşında Hakan 173 cm, Hale 163 cm olmuştur.",2,"Düşüncenin doğru olmadığını söyleyip yalnız bir yaştaki boyları veri gösteren cevap 1 puan.")],
 "P53","Öğrenci iki kuzenin boylarını yalnız grafikten okur."),
o("arastirma_tasarimi","KG11","zor","Bir öğrenci grubu, \"Ergenlikte arkadaşlarla geçirilen süre çocukluktakine göre nasıl değişir?\" sorusuna yanıt arayacaktır. Okulda 2. ve 8. sınıf öğrencileri bulunmaktadır ve araştırma için iki hafta süre vardır.",[
 ("Grubun sınayabileceği bir hipotez yazınız.","Örnek: Ergenlik dönemindeki öğrenciler, okul dışında arkadaşlarıyla küçük çocuklardan daha uzun süre geçirir. (Yön belirten ve ölçülebilen başka hipotezler kabul edilir.)",2,"Çocukluk ile ergenliği karşılaştıran ama sürenin hangi yönde değişeceğini belirtmeyen cevap 1 puan."),
 ("Kimlerden, hangi araçla ve ne kadar süreyle veri toplanacağını gösteren bir araştırma planı hazırlayınız.","Örnek: 2. ve 8. sınıflardan eşit sayıda (ör. 20'şer) öğrenci seçilir; bir hafta boyunca okul dışında arkadaşlarıyla geçirdikleri dakikayı günlük çizelgeye adsız olarak yazmaları istenir; iki grubun ortalaması karşılaştırılır.",4,"Grupların seçimi, araç, süre ve karşılaştırma yolundan her biri 1 puandır; yalnız 8. sınıflardan veri toplanan planda grup seçimi puanı verilmez."),
 ("Katılımcıların özel yaşamına saygı göstermek için alınacak bir önlem yazınız.","Ad istememek, katılımı gönüllü yapmak, veli izni almak ya da yanıtları başkalarıyla paylaşmamak.",1,"Bu alt soruda kısmi puan yoktur; geçerli bir önlem yazan cevap tam puan alır.")]),
o("hata_bulma","KG4","orta","Ergenlik konusunu özetleyen bir öğrenci, altı değişimi üç başlık altında topladığı bir kavram haritası çizmiştir.",[
 ("Kavram haritasında yanlış başlığın altına yazılan iki değişimi bulunuz.","Sivilce çıkması ve adet kanaması.",2,"Yanlış yerleştirilen değişimlerden yalnız birini bulan cevap 1 puan; doğru yerdeki bir değişimi de yanlış sayan cevaptan 1 puan düşülür."),
 ("Bulduğunuz değişimlerin hangi başlığa taşınması gerektiğini gerekçesiyle yazınız.","Sivilce \"Ortak\" başlığına taşınmalıdır; yağ bezleri kızlarda da erkeklerde de daha çok çalışır. Adet kanaması \"Yalnız kızlarda\" başlığına taşınmalıdır; yalnız kızlarda görülür.",3,"İki taşımayı da doğru yapıp yalnız birinin gerekçesini yazan cevap 2 puan; tek değişimi doğru taşıyan cevap 1 puan."),
 ("\"Ortak\" başlığına eklenebilecek bir ruhsal değişim yazınız.","Örnek: duyguların çabuk değişmesi, bağımsız olma isteği, arkadaşlara daha çok önem verme, yalnız kalma isteği.",1,"Bu alt soruda kısmi puan yoktur; terlemenin artması gibi bedensel bir değişim yazan cevaba puan verilmez.")],
 "P55","Öğrenci hangi değişimin hangi başlıkta olduğunu yalnız kavram haritasından görür."),
o("neden_sonuc","KG8","kolay","Maçtan yeni çıkan üç ergen basketbolcunun görseldeki davranışları, takımın sağlık sorumlusu tarafından değerlendirilecektir.",[
 ("Ter kokusunu önlemeye en uygun davranan oyuncuyu belirleyiniz ve gerekçenizi yazınız.","2. oyuncu; terini havluyla silmekte ve terli tişörtünü temiz, kuru tişörtle değiştirmeye hazırlanmaktadır.",2,"2. oyuncuyu seçip görselden bir gerekçe göstermeyen cevap 1 puan."),
 ("1. ve 3. oyuncuların davranışlarındaki yanlışları açıklayınız.","1. oyuncu ıslak tişörtünün üstüne kalın ceket giymektedir; ter kurumadan deride kalır, koku ve rahatsızlık oluşur. 3. oyuncu terini temizlemeden sprey sıkmaktadır; sprey kokuyu örter, teri ve bakterileri uzaklaştırmaz.",2,"İki oyuncudan yalnız birinin yanlışını doğru açıklayan cevap 1 puan."),
 ("Bu konunun ergenlikte neden daha önemli hâle geldiğini açıklayınız.","Ergenlikte ter bezleri daha çok çalışır; terleme arttığı için ter kokusu oluşma olasılığı da artar.",2,"\"Ergenler daha çok koku yapar\" diyerek ter bezlerinin çalışmasına değinmeyen cevap 1 puan.")],
 "P56","Öğrenci üç oyuncunun davranışını yalnız görselden belirler."),
o("gorus_degerlendirme","KG18","orta","Melis ile Onat, ergenliğin neden herkeste aynı olmadığını tartışmaktadır. İki öğrencinin görüşleri konuşma balonlarında verilmiştir.",[
 ("İki görüşün ortak yönünü yazınız.","İkisi de ergenlik değişimlerinde hormonların etkili olduğunu kabul etmektedir.",1,"Bu alt soruda kısmi puan yoktur; hormonların etkisini yazmayan cevaba puan verilmez."),
 ("Hangi öğrencinin görüşünün bilimsel bilgilere uygun olduğunu belirleyiniz ve günlük yaşamdan bir örnekle destekleyiniz.","Onat'ın görüşü uygundur. Örnek: Aynı sınıftaki iki kızdan birinde adet kanaması 11, ötekinde 13 yaşında başlayabilir.",3,"Onat'ı seçip kişisel farklardan söz eden ama örnek vermeyen cevap 2 puan; yalnız Onat'ı seçen cevap 1 puan."),
 ("Melis'in cümlesini bilimsel bilgilere uygun duruma getirerek yeniden yazınız.","Örnek: Ergenlikteki değişimler hormonların etkisiyle olur; ancak değişimlerin başlama zamanı ve hızı kişiden kişiye değişir.",2,"Yalnız \"herkes aynı zamanda yaşamaz\" diyerek hormonların etkisini cümleden çıkaran cevap 1 puan.")],
 "P57","Öğrenci iki görüşü yalnız balonlardan okur."),
o("karar","KG15","orta","Rehberlik servisine gelen imzasız bir notta şöyle yazmaktadır: \"14 yaşında bir erkeğim. Sesim konuşurken bir inceliyor, bir kalınlaşıyor. Sınıfta gülüyorlar diye parmak kaldırmıyorum. Bazen de durup dururken ağlamak istiyorum.\"",[
 ("Nottaki değişimleri bedensel ve ruhsal olarak sınıflandırınız.","Bedensel: sesin incelip kalınlaşması (çatallanması). Ruhsal: nedensiz ağlama isteği, çekinme ve duyguların çabuk değişmesi.",2,"Yalnız bedensel ya da yalnız ruhsal değişimi doğru yazan cevap 1 puan."),
 ("Bu öğrenciye, yaşadıklarının nedenini anlatan ve ona bir öneri sunan kısa bir yanıt yazınız.","Örnek: Ergenlikte ses tellerin uzayıp kalınlaşıyor, bu yüzden sesin bir süre çatallanabilir; bu geçicidir. Duyguların çabuk değişmesi de olağandır. Seni üzen konuları ailenle ya da rehber öğretmeninle konuşabilirsin.",3,"Nedeni doğru açıklayıp öneri yazmayan cevap 2 puan; yalnız \"üzülme, geçer\" düzeyinde kalan cevap 1 puan."),
 ("Sınıf arkadaşlarının bu öğrenciye nasıl davranması gerektiğine iki örnek veriniz.","Gülmeden dinlemek, konuşmasını tamamlamasına fırsat vermek, söz alması için yüreklendirmek gibi iki örnek.",2,"Saygılı davranışa tek örnek veren cevap 1 puan.")]),
o("veri_yorumlama","KG3","zor","Otuz kişilik bir sınıfa ergenlik semineri öncesinde ve sonrasında aynı üç bilgi sorulmuş, doğru bilenlerin sayısı grafikte gösterilmiştir.",[
 ("Seminerin en az etkili olduğu konuyu verilerle belirleyiniz.","Duygu değişimlerinin olağan olduğu bilgisi; doğru bilenler 15'ten 17'ye çıkmış, yalnız 2 kişi artmıştır. (Öteki konularda artış 15'er kişidir.)",2,"Konuyu doğru yazıp artış miktarını hesaplamayan cevap 1 puan."),
 ("Seminerden sonra ergenliğin başlama yaşıyla ilgili hâlâ yanlış bilgisi olan öğrenci sayısını hesaplayınız.","30 − 24 = 6 öğrenci.",1,"Bu alt soruda kısmi puan yoktur; 24 yazan cevap doğru bilenleri verdiği için puan almaz."),
 ("En az gelişme görülen konu için sınıfta yapılabilecek bir etkinlik tasarlayınız ve etkinliğin işe yarayıp yaramadığının nasıl anlaşılacağını yazınız.","Örnek: Öğrenciler ergenlikteki ani duygu değişimlerini canlandıran kısa sahneler oynar ve her sahneden sonra duygunun olağan olup olmadığı tartışılır. Etkinlikten sonra aynı soru yeniden sorulur; doğru bilen sayısı 17'nin üstüne çıkarsa etkinlik işe yaramıştır.",4,"Duygu değişimleriyle ilgili uygulanabilir etkinlik 2 puan, etkinlik sonrası ölçme yolu 1 puan, sonucu 17 kişiyle karşılaştırma 1 puandır.")],
 "P59","Öğrenci seminer öncesi ve sonrası sayıları yalnız grafikten okur."),
o("karsilastirma","KG2","kolay","Aynı ay doğmuş on üç yaşındaki iki arkadaş, Kuzey ile Rüzgâr, tiyatro provası için aynanın karşısındadır.",[
 ("İki arkadaşın görünüşlerindeki üç bedensel farkı yazınız.","Kuzey daha uzundur, omuzları daha geniştir, bıyıkları çıkmaya başlamıştır, alnında sivilceler vardır. (Üç fark yeterlidir.)",3,"Görselden doğru yazılan her bedensel fark 1 puandır; Rüzgâr'ın üzgün görünmesi bedensel fark sayılmaz."),
 ("Rüzgâr'ın kaygısını gidermek için ona söylenebilecek bilimsel bir açıklama yazınız.","Ergenliğin başlama zamanı ve hızı kişiden kişiye değişir. Rüzgâr'da bu değişimler daha geç başlayabilir; aynı yaşta olmak aynı görünmeyi gerektirmez.",2,"Yalnız \"Merak etme, senin de bıyığın çıkar\" diyen ve kişisel farktan söz etmeyen cevap 1 puan.")],
 "P60","Öğrenci iki arkadaşın bedensel farklarını yalnız görselden belirler."),
o("model_benzetme","KG12","zor","Bir öğrenci, ergenliği anlatmak için bir köprü modeli çizmiş ve modelde çocukluktan yetişkinliğe yürüyen aynı kişiyi üç kez göstermiştir.",[
 ("Köprünün iki ucunun ve köprü üzerindeki kişinin değişiminin neyi temsil ettiğini yazınız.","Sol uç çocukluğu, sağ uç yetişkinliği temsil eder. Kişinin giderek uzaması, ergenlikteki bedensel büyümeyi gösterir.",2,"Yalnız iki ucu ya da yalnız kişinin uzamasını doğru açıklayan cevap 1 puan."),
 ("Modelin ergenlikle ilgili gösteremediği iki özelliği yazınız.","Örnek: ruhsal değişimleri, kız ve erkeklerdeki farklı değişimleri, başlama yaşının kişiden kişiye değişmesini, hormonların etkisini göstermez.",2,"Gösterilemeyen tek özellik yazan cevap 1 puan; boy uzaması modelde bulunduğu için kabul edilmez."),
 ("Bu eksiklerden birini gidermek için modele eklenebilecek bir parçayı tasarlayınız ve parçanın neyi göstereceğini açıklayınız.","Örnek: Köprüye farklı noktalardan çıkan basamaklar eklenir; bu basamaklar herkesin ergenliğe aynı yaşta girmediğini gösterir.",3,"Eklenecek parçayı ve gösterdiği özelliği yazıp ikisi arasındaki ilişkiyi açıklamayan cevap 2 puan; yalnız parça adı yazan cevap 1 puan.")],
 "P61","Öğrenci modelin ögelerini yalnız çizimden görür."),
o("hipotez_sinama","KG10","orta","Bir internet sitesinde \"Ergenlikteki değişimlerin hepsi kötüdür ve bütün gençler aileleriyle kavga eder.\" cümlesi yer almaktadır. Bir öğrenci, sınıfındaki 25 kişiye sorduğunda 7 kişi ailesiyle sık tartıştığını, 18 kişi tartışmadığını söylemiştir.",[
 ("Sitedeki cümlenin ikinci bölümünün doğru olup olmadığını öğrencinin verisiyle değerlendiriniz.","Doğru değildir; 25 kişiden 18'i ailesiyle sık tartışmadığını söylemiştir. \"Bütün gençler\" genellemesi bu veriyle çürür.",2,"Doğru olmadığını söyleyip 18 ya da 7 kişilik veriyi kullanmayan cevap 1 puan."),
 ("Ergenlikte kazanılan iki olumlu özelliği yazarak cümlenin birinci bölümünü sınayınız.","Örnek: kendi kararlarını verebilme, sorumluluk alma, güçlü arkadaşlıklar kurma, bedenin güçlenmesi. Bu örnekler değişimlerin hepsinin kötü olmadığını gösterir.",2,"Tek olumlu özellik yazan cevap 1 puan."),
 ("Bu 25 kişilik veriden bütün gençler için kesin bir sonuç çıkarılıp çıkarılamayacağını gerekçesiyle açıklayınız.","Çıkarılamaz; veri tek bir sınıftan ve az sayıda kişiden toplanmıştır. Farklı yerlerden çok sayıda gence sorulmalıdır.",2,"\"Çıkarılamaz\" deyip grubun küçük ya da tek sınıf olduğunu belirtmeyen cevap 1 puan.")]),
o("siniflandirma","KG7","kolay","On iki yaşındaki bir öğrencinin aynı haftaya ait dört günlük notu verilmiştir.",[
 ("Günlükteki notlardan duyguların çabuk değiştiğini gösteren iki günü, yaşanan duyguları belirterek yazınız.","Örnek: Pazartesi üzgün, salı çok mutludur. (Çarşamba günü öfkelenmesi de kullanılabilir.)",2,"İki günü yazıp duyguların adını belirtmeyen ya da tek günü duygusuyla yazan cevap 1 puan."),
 ("Perşembe günkü notun hangi ruhsal değişime örnek olduğunu yazınız.","Yalnız kalma/kendine ait zaman isteme.",1,"Bu alt soruda kısmi puan yoktur; \"müzik sevgisi\" gibi ruhsal değişimi belirtmeyen cevaba puan verilmez."),
 ("Günlük tutmanın bu öğrenciye sağlayabileceği bir yararı açıklayınız.","Duygularını fark etmesine ve onları neyin etkilediğini görmesine yardım eder; böylece duygularıyla daha kolay baş edebilir.",2,"\"Rahatlar\" gibi bir yarar yazıp nedenini açıklamayan cevap 1 puan.")],
 "P63","Öğrenci günlere ait duyguları yalnız günlük notlarından okur."),
o("model_tasarimi","KG14","zor","Bir grup, ergenlik değişimlerini özetleyen üç sütunlu bir poster hazırlamaktadır. Resimli kartlar masadadır ama sütunların başlığı henüz yazılmamıştır.",[
 ("Kartların anlattığı değişimleri düşünerek üç sütuna uygun birer başlık öneriniz.","Yalnız kızlarda görülenler - yalnız erkeklerde görülenler - ortak görülenler.",2,"Başlıklardan yalnız ikisini uygun yazan ya da yalnız \"bedensel ve ruhsal\" ayrımı yapıp üçüncü sütunu boş bırakan cevap 1 puan."),
 ("Her sütuna masadaki kartlardan uygun birer örnek yerleştiriniz.","Kızlar: hijyenik ped paketi (adet kanaması). Erkekler: tıraş bıçağı (sakal çıkması) ya da mikrofon (sesin belirgin kalınlaşması). Ortak: boy işareti, ter damlası, sivilce, yarısı gülen yarısı üzgün yüz ya da iki arkadaş.",3,"Kendi başlığına uygun yerleştirilen her kart 1 puandır; sivilceyi yalnız bir cinsiyetin sütununa koyan cevaba o kart için puan verilmez."),
 ("Posterin altına, kartlardaki örüntüyü anlatan bir genelleme cümlesi yazınız.","Örnek: Ergenlikte bazı değişimler kızlara ya da erkeklere özgüdür; birçok bedensel ve ruhsal değişim ise ikisinde de ortaktır.",2,"Yalnız ortak ya da yalnız cinsiyete özgü değişimlerden söz eden cümle 1 puan.")],
 "P64","Öğrenci kartlardaki değişimleri yalnız görselden belirler."),
o("arastirma_tasarimi","KG8","orta","Bir okulda 200 öğrenciye \"Ergenlikle ilgili bilgiyi en çok nereden alıyorsun?\" diye sorulmuş, yanıtlar daire grafiğinde gösterilmiştir.",[
 ("Grafiğe göre bilgiyi internet videolarından alan öğrenci sayısını hesaplayınız.","200 öğrencinin %40'ı: 200 × 40 ÷ 100 = 80 öğrenci.",2,"%40 değerini doğru okuyup işlemi kurduğu hâlde sonucu yanlış bulan cevap 1 puan."),
 ("Okul yönetiminin bu sonuçtan neden kaygı duyabileceğini açıklayınız.","Öğrencilerin çoğu, doğruluğu denetlenmemiş olabilecek internet videolarına ya da arkadaşlarına güvenmektedir; uzmana danışanlar yalnız %15'tir. Bu durum yanlış bilgi edinmeye yol açabilir.",2,"İnternet bilgisinin yanlış olabileceğini yazıp grafikten bir veri kullanmayan cevap 1 puan."),
 ("Uzman bilgisine başvuran öğrenci sayısını artırmak için okulda yapılabilecek iki çalışma öneriniz.","Örnek: okul hemşiresiyle aylık soru saati düzenlemek; adsız soru kutusu koyup yanıtları panoda yayımlamak; hekimle seminer yapmak.",2,"Uygulanabilir tek çalışma öneren cevap 1 puan.")],
 "P65","Öğrenci bilgi kaynaklarının oranlarını yalnız daire grafiğinden okur."),
]
