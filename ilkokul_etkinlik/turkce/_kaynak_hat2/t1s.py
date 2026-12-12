import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak_hat2")
from h import *
ET=f"{B}/1/SES_etk"
def D_(h): return f"{ET}/SES_{h}_D.png"
def hc(c,r): return [c/3,r/2,(c+1)/3,(r+1)/2]
def tc(c): return [c/3,0,(c+1)/3,1]
def grid_bas(h,img,cev,gen="tam",gyuk=46):
    return G(f"Resimlerin adını söyle. Adı **{h}** sesiyle başlayanları boya.",img,ikon="boya",gyuk=gyuk,genislik=gen,cevap=cev)
def grid_var(h,img,cev,gen="tam",gyuk=46):
    return G(f"Resimlerin adını söyle. Adında **{h}** sesini duyduklarını boya.",img,ikon="dinle",gyuk=gyuk,genislik=gen,cevap=cev)
def grid_farkli(h,img,cev,gen="yarim"):
    return G(f"Hangisinin adı **{h}** sesiyle başlamıyor? Daire içine al.",img,ikon="gozle",gyuk=26,genislik=gen,cevap=cev)
def grid_tek(h,img,cev,gen="yarim"):
    return G(f"Hangisinin adı **{h}** sesiyle başlıyor? Daire içine al.",img,ikon="gozle",gyuk=26,genislik=gen,cevap=cev)
def harf_bul(hs,ogeler):
    say={h:sum(1 for o in ogeler if o==h) for h in hs}
    ad=" ve ".join(f"**{h}**" for h in hs)
    return {"tip":"ogeler","ikon":"gozle","yonerge":f"{ad} harflerini bul, daire içine al.","ogeler":ogeler,"cevap":", ".join(f"{h}: {n} tane" for h,n in say.items())}
def harf_yaz(hs):
    return YAZI("Harfleri örnekteki gibi satıra yaz. Yeşil noktadan başla, satırın içinde kal.",2,balon="   ".join(f"{h} {h.upper() if h!='i' else 'İ'}" if h!='ı' else "ı I" for h in hs),cevap="Gözlem: harfin yazılış yönü ve satıra oturması.")
def hece(rows):
    return TAB("Sesleri birleştir. Oku ve yaz.",["Sesler","Okuyorum, yazıyorum"],[[a,"?"+b] for a,b in rows],ikon="oku",satir_yuk=10)
def kelime_ciz(kel):
    return {"tip":"ogeler","ikon":"oku","yonerge":"Sözcükleri oku. En sevdiğinin altını çiz, arkadaşına oku.","ogeler":kel}
def kart_yaz(kartlar,cev):
    return {"tip":"gorsel","ikon":"yaz","yonerge":"Resimlerin adını altlarına yaz.","gorseller":[dict(yol=y,kirp=k,bos=True) for y,k in kartlar],"gyuk":17,"gsutun":24,"bos_en":24,"cevap":cev}
def cumle(metin,kopya_cev):
    return [{"tip":"metin","ikon":"oku","yonerge":"Cümleleri oku. Birini aşağıya yaz; büyük harfle başla, nokta koy.","metin":metin,"alt":[{"tip":"yazi","satir":1}],"cevap":kopya_cev}]
def yer(h,soz):
    rows=[[f"{i+1}","?"+("✓" if y=="b" else ""),"?"+("✓" if y=="o" else ""),"?"+("✓" if y=="s" else "")] for i,(w,y) in enumerate(soz)]
    return TAB(f"Öğretmenin söylediği sözcüklerde **{h}** sesini nerede duydun? ✓ koy.",["Sözcük","Başta","Ortada","Sonda"],rows,ikon="dinle",satir_yuk=8)
