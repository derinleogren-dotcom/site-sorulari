# v2: Mert kuralları (10.12.2026): %60+ görselli; kalıplar öncüllü, bağlam, grafikli, görselli, uzun şıklı. Görseller Gemini (gemini_kuyruk/sosyal/<kod>.png).
import json,sys,os
src,dst,kuyruk=sys.argv[1],sys.argv[2],sys.argv[3]
d=json.load(open(src)); Q={q['no']:q for q in d['sorular']}
def gem(q,kod,tur,tarif):
    q['cizim']={"tur":tur,"tarif":tarif,"kaynak":"Gemini","istem":f"gemini_kuyruk/sosyal/{kod}.txt","sizdirma":"yok"}
    q.pop('gorsel',None)
    if os.path.exists(os.path.join(kuyruk,kod+'.png')): q['gorsel']=f"gorseller/{kod}.png"
    q['surum']=q.get('surum',1)+1
K={}
# 1 görselli (çizgi roman)
q=Q[1]; q['uyaran']='resim'; q['kalip']='görselli'
q['kok']="Görselde Elif'in bir günü anlatılmıştır.\n\nBuna göre aşağıdakilerden hangisi Elif'in dâhil olduğu gruplardan biri <u>değildir</u>?"
q['veri']="Sabah aile, okulda sınıf (nöbetçi), öğleden sonra satranç kulübü, hafta sonu gönüllü grubu görülür."
gem(q,'SB.5.1.1_T01','dört kareli çizgi roman',"Sabah: Elif evde annesine yardım eder, kardeşini servise bindirir. Okulda: nöbetçi kolluğuyla pencere açar. Öğleden sonra: Satranç Kulübü. Hafta sonu: gönüllü yeleğiyle parkta fidan sular. Spor takımı yok.")
# 2 görselli şema
q=Q[2]; q['kalip']='görselli'; gem(q,'SB.5.1.1_T02','zihin haritası',Q[2]['cizim']['tarif'])
# 3 görselli (tahtadaki kartlar)
q=Q[3]; q['uyaran']='resim'; q['kalip']='görselli'; q.pop('tablo',None)
q['kok']="Bir sosyal bilgiler dersinde tahtaya görseldeki kartlar asılmıştır.\n\nKartlardan hangileri bir grubun adıdır?"
gem(q,'SB.5.1.1_T03','tahta ve kartlar',"Tahtada iki sıra kart: 1 Torun, 2 İzci grubu, 3 Kaleci / 4 Aile, 5 Okul meclisi, 6 Nöbetçi öğrenci.")
# 4 görselli
q=Q[4]; q['kalip']='görselli'; gem(q,'SB.5.1.1_T04','yaka kartları',Q[4]['cizim']['tarif'])
# 5 uzun şıklı (biçim Mert'ten bekleniyor; taslak)
q=Q[5]; q['kalip']='uzun şıklı (taslak)'
q['secenekler']=["Akşamları ailesiyle birlikte sofrayı kurmak, çünkü bu görev aile içindeki rolünün gereğidir.",
 "Futbol takımının antrenmanlarına düzenli katılmak, çünkü takımın başarısı oyuncuların emeğine bağlıdır.",
 "Kardeşine ödevlerinde yardım etmek, çünkü abla olarak kardeşine destek olmak onun sorumluluğudur.",
 "Sınıf arkadaşlarının önerilerini öğretmene iletmek, çünkü sınıf başkanı sınıfı öğretmenin karşısında temsil eder."]
