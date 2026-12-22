# Kör çözüm briefi (Mert'in onayı, 22.12.2026: baştan yazılan sorular ayrı çözücüye çözdürülür)

Sen cevapları görmeyen çözücüsün. Her KOD için paket: `/tmp/w/kor/<KOD>/paket.txt` (sorular) ve `gorsel_1.jpg…` (soru görselleri, kırmızı P numarasıyla). Çizimi henüz gelmemiş görsellerin yerine İngilizce tarifi vardır; onu görsel say.

**Yasak (karşılaştırmadan önce):** `/tmp/w/kor_anahtar/`, `ortaokul_fen` altındaki `sorular.py`, `site.json`, `oyss.json`, PDF'ler. Bunları açarsan çözüm kör sayılmaz.

1. Paketi baştan sona oku, görselleri Read ile aç. Her soruyu kendin çöz: hesapları yap, grafiği/tabloyu görselden oku, dört şıkkı da tart.
2. Yanıtları `/tmp/w/kor/<KOD>/yanit.json` içine yaz: `{"T1":"B", …, "O1a":"kısa yanıtın", …}`. Emin değilsen en iyi harfi ver ve `"_not": {"T5":"iki şık da savunulur çünkü…"}` ekle. Şunları mutlaka nota yaz: iki doğru şık, doğru şık yok, eksik veri, görsel–metin çelişkisi, okunmayan görsel, bilim ya da dil hatası, sınıf düzeyini aşan bilgi, cevabı ele veren görsel/kök, görsele gerek kalmadan çözülen görselli soru.
3. Ancak ondan sonra: `python3 /tmp/w/karsila.py <KOD>`. İlk yanıtın dondurulur ve farklar, OYSS'de iki yanıt yan yana basılır.
4. Her fark için hakem ol: kim haklı? Soruyu yeniden oku; anahtar yanlışsa ya da soru belirsizse kusurdur, sen yanlış okuduysan kusur değildir. OYSS'de senin yanıtın doğru ama anahtar kabul etmiyorsa kusurdur.

Hiçbir soru dosyasını değiştirme, git kullanma, alt ajan açma.

## Dönüş (yalnız bu)
Kod başına tek satır: `KOD: test x/y aynı, OYSS uyumlu a/b`. Sonra yalnız GERÇEK kusurlar, her biri: `KOD T12 (P14) — kusur — önerdiğin tam düzeltme (hangi alan, yeni metin)`. Küçük üslup beğenisi yazma. Son satır: okuyamadığın ya da çözemediğin bir şey varsa o.