def ses(no,hs,hafta,gridler,ogeler,hece_r=None,kel=None,kart=None,cm=None,oyun=None,ciz=None,ek_uyg=None,soz=None):
    ad="-".join(hs)
    p1=list(gridler)+[harf_bul(hs,ogeler),harf_yaz(hs)]
    p2=[]
    if hece_r: p2.append(hece(hece_r[:3] if (kart or cm) else hece_r[:4]))
    soz=soz[:3] if soz else soz
    if soz and kart: soz=soz[:2]
    if soz: p2.append(yer(hs[0],soz)); ek_uyg=(ek_uyg or [])+["Ses yeri tablosu için sözcükleri sırayla, sesi uzatarak söyleyin: "+", ".join(w for w,y in soz)+"."]
    if kart: p2.append(kart_yaz(*kart))
    if kel and not cm: p2.append(kelime_ciz(kel))
    if kel and cm: cm=(cm[0],cm[1]); ek_uyg=(ek_uyg or [])+["Ek okuma sözcükleri (tahtaya yazın): "+", ".join(kel)+"."]
    if cm: p2+=cumle(*cm)
    if ciz: p2.append(CIZ(ciz,40,cevap="Öğrenciye özgü; adında hedef ses bulunmalı."))
    p2.append(ADIM("Ses oyunu",oyun or [f"Öğretmenin sözcükler söyler. Sözcükte **{hs[0]}** sesini duyarsan ayağa kalk, duymazsan otur."],rozet="Oyun",cevap="Gözlem: sesi sözcük içinde ayırt eder."))
    return dict(sinif=1,kod="T.O.1.1 · T.Y.1.3",dosya=f"SES_{no}_{ad}",no=f"S{no}",
      kazanim=f"Okuma sürecini yönetebilme · Yazma kurallarını uygulayabilme ({ad} sesi, {hafta}. hafta)",
      baslik=f"{' '.join(h+(h.upper() if h not in 'iı' else ('İ' if h=='i' else 'I')) for h in hs)} Sesi",
      sayfalar=[p1,p2],
      oz_degerlendirme=[f"{ad} sesini sözcüklerde duyabiliyorum.",f"{ad} harfini doğru yazabiliyorum.","Öğrendiğim seslerle hece ve sözcük okuyabiliyorum." if hece_r or kel else "Sesi duyunca harfini gösterebiliyorum."],
      ogretmen=dict(amac=f"Öğrenci {ad} sesini sözcüklerde ayırt eder, harfini doğru yönde ve satır içinde yazar; öğrendiği seslerle hece, sözcük ve cümle okur.",
        materyal=["Boya kalemleri","Ses/harf kartları"],
        uygulama=["Yönergeleri siz okuyun.",f"Bu sayfa yıllık plandaki {hafta}. hafta ({ad} sesi) içindir.","Resim görevlerinde önce resimlerin adını sınıfça söyleyin; sesi uzatarak vurgulayın."]+(ek_uyg or [])+["Harf yazımını önce havada, sonra tahtada, en son defterde çalıştırın."],
        farklilastirma=dict(destek="Harf kartını sırasına koyun; resimli görevlerde sözcüğü siz söyleyin, o sesi duyunca el kaldırsın.",zengin=f"Adında {ad} sesi olan yeni sözcükler bulup listesini yapsın."),
        olcme="Sesi başta, ortada ve sonda ayırt edebiliyor mu? Harfi doğru yönde yazıyor mu? Hece birleştirmede takıldığı ses var mı?"))
def sesS(soz,*a,**k): return ses(*a,soz=soz,**k)
S=[]
S.append(sesS([("arı","b"),("masa","s"),("kalem","o"),("ayva","b")],"01",["a"],2,[grid_bas("a",SES("a","A"),"araba, abaküs, ambulans"),grid_farkli("a",SES("a","C"),"roket"),grid_tek("a",SES("a","B2"),"araba")],
   ["a","e","a","u","a","o","a","i","a"],ciz="Adı **a** ile başlayan bir şey çiz (araba, armut, arı…).",
   ek_uyg=["1. görevdeki resimler: doktor, araba, abaküs, ambulans, ekmek, koli. 2. görev: ambulans, armut, roket. 3. görev: araba, süt, telefon."]))
S.append(sesS([("nar","b"),("anne","o"),("balon","s"),("ninni","b")],"02",["n"],3,[grid_var("n",D_("n"),"nine, balon, telefon"),grid_farkli("a",SES("a","C"),"roket")],
   ["n","m","n","a","n","u","n","e","n"],hece_r=[("a + n","an"),("n + a","na"),("a + n + a","ana")],kel=["an","na","ana","Ana"],
   ek_uyg=["1. görevdeki resimler: nine, gitar, balon, kedi, telefon, elma. n sesi başta (nine) ve sonda (balon, telefon) duyulur."]))
