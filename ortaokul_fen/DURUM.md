# Ortaokul Fen · Durum (11.12.2026 akşamı)

## Kural değişikliği (Mert, 11.12)
Kazanım başına artık **50 site sorusu + 15 OYSS** hazırlanacak; 100+30 kuralı kaldırıldı. Çeşitlilik kuralları:
- en az 10 farklı soru mantığı,
- hiçbir mantık %20'yi geçmez,
- görselli soru oranı yaklaşık %60.

## Biten: 5. sınıf FB.5.1.1 (Güneş'in yapısı ve dönme hareketi)
- **Site havuzu:** `5_sinif/FB.5.1.1_Gunes/site_havuzu/sorular.json`, 50 asıl soru.
  - Cevap harfleri 13/13/12/12, zorluk 17 kolay / 17 orta / 16 zor.
  - Görselli %60, öncüllü %22.
  - 26 farklı mantık var ve hiçbiri 5 soruyu geçmiyor. Mantık kodu her sorunun `tip` alanında.
  - Denetim: KB1–KB6 geçti.
- **Site yedeği:** `site_havuzu/yedek.json`, 50 soru. Önceki 100'lük havuzun kalanı burada. Silinmedi, her soruda `yedek: true` işareti var.
- **OYSS havuzu:** `oyss_havuzu/sorular.json`, 15 açık uçlu madde. Zorluk 5 kolay / 5 orta / 5 zor. 9 farklı K kalıbı kullanıldı. Yedek 15 madde `oyss_havuzu/yedek.json` dosyasında.
- **Seçim yöntemi:** Onaylı pilot (12 + 7) ve çeşitlilik partisi b7 (25 soru) doğrudan alındı. Kalan yerler mantık, alt bağlam ve zorluk dengesine göre otomatik dolduruldu. Kod: `havuz.py`, adım 2c.
- **Kör çözüm:** 100'lük sürümde site 99/100, OYSS 30/30 tuttu ve bulunan sorunlar düzeltildi. Yeni numaralandırma yüzünden eski kör sonuçlar arşivlendi (`denetim/kademe/_eski_kor/v2_100luk`). 50 + 15'lik setin kör çözümü yarın yapılacak. Paketler `denetim/` klasöründe hazır.

## Bekleyen Gemini görselleri (istemler `gemini_kuyruk/fen/`)
- **Asıl sette 10 görsel (öncelikli):**
  - Site: V02, V09, V11, V_I22, V_F13.
  - OYSS: V15, V16, V17, V_O16, V_O22.
- **Yalnız yedek setteki 6 görsel (acele değil):** V_A10, V_B18, V_F09, V_F10, V_G12, V_H19.
- **Gelen PNG'ler:** `gemini_kuyruk/fen/<kod>.png` adıyla kaydedilirse havuz betiği onları vektör etiketle sarıp ilgili soruya bağlar.
- **İptal edilen istemler:** V_A06 ve V_C11, `_iptal/` klasöründe.

## Betikler (`_betikler/`; konteyner diski geçici, asıl kopya burada)
- `fb511/havuz.py`: havuzları kurar, partiler `b1–b7.py`. b7, çeşitlilik partisi ve `CIKAR` listesidir.
- `svg_vektor.py`: kodla çizim kütüphanesi.
- `etiket_v.py`: Gemini görsellerine etiket ekler.
- `baski_a.py`: A düzeni baskı; sütunlu şıkları destekler.
- `kademe_fen_yamali.py`: kademe.py'nin sütunlu şık başlığı eklenmiş sürümü.
- **Çalıştırma sırası** (FeWrite kökünde):
  1. `python3 havuz.py ortaokul/fen`
  2. `kademe.py grafik`, iki klasör için
  3. `kademe.py durum`

## Sıradaki adımlar
1. Asıl setin 10 Gemini görseli gelince havuzu yeniden kur.
2. 50 + 15'lik seti kör çözdür.
3. A düzeninde PDF bas.
4. Ardından FB.5.1.2 ve 1. dönemin kalan kazanımları.
   - Yeni kazanımlarda soru baştan 50 + 15 yazılır, b7'deki mantık şablonu kullanılır.
   - Sınıflar paralel işlere bölünebilir.