q['surum']+=1
# 6 tablo
Q[6]['kalip']='tablolu'
# 7 öncüllü + görselli
q=Q[7]; q['uyaran']='resim'; q['kalip']='öncüllü + görselli'
q['kok']="Görselde Ali'nin üç farklı ortamdaki rolleri gösterilmiştir.\n\nBuna göre,\nI. Bir kişi aynı anda birden fazla grupta yer alabilir.\nII. Bir kişinin farklı gruplardaki rolleri birbirinden farklı olabilir.\nIII. Kişi dâhil olduğu her grupta aynı sorumlulukları üstlenir.\n\nyargılarından hangilerine ulaşılabilir?"
gem(q,'SB.5.1.1_T07','üç kareli resim',"Evde: ağabey (kardeşine ödevde yardım); Okulda: nöbetçi öğrenci (tahtayı siler); Mahallede: kaleci.")
# 8 görselli zaman şeridi
q=Q[8]; q['kalip']='görselli'; gem(q,'SB.5.1.1_T08','zaman şeridi',Q[8]['cizim']['tarif'])
# 9 görselli pano (belge yerine)
q=Q[9]; q['uyaran']='resim'; q['kalip']='görselli'; q.pop('belge',None)
q['kok']="Bir sınıfın panosunda görseldeki görev çizelgesi asılıdır.\n\nÇizelgeye göre aşağıdakilerden hangisi <u>yanlıştır</u>?"
gem(q,'SB.5.1.1_T09','sınıf panosu',"5/B SINIFI GÖREV ÇİZELGESİ: Sınıf başkanı Ece (istek ve önerileri öğretmene iletir); Nöbetçiler Can, Mina (pencereyi açar, tahtayı siler); Kütüphane sorumlusu Arda (kitapların kaydını tutar); Geri dönüşüm sorumlusu Selin (atık kutularını haftada bir boşaltır).")
# 10 ve 12 bağlam seti
B=("Can, 5/A sınıfının başkanı ve okul futbol takımının kaptanıdır. Cuma günü hem sınıfın nöbetçisidir hem de öğle arasında takımın antrenmanı vardır. "
   "Can önce nöbet görevlerini tamamlar. Antrenmana geç kalacağını antrenörüne önceden bildirir. Ertesi hafta okulun sınıf başkanları toplantısına katılır ve sınıfının önerdiği \"kitap köşesi\" fikrini oylamaya sunar.")
for n in (10,12): Q[n]['baglam_seti']={"ad":"Can'ın haftası","sorular":[10,12],"metin":B}; Q[n]['kalip']='bağlam'
q=Q[10]; q['kok']=B+"\n\nCan'ın cuma günkü davranışı aşağıdakilerden hangisini en iyi şekilde gösterir?"; q['surum']+=1
q['ilke']="Birden çok grupta yer alan kişi, rollerinin sorumluluklarını planlayarak birlikte yürütür."
q['veri']="Can nöbeti aksatmaz, antrenörüne haber verip antrenmana katılır."
q['sonuc']="İki rolün sorumluluğunu da yerine getirmiştir; cevap D."
q['celdiriciler']={"A":"Önce nöbeti tamamlamıştır; takımı öne almamıştır.","B":"Can birden çok grupta yer almaktadır.","C":"Nöbeti kendisi tamamlamıştır."}
q=Q[12]; q['surum']+=1
q['kok']=B+"\n\nHak, bir rolün kişiye tanıdığı imkândır. Buna göre metinde Can'ın sınıf başkanı olarak kullandığı hak aşağıdakilerden hangisidir?"
q['secenekler']=["Toplantıda sınıfının önerisini oylamaya sunmak","Nöbet görevlerini tamamlamak","Antrenöre geç kalacağını bildirmek","Takımın antrenmanına katılmak"]
q['cevap']='A'
q['ilke']="Hak, rolün kişiye sağladığı imkândır; sorumluluk ise rol gereği yapılması gereken görevdir."
q['veri']="Sınıf başkanları toplantısına katılıp öneriyi oylamaya sunmak başkanlık rolünün tanıdığı imkândır."
q['sonuc']="Cevap A."
q['celdiriciler']={"B":"Nöbetçi rolünün sorumluluğudur.","C":"Kaptan/oyuncu olarak bir sorumluluktur.","D":"Takımdaki rolüne aittir, başkanlıkla ilgili değildir."}
# 11 grafikli
q=Q[11]; q['kalip']='grafikli'; gem(q,'SB.5.1.1_T11','sütun grafiği',Q[11]['cizim']['tarif'])
d['baslik']="Sosyal Bilgiler 5 · SB.5.1.1 Gruplar ve Roller · Kazanım Testi"
d['surum_notu']="v2: %67 görselli (8/12), kalıplar: görselli, öncüllü, bağlam (10, 12), grafikli, tablolu, uzun şıklı (taslak). Görseller Gemini."
json.dump(d,open(dst,'w'),ensure_ascii=False,indent=1)