S.append(sesS([("ekmek","b"),("kedi","o"),("bebe","s"),("elma","b")],"03",["e"],4,[grid_bas("e",SES("e","A"),"ekmek, elma, eldiven"),grid_farkli("e",SES("e","C"),"gitar"),grid_tek("e",SES("e","B2"),"ev")],
   ["e","a","e","n","e","u","e","a","e"],hece_r=[("e + n","en"),("n + e","ne"),("a + n + n + e","anne"),("n + e + n + e","nene")],kel=["anne","nane","ne","en","nene"],
   ek_uyg=["1. görevdeki resimler: salata, ekmek, elma, eldiven, zar, koyun."]))
S.append(sesS([("tavuk","b"),("ütü","o"),("at","s"),("kitap","o")],"04",["t"],5,[grid_bas("t",SES("t","A"),"telefon, top, tren"),grid_farkli("t",SES("t","C"),"pil"),grid_tek("t",SES("t","B1"),"traktör")],
   ["t","l","t","a","t","n","t","e","t"],hece_r=[("a + t","at"),("e + t","et"),("t + a + n","Tan"),("t + a + n + e","tane"),("a + t + a","ata")],
   kel=["at","et","tat","tane","Tan","nane"],cm=("Anne, nane at. Tan, et at.","Anne, nane at."),
   ek_uyg=["1. görevdeki resimler: bebek, telefon, top, tren, kask, yıldız."]))
S.append(sesS([("inek","b"),("kedi","s"),("bilet","o"),("iki","b")],"05",["i"],"5-6",[grid_bas("i",SES("i","A"),"inek, itfaiyeci, ip"),grid_farkli("i",SES("i","C"),"hastane"),grid_tek("i",SES("i","B1"),"itfaiyeci")],
   ["i","ı","i","e","i","a","i","t","i"],hece_r=[("i + n","in"),("i + t","it"),("n + i + n + e","nine"),("i + n + a + t","inat"),("n + i + n + n + i","ninni")],
   kel=["nine","ninni","inat","Tina","tane"],cm=("Nine, nane at. Tina inat etti.","Nine, nane at."),
   ek_uyg=["1. görevdeki resimler: hastane, uçurtma, inek, itfaiyeci, araba, ip. 2. görev: ip, hastane, inek."]))
S.append(sesS([("limon","b"),("bal","s"),("elma","o"),("lale","b")],"06",["l"],"7-8",[G("Resimlerin adını söyle. Adı **l** sesiyle başlayanı boya.",SES("l","B1"),ikon="boya",gyuk=30,genislik="yarim",cevap="leylek"),
   G("Adı **l** sesiyle başlayanı boya.",SES("l","B2"),ikon="boya",gyuk=30,genislik="yarim",cevap="leylek"),grid_farkli("l",SES("l","C"),"mektup",gen="tam")],
   ["l","t","l","i","l","a","l","e","l"],hece_r=[("a + l","al"),("e + l","el"),("l + a + l + e","lale"),("e + l + a","Ela"),("a + l + i","Ali")],
   kel=["lale","Ela","Ali","Nil","elli","alet"],cm=("Ela, lale al. Ali, Nil ile el ele.","Ela, lale al."),
   ek_uyg=["1-2. görev resimleri: leylek, inek, çadır / leylek, top, ev. 3. görev: mektup, lego, leylek."]))
S.append(sesS([("kuş","b"),("ördek","s"),("kaplan","b"),("şeker","o")],"07",["k","u"],9,[grid_bas("k",SES("k","A"),"koli, kask, kedi"),grid_tek("u",SES("u","B1"),"uçak"),grid_farkli("u",SES("u","C"),"otobüs")],
   ["k","u","k","ü","u","t","k","u","l","k"],hece_r=[("k + e + k","kek"),("k + a + l + e","kale"),("k + u + t + u","kutu"),("u + t + k + u","Utku"),("k + u + l + a + k","kulak")],
   kel=["kek","kale","kutu","Utku","kulak","kukla"],
   cm=("Utku kek al. Ela kutu tut.","Utku kek al."),
   ek_uyg=["1. görevdeki resimler: koli, elma, kask, çanta, büyüteç, kedi."]))
