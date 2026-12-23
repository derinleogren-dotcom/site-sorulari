# İlkokul havuzunu düzeltme briefi (22.12.2026)

Amaç: Mert'in ilkokul havuzunu yeni skill'e göre düzeltmek. İsteği: "tüm sorulara bakmanı istiyorum", "sorular ve görseller tekrara düşmesin", "görselleri de güncelle". Sana verilen her kazanımda 50 test + 15 OYSS var.

Önce oku: `/mnt/project-files/fewrite_motorlar/soru-yazim-motoru/SKILL.md` (§2-8, §10). Bu brief ile çelişirse ilkokul için bu brief geçerlidir.

## Akış (her kazanım için, sırayla)
1. `cd /home/user/site-sorulari/ilkokul_havuz && python3 _betikler/guncelle/is_listesi.py <ders>/<n>_sinif/<kod>` → 65 sorunun hepsi, başında kusur kodlarıyla. **Hepsini oku**; betik yalnız biçimi görür. Sen ayrıca şunlara bak: cevap doğru mu, ikinci savunulabilir şık var mı, soru saçma/ezber mi, aynı iş aynı bağlamla yineleniyor mu, görselsiz de çözülüyor mu.
   Sonra `python3 _betikler/guncelle/temas.py <ders>/<n>_sinif/<kod>` çalıştır; setin eldeki görsellerini tek sayfada (`/tmp/w/temas/<kod>_1.jpg` …) toplar. Sayfaları aç, kök ve cevabın görselle tuttuğunu kontrol et. Görsel bozuksa (kesik baş, havada nesne, yanlış sayı) o soruya yeni `gorsel_istem` yaz.
