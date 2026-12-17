---
name: baglam-motoru
description: Kimya sorularına dayanacakları olayı verir, Soru Motoru'nu besler. Bağlam Havuzu'ndaki (Bağlam Bankası, kimya 9–12) gündelik hayat örneği, bilim hikâyesi, deney ve gerçek verilerden öğrenme çıktısına uyanı seçer; gözlemi, veriyi, sorulacak noktayı ve yanılgıları bağlam kartına döker. Kimyada soru, test, deneme, yazılı, etkinlik ya da BAĞLAM KUR yazılırken soru-motoru ve diğer motorlarla birlikte her zaman bu skill'i de kullan. Kullanıcı "bağlam", "bağlam havuzu", "bağlam bankası", "gündelik hayattan örnek", "bilim hikâyesi", "gerçek veri", "bu konuda hangi olayları kullanabilirim", "B-10.1.9-04 neydi" dediğinde ya da "bu hikâyeyi havuza ekle" diye yeni bir olay getirdiğinde de kullan.
---

# Bağlam Motoru

Soru Motoru soruyu yazar, Bağlam Motoru ona olayı verir. Olay sorudan önce seçilir: sonradan eklenen olay süs kalır, öğrenci onu okumadan da soruyu çözer.

**Bankadaki kaydı düz metin ya da basit tabloyla soruya taşıma (BK10–BK13).** Kayıt bir fikirdir; onu sahneye çevir: amacı ve koşulları olan bir hikâye, veri taşıyan ve makro–mikro–sembolik düzeyleri bağlayan yüksek kaliteli görsel, görseli yinelemeyen tablo ya da grafik, metni, görseli ve tabloyu birleştirten kök. Kalite tabanı kullanıcının 13.12.2026 örnekleridir (bakteri ve ağır metal, damlalık ve yüzey gerilimi, sabun ve misel, NaCl iletkenlik, feromon düzeneği…); hiçbir bağlam görseli bunların altına inmez.

Olaylar `baglam/` klasöründeki Bağlam Havuzu'ndan gelir (dosyalarda adı Bağlam Bankası): kimya 9–12'nin her öğrenme çıktısı için gündelik hayat örnekleri, bilim hikâyeleri, deneyler ve gerçek veriler.

| Durum | İş |
|---|---|
| Soru, test, deneme, yazılı, etkinlik ya da BAĞLAM KUR yazılıyor | **Besle** |
| Yalnız bağlam aranıyor: "gazlarda hangi olayları kullanabilirim?" | **Bul** |
| Yeni bir olay geldi: "bu haberi havuza ekle" | **Ekle** |

## Besle

Hedef çıktı, Tip, Sınıf ve soru sayısı belli olunca başlar; bunları yazan motor belirler (soru-motoru, test-motoru…). Soru isteği doğrudan buraya geldiyse önce soru-motoru'nu çağır.

1. **Bağlam isteyen soruları ayır.**

   | Bağlam ister | Bağlamsız kalır |
   |---|---|
   | Bağlam seti (Sınıf3, Sınıf4), OYSS (Sınıf5), BAĞLAM KUR | Tanecik modeli, X–Y–Z maddeleri |
   | Gündelik hayattan kurulan sorular (Tip1, olaylı Tip3), deney soruları (Tip6) | Soyut tablo ve grafik |
   | Gerçek veriyle kurulan tablo ve grafik (Tip5) | Tanım, adlandırma, denkleştirme |

   Test planındaki setler ile "Metin/günlük hayat" ve "Deney" satırları sol sütuna girer. Sol sütunda soru yoksa dur, yazmaya dön.