S.append(sesS([("roket","b"),("kar","s"),("ırmak","o"),("tren","o")],"08",["r","ı"],10,[G("Adı **r** sesiyle başlayanı boya.",SES("r","B1"),ikon="boya",gyuk=30,genislik="yarim",cevap="roket"),grid_farkli("r",SES("r","C"),"ip"),grid_var("ı",D_("ı"),"ışık, halı, çadır")],
   ["r","ı","i","r","ı","n","r","ı","l","r"],hece_r=[("a + r + ı","arı"),("k + a + r","kar"),("n + u + r","Nur"),("t + ı + r + t + ı + l","tırtıl"),("ı + l + ı + k","ılık")],
   kel=["arı","kar","nar","tırtıl","kartal","Eren"],cm=("Eren kar atar. Nur kartalı tanır.","Eren kar atar."),
   ek_uyg=["3. görevdeki resimler: ışık (trafik ışığı), kedi, halı, elma, çadır, kurt. ı sesi sözcüğün içinde duyulur."]))
S.append(sesS([("muz","b"),("kalem","s"),("elma","o"),("masa","b")],"09",["m"],11,[G("Adı **m** sesiyle başlayanı boya.",SES("m","B1"),ikon="boya",gyuk=30,genislik="yarim",cevap="muz"),G("Adı **m** sesiyle başlayanı boya.",SES("m","B2"),ikon="boya",gyuk=30,genislik="yarim",cevap="mektup"),grid_farkli("m",SES("m","C"),"ev",gen="tam")],
   ["m","n","m","u","m","a","m","r","m"],hece_r=[("m + u + m","mum"),("e + l + m + a","elma"),("k + a + l + e + m","kalem"),("e + m + e + l","Emel"),("m + u + r + a + t","Murat")],
   kart=([(SES("e","A"),hc(2,0)),(D_("ü"),hc(1,0)),(SES("i","A"),hc(2,0)),(SES("r","B2"),tc(2))],"elma, kalem, inek, kek"),
   cm=("Emel elma al. Murat kalem tut. Mert mum tut.","Emel elma al."),
   ek_uyg=["Resim adı yazma: elma, kalem, inek, kek."]))
S.append(sesS([("üzüm","b"),("süt","o"),("ütü","b"),("kötü","s")],"10",["ü","s","ö"],12,[grid_var("ü",D_("ü"),"süt, dürbün, büyüteç",gen="yarim",gyuk=40),grid_bas("s",SES("s","A"),"sepet, silgi, süt",gen="yarim",gyuk=40),grid_var("ö",D_("ö"),"göl, köpek, traktör")],
   ["ü","s","ö","u","o","s","ü","ö","s"],hece_r=[("s + ü + t","süt"),("ü + t + ü","ütü"),("s + e + s","ses"),("ö + m + e + r","Ömer"),("s + e + l + i + n","Selin")],
   kart=([(SES("s","A"),hc(2,1)),(SES("s","B1"),tc(1)),(SES("u","B1"),tc(1)),(SES("t","B2"),tc(0))],"süt, salata, saat, traktör"),
   cm=("Selin süt al. Ömer ütü tut. Sus, ses etme.","Selin süt al."),
   ek_uyg=["1. görev: süt, kalem, dürbün, elma, büyüteç, kedi. 2. görev: traktör, büyüteç, sepet, silgi, muz, süt. 3. görev: göl, kedi, köpek, elma, traktör, top."]))
S.append(sesS([("yıldız","b"),("ayak","o"),("koyun","o"),("kolay","s")],"11",["y","d","z"],13,[grid_var("y",D_("y"),"yıldız, yay, yağmur",gen="yarim",gyuk=40),grid_bas("d",SES("d","A"),"davul, dondurma, doktor",gen="yarim",gyuk=40),grid_var("z",D_("z"),"zar, muz, yıldız")],
   ["y","d","z","t","y","s","d","z","y"],hece_r=[("y + a + z","yaz"),("d + e + d + e","dede"),("k + u + z + u","kuzu"),("d + e + n + i + z","deniz"),("y + ı + l + d + ı + z","yıldız")],
   kart=([(D_("z"),hc(0,0)),(D_("y"),hc(2,0)),(D_("z"),hc(2,0)),(D_("z"),hc(1,1))],"zar, yay, muz, yıldız"),
   cm=("Yazın deniz ılık. Deniz kaydıraktan kaydı. Dede kuzu yünü kesti.","Yazın deniz ılık."),
   ek_uyg=["2. görevdeki resimler: pizza, davul, dondurma, doktor, kek, bebek."]))