2. Yama yaz: `/tmp/w/yama/<kod>.json` (klasör yoksa aç). Yalnız değişen sorular girer; sağlam soruya dokunma.
3. `python3 _betikler/guncelle/uygula.py <ders>/<n>_sinif/<kod> /tmp/w/yama/<kod>.json` → hata yazarsa hiçbir şey yazılmamıştır; yamayı düzeltip yeniden çalıştır. Yazmadan önce `--dene` ile sınayabilirsin. Başarıyla uygulanan yamayı ikinci kez uygulama; sonradan düzeltme gerekirse yalnız o soruları içeren ikinci bir yama yaz (yedek git'te var).
4. İş listesini yeniden çalıştır; kalan kusur bilerek bırakıldıysa raporda söyle.

## Kusur kodları
| Kod | Yapılacak |
|---|---|
| GORSEL_COK(n) | Görsel n soruda kullanılıyor, bu soru onu bırakmalı. **yenile**: aynı kazanım, aynı zorluk, yeni durum ve yeni düşünme işi; çoğunda yeni `gorsel_istem`. Aynı sahnenin benzerini isteme |
| T1~tür no | O soruyla neredeyse aynı metin: **yenile** |
| GEREKCE | Çeldirici gerekçesi eksik, aynı ya da 4 sözcükten kısa. Öğrencinin yaptığı hatayı söyle: "Çocuk soldan değil sağdan saymıştır." |
| COZUM_KISA | `ilke`yi 1-3 kısa cümlelik gerçek çözüm yap |
| DOGRU_UZUN | Şıkları benzer uzunluğa getir |
| ZAYIF_SIK | "haklıdır / hepsi / hiçbiri" şıkkını kaldır |
| IKI_SORU | Kökte tek soru kalsın |
| EMIR_YOK | OYSS görevi "-ınız/-iniz" ile biter: "Kaç balık var?" → "Akvaryumdaki balıkları sayıp kaç tane olduğunu <b>söyleyiniz.</b>" |
| KISMI_GENEL | Kısmi puanı **bu sorunun** cevabına göre yaz: "Yalnız bir vagonun rengini doğru söylerse 1 puan." 1 puanlık alt soruda "Kısmi puan yoktur." |
| SIK_SAYISI, CEVAP, AYNI_SIK | Düzelt |

Başka bir düzeltme gerekirse (yanlış cevap, belirsiz kök, bozuk dil) onu da yap.

## İlkokul kuralları
- 1-3. sınıf 3 şık, 4. sınıf 4 şık. Öncüllü soru yok (4. sınıfta sette en çok 1).
- 1. sınıf: kök yaklaşık 15-20 sözcük, kısa cümleler; yönergeyi öğretmen okur. 2. sınıf en çok 35, 3. sınıf 45, 4. sınıf 60 sözcük.
- Kök somut bir durumla başlar (kişi + yer + yaptığı iş), "Resimde… / Görselde…" diye açılmaz. Soru cümlesi `<br><b>…?</b>` içinde ve tek iştir.
- Kişi adları: Ece, Kerem, Ayşe, Yusuf ağırlıkta; Defne, Can, Zeynep, Efe, Elif, Mert, Deniz ile çeşitlendir.
- Yeni sorularda düşünme işini çeşitlendir (§3 KG kodları; ilkokulda KG3, 5, 7, 8, 14, 16 ve hata bulma, sıralama, eşleştirme, kural bulma). Aynı kazanımda aynı kurgu + aynı bağlam ikinci kez yok. Yeni soruların soru cümleleri de birbirinden farklı olsun. D-D / D-Y kalıbını yeni soruda kullanma.
- Bağlamı çeşitlendir: pazar, çiftlik, müze, tren, deniz kıyısı, mutfak, spor, kütüphane, kır, atölye, bayram, mahalle…
- Çeldiriciler ayrı hatalardan gelir; bariz saçma şık yok. Bilgi doğru ve program sınırı içinde.
- `yenile` sonrası soruyu anahtara bakmadan kendin çöz.

- Kusur kodu olmasa da düzelt: kök resmi anlattığı için görselsiz çözülen soru, yalnız kişi/nesne saydırıp kazanımı ölçmeyen soru, "Resimde…" diye açılan ve gereksiz uzun kök. Kökteki soru işareti bir tane olmalı; alıntı içinde "?" kullanma.
- Dinleme/okuma metni en çok 2 test + 1 OYSS'de geçebilir. "Öğretmenin okuduğu metin:" sözleri uzunluğa dâhil 32 sözcüğü (1. sınıf) aşma.
- Çeldirici gerekçesi hep "Çocuk … görmemiştir" kalıbında olmasın; öğrencinin gerçekte yaptığı yanlış düşünmeyi söyle.

## Yeni görsel (`gorsel_istem`)
- Gemini ve ChatGPT üretecek. İstem İngilizce, 40-90 sözcük: sahne, nesneler, **kesin sayılar**, konumlar (left/right, front), renkler, kişilerin ne yaptığı ve ne giydiği; cevabı sızdıran ya da karıştıran ne olmayacağı. Stil paragrafı yazma, sonradan eklenir.
- Görselde yazı, harf, rakam istenmez. Gerekiyorsa `etiket` alanına yaz (kodla eklenecek): "1. resim / 2. resim / 3. resim; soldan sağa".
- Modeller kalabalığı yanlış sayar: sayılacak nesne en çok 10 olsun, "exactly 6 … in one row, evenly spaced" gibi yaz.
- Soru yalnız bu istemde yazılı bilgiyle ve görsele bakarak çözülebilmeli; bilgiyi kökte tekrarlama.
- Çocuklar için güvenli, gündelik, Türkiye'ye uygun sahne; gerçek kişi, marka, logo yok. Din dersinde insan ve dinî figür çizilmez.
- Veri grafiği, çetele, tablo, takvim, kareli zemin, saat, para, sayı doğrusu, örüntü kartı gibi kesinlik isteyen şekiller Gemini'ye verilmez: `gorsel_cizilecek` alanına Türkçe, bütün verileriyle tarif yaz; kodla çizilir.
- 1. sınıfta yenilenen soruların en az %85'i, diğer sınıflarda %65'i görselli kalmalı.

## Yama biçimi (JSON listesi)
```json
[
 {"tur":"test","no":5,"karar":"onar","gerekce":{"A":"…","C":"…"}},
 {"tur":"test","no":8,"karar":"onar","ilke":"…","dogru":"…","yanlis":[["şık","gerekçe"],["şık","gerekçe"]]},
 {"tur":"test","no":9,"karar":"yenile","kurgu":"KG8","kalip":"K7 · sıralama","baglam_alani":"pazar yeri","uyaran":"görsel",
  "kok":"Ece pazarda üç tezgâha baktı. …<br><b>…?</b>","dogru":"…","yanlis":[["…","…"],["…","…"]],
  "ilke":"…","gorsel_istem":"A Turkish street market …","etiket":"1. tezgâh / 2. tezgâh / 3. tezgâh; soldan sağa","gorsel_islev":"Öğrenci … bilgisini yalnız görselden alır."},
 {"tur":"OYSS","no":3,"karar":"onar","parts":[{"kok":"… <b>söyleyiniz.</b>","beklenen":"…","puan":2,"kismi":"… 1 puan."}]}
]
```
- `yanlis` 1-3. sınıfta 2, 4. sınıfta 3 çift. Cevap harflerini betik bütün sette kendisi dağıtır, sen uğraşma (sayısal şıkları küçükten büyüğe sıralar). Şıkların belli bir sırası gerekiyorsa (1. resim, 2. resim…) `"sira":["1. resim","2. resim","3. resim"]` ekle.
- `yenile`de görsel alanı zorunlu: `gorsel_istem`, `gorsel_cizilecek`, `"gorsel":"yok"` ya da `"gorsel":"koru"`. "koru" yalnız GORSEL_COK olmayan soruda.
- OYSS'de `parts` verilirse bütün alt sorular yazılır. OYSS sırası: belirle → açıkla → kendi cümlenle/yeni duruma uygula; 2-3 alt soru. GORSEL_COK olan OYSS için `kok` + `parts` + görsel alanı birlikte yenilenir.
- JSON'da çift tırnak sorun çıkarmasın diye metin içinde “ ” kullan.

## Yasak
git, PDF, görsel dosyası, başka kazanımın dosyası, `/mnt/project-files` altına yazma. Başka ajan başlatma.

## Son mesajın (kısa)
Kazanım başına: okunan, onarılan, yenilenen, yeni görsel istemi, çizilecek sayısı; bulduğun yanlış cevaplar (no ile); bilerek bırakılan kusurlar; emin olmadıkların.

## Ek notlar (1 ve 2. sınıftan öğrenilenler)
- Geçici dosyalarını `/tmp/w/<kazanım>/` altında tut; ortak adlı dosya kullanma, başkası üzerine yazar.
- İsteme stil cümlesi yazma, parti betiği başa ekliyor. "exactly N" ile istenen nesne sayısı 6'yı geçmesin; fazlası ya da harfe bağlı olan `gorsel_cizilecek` olsun.
- Kök resmi anlatmasın: görsel kapatılınca soru çözülüyorsa kökü kısalt. Yalnız nesne saydıran ya da tek işlem yaptıran soruyu kazanıma bağla.
- Eldeki görsellerde havada duran nesne, kesik baş, boş konuşma balonu ara; varsa o görseli bırak.
- OYSS kökleri "-ınız/-iniz" emriyle biter ("koyarsınız?" gibi soru kipi yok); puanlar tam sayı; kısmi puan soruya özel. `gorev_cumlesi` de aynı kiptedir.
- Verilmemiş bilgi isteyen, iki şıkkı savunulabilen, kökü cevabı söyleyen soruları kusur kodu olmasa da düzelt.
- Program metni: `/mnt/project-files/ilkokul_havuz/kazanimlar/ilkokul_kazanimlar_2026-27.json` (Matematik_3, Turkce_3 … anahtarları; `ciktilar` içinde kod ve metin). `ogrenme_ciktisi` metni plandan farklıysa raporda yaz.
- **4. sınıf:** dört şık (A-D). Fen, Sosyal, Matematik, Türkçe, Din, İnsan Hakları ve İngilizce 4 hâlâ önceki programla okutulur: kazanım sınırı koddaki kazanım metnidir, soru dili ve kurgusu Maarif tarzıdır. Dosyası bulunmayan görselleri (`temas.py` kırık gösterir) yenile. Harita, bayrak, kanun, kurum ve tarih bilgisini kesin bilmiyorsan soruya koyma; raporda "doğrulanmadı" diye yazacağın bilgi kalmasın, WebSearch ile doğrula ya da çıkar.
