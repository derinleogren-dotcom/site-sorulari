# v4: FeWrite kuralları eklendi: A3 (ilk soru olumsuz olmaz), A5 Tip ≤%40, A7 kademeli sıra, A9 etiketler, 0.6 (bilgisiz çözüm), Sınıf/Tür/Tip, aktarım 🟡.
import json,sys
src,dst=sys.argv[1],sys.argv[2]
d=json.load(open(src)); Q={q['no']:q for q in d['sorular']}
q=Q[1]; q['kok_tipi']='olumlu'
q['kok']=q['kok'].split('\n\n')[0]+"\n\nGörsele göre Elif'in rolleri ile ilgili aşağıdakilerden hangisi doğrudur?"
q['secenekler']=["Sabah karesinde okul grubundaki rolünün sorumluluğunu yerine getirmektedir.","Okulda karesinde nöbetçi rolüyle sınıfına karşı sorumluluğunu yerine getirmektedir.","Öğleden sonra karesinde aile grubundaki rolünü sürdürmektedir.","Hafta sonu karesinde sınıf grubundaki rolünü sürdürmektedir."]
q['cevap']='B'; q['veri']="Sabah: aile; okulda: sınıf (nöbetçi); öğleden sonra: satranç kulübü; hafta sonu: gönüllü grubu."
q['sonuc']="Nöbetçilik sınıf grubundaki bir roldür; cevap B."
q['celdiriciler']={"A":"Sabah ailesine yardım eder; bu aile grubundaki roldür.","C":"Öğleden sonra satranç kulübündedir.","D":"Hafta sonu gönüllü grubundadır."}
q['cizim']['tarif']+=" (değişmedi)"
q=Q[2]
q['kok']="Kerem, öğretmeninin isteği üzerine dâhil olduğu grupları ve bu gruplardaki rollerini gösteren bir zihin haritası hazırlamıştır. Haritanın ortasına kendi adını yazmış, her dala bir grubunu ve o gruptaki rolünü yerleştirmiştir. Öğretmeni haritayı incelerken bir dalda rol yerine yanlışlıkla bir grup adı yazıldığını fark etmiştir.\n\nÖğretmenin fark ettiği hatalı dal hangisidir?"
q['secenekler']=["Aile","5/B sınıfı","Basketbol takımı","Okul korosu"]; q['cevap']='D'
q['veri']="Aile → ağabey, 5/B sınıfı → sınıf başkanı, Basketbol takımı → kaptan, Okul korosu → müzik kulübü."
q['sonuc']="Müzik kulübü bir rol değil, bir gruptur; hatalı dal Okul korosudur. Cevap D."
q['celdiriciler']={"A":"Ağabey bir roldür.","B":"Sınıf başkanı bir roldür.","C":"Kaptan bir roldür."}
q['cizim']['tarif']="Ortada Kerem; dört dal: Aile → Rol: ağabey, 5/B sınıfı → Rol: sınıf başkanı, Basketbol takımı → Rol: kaptan, Okul korosu → Rol: müzik kulübü (bilerek hatalı)."
q=Q[9]
q['kok_tipi']='olumlu'
q['kok']=q['kok'].split('\n\n')[0]+"\n\nBu hafta nöbetçi öğrenciler görevlerini yapmazsa sınıfta aşağıdakilerden hangisinin yaşanması beklenir?"
q['secenekler']=["Teneffüslerden sonra sınıf havasız, tahta kirli kalır.","Sınıfın istek ve önerileri öğretmene ulaşmaz.","Sınıf kitaplığındaki kitapların kaydı tutulmaz.","Atık kutuları hafta sonunda dolup taşar."]
q['cevap']='A'
q['ilke']="Bir rolün sorumluluğu yerine getirilmezse o rolün gruba sağladığı katkı eksik kalır."
q['veri']="Nöbetçiler teneffüste pencereyi açar ve tahtayı siler."
q['sonuc']="Nöbetçilerin görevi aksarsa sınıf havasız ve tahta kirli kalır; cevap A."
q['celdiriciler']={"B":"Sınıf başkanı Ece'nin görevidir.","C":"Kütüphane sorumlusu Arda'nın görevidir.","D":"Geri dönüşüm sorumlusu Selin'in görevidir."}
q=Q[12]
q['kok']=q['kok'].replace("\n\nHak, bir rolün kişiye tanıdığı imkândır. Buna göre metinde","\n\nMetinde")
# etiketler
lab={1:("T02","Tip4","Sınıf1"),2:("T02","Tip2","Sınıf1"),3:("T02","Tip2","Sınıf1"),4:("T02","Tip4","Sınıf1"),
     5:("Sözel","Tip3","Sınıf1"),6:("T03","Tip5","Sınıf1"),7:("T01","Tip1","Sınıf1"),8:("T02","Tip3","Sınıf1"),
     9:("T02","Tip4","Sınıf1"),10:("Sözel","Tip3","Sınıf3"),11:("T03","Tip5","Sınıf1"),12:("Sözel","Tip3","Sınıf3")}