S.append(sesS([("çay","b"),("ağaç","s"),("uçak","o"),("çanta","b")],"12",["ç","b","g"],"13-14",[grid_bas("ç",SES("ç","A"),"çanta, çadır, çay",gen="yarim",gyuk=40),grid_bas("b",SES("b","A"),"balon, bulut, büyüteç",gen="yarim",gyuk=40),grid_bas("g",SES("g","A"),"güneş, gemi, gitar")],
   ["ç","b","g","c","ç","d","b","g","ğ"],hece_r=[("ç + a + y","çay"),("b + a + l","bal"),("g + ü + l","gül"),("g + e + m + i","gemi"),("b + a + l + ı + k","balık")],
   kart=([(SES("ç","A"),hc(0,0)),(SES("g","A"),hc(0,1)),(SES("ç","A"),hc(2,1)),(SES("b","A"),hc(2,0))],"çanta, gemi, çay, bulut"),
   cm=("Gül çay içti. Begüm balık tuttu. Bebek güldü.","Gül çay içti."),
   ek_uyg=["1. görev: çanta, silgi, hurma, çadır, heykel, çay. 2. görev: balon, leylek, bulut, büyüteç, ip, lego. 3. görev: ambulans, havlu, güneş, gemi, ev, gitar."]))
S.append(sesS([("cep","b"),("ağaca","o"),("ceket","b"),("hece","o")],"13",["c","ş"],"15-16",[G("Resimlerin adını söyle. Adı **c** sesiyle başlayanları boya.",D_("c"),ikon="boya",gyuk=30,cevap="cetvel, ceylan"),
   G("Adında **ş** sesini duyduğun resmi boya.",SES("g","A"),ikon="dinle",gyuk=40,cevap="güneş")],
   ["c","ş","ç","s","c","ş","c","ş","g"],hece_r=[("c + e + m","Cem"),("ş + e + k + e + r","şeker"),("k + u + ş","kuş"),("c + e + s + u + r","cesur"),("ş + i + ş + e","şişe")],
   kel=["Cem","şeker","kuş","güneş","ceket","Şule"],cm=("Cem şeker aldı. Şule cesur bir kız. Güneş ısıttı.","Cem şeker aldı."),
   ek_uyg=["1. görev: cetvel, kedi, ceylan (“cetvel”deki v henüz öğrenilmedi; yalnız ilk ses sorulur). 2. görev: ambulans, havlu, güneş, gemi, ev, gitar; ş yalnız güneşte var.","ş ile başlayan nesne resmi olmadığından oyunda sözlü sözcükler kullanın: şapka, şemsiye, şeker, şişe."]))
S.append(sesS([("vazo","b"),("ev","s"),("davul","o"),("kova","o")],"14",["v","ğ","f","j"],17,[grid_var("v",D_("v"),"vazo, havlu, davul",gen="yarim",gyuk=40),grid_var("ğ",D_("ğ"),"dağ, ağaç, yağmur",gen="yarim",gyuk=40),grid_var("f",D_("f"),"futbol topu, fabrika, fırça")],
   ["v","ğ","f","j","g","v","f","j","ğ"],hece_r=[("v + a + r","var"),("d + a + ğ","dağ"),("f + i + l","fil"),("j + a + l + e","Jale"),("y + a + ğ + m + u + r","yağmur")],
   kart=([(D_("ğ"),hc(0,0)),(D_("ğ"),hc(2,0)),(D_("f"),hc(2,0)),(D_("v"),hc(1,1))],"dağ, ağaç, fabrika, davul"),
   cm=("Fatma ağaca tırmandı. Dağda yağmur yağdı. Jale fili gördü.","Dağda yağmur yağdı."),
   oyun=["Öğretmenin jeton, jöle, ruj, garaj gibi sözcükler söyler. **j** sesini duyunca zıpla."],
   ek_uyg=["j sesi için resim kullanılmadı; dinleme oyunu ve sözlü sözcüklerle çalışın."]))
SEC=sys.argv[1:]
for d in S:
    if not SEC or d["no"] in SEC: kaydet(d)
