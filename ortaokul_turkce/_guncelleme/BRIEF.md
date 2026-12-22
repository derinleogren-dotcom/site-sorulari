# Ortaokul Türkçe · soru yenileme talimatı (22.12.2026)

Depo: `/home/user/site-sorulari/ortaokul_turkce`. Sana verilen kazanım klasörlerindeki `test*/` ve `OYSS/oyss*/` setleri senin işin. Başka klasöre dokunma, git kullanma, alt ajan açma, PDF basma. `/mnt/project-files` altına dosya yazma.

## Önce oku (bir kez)
1. `/mnt/project-files/fewrite_motorlar/soru-yazim-motoru/SKILL.md` (tamamı; kurgu kodları §3, OYSS §5, sınama §6, karar §10).
2. `_guncelleme/ORNEK_test.json` ve `_guncelleme/ORNEK_oyss.json`: istenen kalite ve dosya biçimi. Metinlerini kopyalama.
3. `_guncelleme/belge.py` başındaki tür listesi.
4. 5, 6, 7. sınıf: `/mnt/project-files/meb_belgeleri/yillik_planlar/okunur/Turkce_<sınıf>.md` içinde kendi kodlarının süreç bileşenleri (grep ile; bileşen metni yoksa sorudaki `ogrenme_ciktisi` cümlesini esas al). 8. sınıf eski programdır, düzey LGS'dir.

## İş
Her set için `sorular.json`'daki **her soruyu oku** ve `<set>/duzeltme.json` yaz: `{"sorular":[ ... ]}`. Her soru için bir girdi (`no`, `karar`):
- `birak`: soru gerçekten iyi (düşünme işi var, çeldiriciler inandırıcı, görsel işlevsel). Yalnız `no` ve `karar` yaz. Şimdiki görseline Read ile bakmadan `birak` deme.
- `onar`: düşünme işi iyi, şık/çözüm/gerekçe zayıf. Değişen alanları yaz.
- `yenile`: baştan yaz. Eski havuzun çoğu böyle: doğru şık en uzun, çeldiriciler saçma ("Kavga etmek", "Hiçbiri"), "en uygun tutum/yol hangisidir" ezberi, metni okumadan bilinen yanıt, "Uygun" yazan OYSS anahtarı, hep aynı salon ve sınıfta duran çizim, aynı metnin iki soruda kullanılması.

`no`, zorluk ve kazanım değişmez.

### Test girdisi
`{"no","karar","kurgu","baglam_alani","gorsel_islev","kok", "dogru": "doğru şık", "yanlis": {"çeldirici": "gerekçesi", ×3}, "ilke","sonuc", "belge" ve/veya "istem"}`
- Harfi betik verir; metinde harf anma. Sırası belli şıklarda (I/II/III, sayı) `dogru/yanlis` yerine `secenekler`, `cevap`, `celdiriciler: {"A": …}` yaz.
- Soru cümlesi `<b>…</b>` içinde ve sonda. Öncüllü: `<b>Buna göre</b>\n\nI. …\nII. …\nIII. …\n\n<b>ifadelerinden hangileri doğrudur?</b>`. Set başına 2–3 öncüllü.
- Dört şık benzer uzunlukta ve yapıda; hepsi metinle ilgili ve ilk bakışta olası. Doğru şık en uzun olmasın alışkanlığı: sette en çok 6 soruda doğru şık en uzun olsun.
- Gerekçe öğrencinin düşüncesini söyler ve metindeki dayanağı gösterir (tek cümle, 10–25 sözcük).
- `ilke` 1 cümle, `sonuc` 2–3 cümle adım adım akıl yürütme.

### OYSS girdisi
`{"no","karar","kok","gorsel_islev","parts":[{"kok":"<b>…yazınız.</b>","beklenen":"tam cevap ve kabul edilen başka cevaplar","kismi":"bu soruda hangi parça kaç puan","puan":n}],"belge"/"istem"}`. Bölüm puanlarının toplamı sorunun `puan` alanına eşit olsun (eski bölümler 6+6, soru 11 ise 5+6 yaz). Son madde (yazma görevi) `parts` almaz; `kok`, `beklenen` ve `puanlama_anahtari` {tam, kismi, sifir} yaz, ölçüt puanları soru puanını tutsun.