ek={1:[],2:["gorsel"],7:["gorsel"],8:["gorsel"]}
for n,(t,tip,s) in lab.items():
    Q[n]['tur']=t; Q[n]['tip']=tip; Q[n]['soru_sinifi']=s; Q[n]['aktarim']="🟡 (kimya kurallarından Sosyal Bilgiler'e aktarım)"
    if n in (7,): Q[n]['ek_uyaran']=['gorsel']
    Q[n]['surum']=4
# kademeli sıra: kolay 1,2,3,9 · orta 4,5,6,7 · zor 8,11,10,12
order=[1,2,3,9,4,5,6,7,8,11,10,12]
S=[]
for i,o in enumerate(order,1):
    x=Q[o]; x['eski_no']=o; x['no']=i; S.append(x)
for x in S:
    if x.get('baglam_seti'): x['baglam_seti']['sorular']=[11,12]
d['sorular']=S
d['surum_notu']="v4: v3 + FeWrite A1–A10, 0.6, Sınıf/Tür/Tip etiketleri, kademeli sıra (K-K-K-K-O-O-O-O-Z-Z-Z-Z). Zorluk 4/4/4 Mert kararı (A7'deki 30/45/25 yerine)."
json.dump(d,open(dst,'w'),ensure_ascii=False,indent=1)
print(''.join(x['cevap'] for x in S), [x['tip'] for x in S])
# grafik koddan (GS4 / veri grafiği Gemini'ye gitmez)
d=json.load(open(dst))
for x in d['sorular']:
    if x['eski_no']==11:
        x['cizim']['kaynak']='kod (svg)'; x['cizim'].pop('istem',None); x['gorsel']='gorseller/11.svg'
json.dump(d,open(dst,'w'),ensure_ascii=False,indent=1)
# kör çözüm-3 notları
d=json.load(open(dst))
for x in d['sorular']:
    if x['eski_no']==2: x['cizim']['tarif']=x['cizim']['tarif'].replace(" (bilerek hatalı)","")
    if x['eski_no']==12:
        x['kok']=x['kok'].replace("toplantısına katılır ve sınıfının önerdiği \"kitap köşesi\" fikrini oylamaya sunar.","toplantısına katılır ve \"kitap köşesi\" kararı için sınıfı adına oy kullanır.")
        x['secenekler'][0]="Toplantıda sınıfı adına oy kullanmak"
        x['veri']="Sınıf başkanları toplantısında oy kullanmak başkanlık rolünün tanıdığı imkândır (hak)."
        x['surum']=5
    if x['eski_no']==10:
        x['kok']=x['kok'].replace("toplantısına katılır ve sınıfının önerdiği \"kitap köşesi\" fikrini oylamaya sunar.","toplantısına katılır ve \"kitap köşesi\" kararı için sınıfı adına oy kullanır.")
json.dump(d,open(dst,'w'),ensure_ascii=False,indent=1)
# Gemini + vektör etiket SVG'leri
d=json.load(open(dst)); import os
for x in d['sorular']:
    c=x.get('cizim') or {}
    kod=os.path.basename(c.get('istem','')).replace('.txt','')
    if kod and os.path.exists(os.path.join(os.path.dirname(dst),'gorseller',kod+'.svg')): x['gorsel']=f'gorseller/{kod}.svg'
json.dump(d,open(dst,'w'),ensure_ascii=False,indent=1)
# uzun şıklı: her şık 15–25 kelime (Mert onayı 10.12.2026)
d=json.load(open(dst))
for x in d['sorular']:
    if x['eski_no']==5:
        x['secenekler']=["Sınıfın istek ve önerilerini öğretmene iletmek; çünkü sınıf başkanı, seçimle aldığı görevle sınıfını öğretmen ve okul yönetimi karşısında temsil eder.",
         "Sınıfın istek ve önerilerini öğretmene iletmek; çünkü bu görev her zaman sınıfta en yüksek notu alan ve en çok kitap okuyan öğrenciye verilir.",
         "Teneffüslerde tahtayı silip pencereleri açmak; çünkü sınıfın düzenini ve temizliğini sağlamak bütün öğrencilerin birlikte yerine getirmesi gereken ortak bir görevdir.",
         "Ailesinin hafta sonu alışverişine yardım etmek; çünkü seçimle kazanılan her rol, kişiye ailesine karşı da yeni görevler ve sorumluluklar yükler."]
        x['surum']=5
json.dump(d,open(dst,'w'),ensure_ascii=False,indent=1)
print([len(s.split()) for x in d['sorular'] if x['eski_no']==5 for s in x['secenekler']])