2. **Olayı seç.** `baglam/Baglam_Kurallari.md` dosyasını oku (BK5–BK13; Tip'e göre arama §2'de) ve öneri al (`<skill>`: bu skill'in klasörü):
   ```bash
   python3 <skill>/baglam/bul.py --oc 10.1.9 --oneri 4 --tip Sınıf3
   ```
   - FeWrite klasöründe daha önce kullanılanları çıkar: `--haric soru-havuzu/taslak/,testler/` ("kimlik yok" uyarısı gelirse geç)
   - Kullanıcı kimlik verdiyse: `--id B-10.1.9-04`
   - Kullanıcı kendi olayını verdiyse ya da ders kimya değilse arama yapma; kartı o olaydan yaz, kimlik yerine `banka dışı` de.

3. **Bağlam kartını yaz.** Her olaya bir kart. Kart, soruyu yazanın malzemesidir; kullanıcı istemedikçe gösterilmez.
   ```
   KART     <kimlik> <olayın adı> · KİM.x.y.z · <Sınıf ya da Tip> · <n> soru
   Olay     öğrencinin okuyacağı hikâye: kim, hangi amaçla, ne yaptı; ne görüldü, ne ölçüldü; neler sabit, hangi kabul ve ilişki veriliyor (tek soruda 2–4, sette 3–6 cümle; nedeni ve yasanın adı yok)
   Sahne    panel düzeni (soldan sağa) · her panelde nesne, malzeme, bakış · biçim: önce/sonra, numaralı aşama, etiketli ölçü, nitel veri · temsil düzeyleri ve bağlantısı (büyüteç, ok, ortak renk) · etiketler, lejant, renk skalası · bilerek gösterilmeyen ayrıntı
   Veri     tablo ya da grafik: sütunlar, satırlar, sayılar ve birimleri · görseli yinelemez · kayıttan, dış kaynaktan ya da kurgu
   Sorular  1. (süreç bileşeni) ne sorulur ← olayın hangi bilgisiyle çözülür → cevap
            2. …
   Kanıt    her soru ve her öncül ya da seçenek → kullandığı parça (metin cümlesi, görsel paneli, tablo satırı); her soruda en az bir yargı iki kaynağı birleştirir; hiçbir parça boşta kalmaz
   Yanılgı  öğrencinin bu olayda düşebileceği 2–4 yanlış; çeldiriciler bunlardan çıkar; aynı yanılgı sette bir kez
   Sınır    kaydın "Dikkat" satırı, aynen · programın bu çıktıda yasakladığı
   ```

4. **Kartı sına.** Her soru satırı için:
   - **Olayı kapat, soruyu çöz.** Çözülüyorsa olay süstür: soruyu olayın verisine bağla ya da başka olay seç (BK1).
   - **Cevabı olayda ara.** Orada yazıyorsa nedeni çıkar, gözlemi bırak.
   - **Öteki sorulara bak.** Biri diğerinin cevabını veriyorsa değiştir (BK2).
   - **Olayda kal.** Kurgu ölçümü olaydaki kişi, olaydaki nesneyle yapar. Hikâyenin yanına ayrı bir laboratuvar deneyi eklenirse hikâye süs kalır.
   - **Gerçeğe uy.** Eklediğin ayrıntı günlük hayatta da böyle olmalı. Örneğin iğne batan süs balonu yavaşça sönmez, patlar.
   - **Sahneye bak (BK10–BK13).** Görsel veri taşıyor mu, en az iki temsil düzeyini bağlıyor mu? Görseli silince bir yargı çözülemez oluyor mu? Tabloyu silince? İkisi de olmuyorsa görsel ya da tablo süstür. Sette değişken kontrolü, model değerlendirme (kasıtlı eksik model) ya da yeni koşula aktarma sorusu var mı?
   - **Çapraz oku.** Setteki her öncül ve seçeneği öteki soruların cevaplarıyla oku; aynı konudaki tek sorularla da karşılaştır, çakışanı `ayni_teste_konmamali` alanına yaz.
   - **Sınıra bak.** Programın istemediği hesabı ve sonraki çıktının bilgisini at (soru-motoru, `references/Mufredat_ve_MEB_Mantigi.md` §1).

5. **Yazmaya dön.** Yazan motor soruyu karttan, kendi kurallarıyla yazar. Kartın Sahne satırı sorunun `cizim` alanına ayrıntılı sahne tarifi olarak geçer (gorsel-motoru); Codex tek okumada çizebilmeli. Kök kaynakları birlikte işaret eder: "metin, tablo ve görseldeki değişimler dikkate alındığında". Kartta olmayan bilgi soruya girmez; gerekiyorsa önce karta eklenir, kart yeniden sınanır. Kimlik yalnız öğretmen bölümüne yazılır (BK9): `Bağlam: 8–10 → B-10.1.9-07`.

6. **Yazılan soruyu da sına.** Olayı yeniden kapat, yalnız kök ve seçeneklerle çöz. Kart sağlam olsa da seçenekler cevabı ele verebilir: olaydaki bilgiyi yineleyen sözü çıkar ("soğuk sayaçtaki gaz" yerine "Ali'nin sayacındaki gaz"), gerekçesi tek başına yanlış olan seçenekleri olaya bağlı yanılgılarla değiştir.

### Örnek kart

Onaylı dondurucu setinden. Kayıt olayı nedeniyle anlatır: "İçeri giren sıcak hava soğumuş, basıncı düşmüş, dışarıdaki hava kapağa yüklenmiştir." Bu cümle karta girmez, çünkü sorulacak olan odur. Kayıt tek soruya yeter; sete yetsin diye valf eklenmiştir.

```
KART     B-10.1.10-04 Açılmak istemeyen dondurucu kapağı · KİM.10.1.9 · Sınıf3 · 3 soru
Olay     Ece, derin dondurucunun kapağını açıp kapatır. Kapağı hemen yeniden açmak ister ama çok zorlanır. Kapak açılınca içeriye oda havası dolar, kapanınca bu hava soğur. Dondurucudaki valf açılırsa oda ile dondurucu arasında hava geçişi olur.
Veri     oda 300 K ve 1 atm, dondurucu 240 K, iç hacim sabit · kurgu
Sorular  1. (a) Valf açılınca kapak kolayca açılıyor; Ece hangi soruyu araştırmalı? ← valften hava geçer, hacim ve sıcaklık sabit → miktar artarsa basınç artar mı?
         2. (b, c) Sıcaklığın basınca etkisini hangi iki denemeyle sınar? ← deneme tablosu → yalnız son sıcaklığı farklı iki deneme
         3. (e) Valf açılınca taneciklerde ne değişir? ← hava girer, sıcaklık aynı → çarpma sayısı artar, ortalama kinetik enerji değişmez
Yanılgı  soğuyan havanın hacmi küçülür (kap sert) · tanecik çoğalınca hızlanır · aynı kapta tanecik çoğalınca aradaki uzaklık artar
Sınır    gaz yasası hesabı yok; ilişki ve yön sorulur
```

## Bul

```bash
python3 <skill>/baglam/bul.py --oc 10.1.8-11 --ozet      # kod ya da konu adı ("gaz yasaları")
python3 <skill>/baglam/bul.py --ara "limon" --ozet       # sözcük
```

İlgisizleri ele; kalanları `kimlik · bir cümle · öğrenme çıktısı` diye listele, liste uzunsa en iyi sekizini ver. Soru yazma.

## Ekle

1. **Havuzda var mı?** Olayın adlarını tek tek ara: `--ara "çaydanlık" --ozet`. Varsa eski kayda veri ya da kaynak eklemeyi öner. Aynı olay başka bir çıktıya ve başka bir soruya gidiyorsa yeni kayıt açılır.

2. **Adayı yaz, onaya sun.** Cümleler özgündür, kaynaktan kopyalanmaz.
   ```
   @ KİM.10.1.9, KİM.9.2.10 | GH | Başlık
   N: olay, 1–3 cümle
   K: kimya bağı
   V: ölçülmüş, resmî ya da ders kitabındaki sayı (isteğe bağlı)
   S: soru fikri (Tip, Sınıf, ÖM kodlarıyla)
   D: dikkat, program sınırı (isteğe bağlı)
   Q: kaynak ve sayfa (sayfasızsa kurum ve yıl; öğretmenin kendi gözlemi: Ferrum: öğretmen gözlemi, 2026)
   ```
   - İlk çıktı kaydın yeridir, sonrakiler "şuna da uyar". Soru fikri olmayan çıktı eklenmez. Türler (GH, BH…) `baglam/Baglam_Kurallari.md` §2'de.
   - Her soru fikrinin tek doğru cevabı olur; gerekiyorsa çözümü V'deki veri sağlar.
   - Fikir programın sınırında kalır; aşan kısmı D'ye yaz.
   - Doğrulayamadığın sayı, tarih ve adı V'ye yazma. İki resmî kaynak çelişirse kimyaca doğru olanı al, nedenini D'ye yaz.

3. **Onaydan sonra işle** (FeWrite klasöründe). Kaydı `soru-havuzu/baglam-bankasi/notlar/` içindeki numaralı dosyalardan birine ekle (yeni kaynak için yeni numaralı dosya), sonra:
   ```bash
   python3 soru-havuzu/baglam-bankasi/derle.py && python3 standart/skill_derle.py
   python3 standart/skill_derle.py ~/.claude/skills      # motorlar bu bilgisayarda kuruluysa
   ```
   `kimlikler.json` silinmez, başlıklar değiştirilmez: kimlik başlığa bağlıdır. Yeni kayıt eski bir kayıtla aynı olayı anlatıyorsa iki kimliği `notlar/esler.txt`'ye bir satır olarak yaz ve yeniden derle. FeWrite klasörü yoksa hazır kaydı metin olarak ver.

## Sınırlar

- Soruyu bu skill yazmaz: kart bitince soru-motoru, test-motoru, deneme-motoru, etkinlik-motoru ya da konu-motoru yazar.
- Bağlam kuralları (BK) değişsin istenirse → motorlari-egit; kuralı burada değiştirme.