### Görsel (soruların en az %60'ı, hepsi işlevsel)
- **`belge`**: okunacak Türkçe metin, tablo, grafik, şema. Metin görseldeyse `kok`ta yineleme. Set içinde belge türlerini çeşitlendir (aynı tür en çok 4 kez), grafik 2–3.
- **`istem`**: İngilizce sahne tarifi (Gemini/ChatGPT çizer). Sette 2–4, OYSS'de 1. Cevap sahnedeki yüz, duruş, nesne ve olaydan çıkarılsın. Her sahne ayrı mekân ve kişiler: okul salonu, oturma odası ve sıradan sınıfı kullanma. Görselde yazı ve sayı isteme. Panel gerekiyorsa "three equal side-by-side panels". Kişilerin yaşı, giysisi, hareketi, nesnelerin yeri ve görünmemesi gerekenler yazılsın. Sahne üzerine numara gerekiyorsa `"belge":{"tur":"sahne","dosya":"@","etiketler":[["1",10,12],…]}` ekle; afiş/gazete/web içine sahne koymak için o türde belge + istem yaz.
- Yalnız metinle çözülen 5–7 soru `belge`siz kalabilir.
- Sayfada görsel, metnin **üstünde** basılır: "aşağıdaki/yukarıdaki görsel" yazma, belgeyi adıyla an ("Mektupta…", "Afişe göre…").

## Kalite çıtası
- Metin özgün, edebî ya da gerçekçi, 25–70 sözcük; öğretici slogan değil. Cevap tek cümlede hazır durmasın. Yazar ya da ünlü adına alıntı uydurma; gerçek atasözü, deyim ve dil bilgisi kuralı TDK'ye uygun olsun. Bilimsel ve tarihî bilgi doğru olsun; emin değilsen kurmaca kullan.
- Dinleme/konuşma kazanımlarında da ölçülen iş metin üzerinden yapılır (konuşma dökümü, yayın akışı, iki konuşmacının karşılaştırılması). "Dinlemenin yararı nedir?" gibi bilgi sorusu yazma.
- 20 soruda en az 9 ayrı `kurgu`, biri en çok 4 kez. Her soru ayrı bağlam ve ayrı metin; test ile OYSS arasında da yinelenmez. Aynı soru cümlesi sette bir kez.
- 5–6. sınıfta metin kısa ve somut, 7. sınıfta çıkarım, 8. sınıfta LGS mantığı.
- 5–6. sınıf: metin 15–45 sözcük, cümleler kısa, sözcükler yaşa uygun; kolay soru gerçekten kolay olsun ama ezber olmasın. Aynı kazanımda test01–03 varsa üçü birlikte düşünülür, metin ve kurgu yinelenmez.
- Kişi adları çeşitli; Ali, Ayşe, Elif, Can, Ece, Defne, Zeynep, Emre, Mert, Deniz'i az kullan. Bağlamlarını öncelikle sana verilen listeden seç.
- Yazdıktan sonra her soruyu şıklarla yeniden çöz: ikinci savunulabilir şık varsa değiştir.

## Uygulama
`duzeltme.json`'u Write ile ya da kısa bir Python betiğiyle yaz (tırnak hatasına dikkat). Sonra `python3 _guncelleme/uygula.py <set> --kontrol`; bulguları düzelt; sonra `--kontrol`süz çalıştır. Uygulanan dosyanın adı `duzeltme_uygulandi.json` olur; bu adı görürsen set bitmiştir, atla. Yanlış uygulanan seti yeniden yapmak için adı geri çevir ve düzelt. Her sette 2–3 belge PNG'sine Read ile bak. Kazanım kazanım bitir, işi yarım bırakma.

Geçici dosyalarını yalnız sana verilen `/tmp/<ad>` klasöründe tut; `/tmp/w` ortak alandır, oraya yazma. Görselsiz `yenile` girdisinde betik eski görseli kendisi kaldırır.

## Rapor (en çok 8 satır)
Biten kazanımlar; birak/onar/yenile sayıları; istem sayısı; emin olmadığın sorular (kod ve neden).
