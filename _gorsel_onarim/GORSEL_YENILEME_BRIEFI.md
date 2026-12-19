# Görsel yenileme briefi (Mert, 19.12: "görsel kontrolünü yap, kötü görselleri yenisiyle revize et")

Referans: /mnt/project-files/matematik_dil_ornegi/MAT.7.1.1_ornek_12_soru.md (Mert onayladı) ve ortaokul_sosyal/5/SB.5.1.1/ornek_v2 + ortaokul_havuz/inkilap/ITA82_havuz/ITA821/ornek_v2 örnek setleri (sorular.json + gorseller/). Mert'in örnek gösterdiği iyi görseller: kimya sınavındaki galvanik hücre düzeneği (tablo + düzenek), demir çivi deney tüpleri (4 tüp, etiketli). Kötü bulduğu: telefon ekranında yalnız "−150 TL" (bilgi taşımayan), aynı görselin ardışık iki soruda kullanılması.

## Her görselli soru için karar
YENİLE, eğer:
1. Görselin taban resmi (SVG içindeki href PNG ya da doğrudan PNG) başka bir soruda da kullanılıyorsa (kazanım içinde ya da başka sette). Paylaşan sorulardan yalnız BİRİ eskisini tutabilir; diğerleri yenilenir.
2. Görsel, kökteki bilgiyi kutulara yazmaktan ibaretse (kavram haritası kutuları, kart kutuları, not kâğıdı, konuşma balonu listesi, boş kutulu şema) ve çözüm için görsele bakmak gerekmiyorsa.
3. Görsel aşırı basitse (tek nesne, tek sayı, süs) ya da soruyla ilgisi zayıfsa.
KORU: koddan çizilmiş, soruya özgü veri grafikleri (sütun/çizgi/daire grafik, tablo, çizelge, zaman şeridi) başka soruda kullanılmıyorsa; soruya özgü harita; D/Y ağacı gibi sorunun yapısını taşıyan şemalar (bunların dilini zaten düzelttik).

## Yenilenen her soru için
- Yeni görsel kodu: `<KAZANIM>_<SET>_<NO>` (ör. `SB.7.1.2_T03_05`, `ITA825_T04_07`, OYSS için `..._O2_03`). Dosya: `/mnt/project-files/gemini_kuyruk/<sosyal|inkilap>/<KOD>.txt`. Var olan bir dosyanın üstüne YAZMA (önce ls ile bak).
- İstem İngilizce, ayrıntılı: sahne/düzenek/belge/harita/uygulama ekranı; sorunun çözümü için gereken veri görselin İÇİNDE olsun (Türkçe etiketler, sayılar, tarihler, adlar tırnak içinde aynen yazılı: ör. a label reading "1919 · Erzurum Kongresi"). Etiket/numara gerekiyorsa görselde yazılı olsun (Türkçe karakterleri doğru yaz). Cevabı ele veren yazı olmasın.
- Dosyanın başı: `Soru: <dosya yolu> no <n>. Dosya adı: <KOD>.png\nStil: SONUNA gemini_kuyruk/_relay/00_STIL_EKI.txt paragrafını aynen ekle.\n\n<istem>`
- Gerçek kişiler: İnkılapta Atatürk ve tarihî kişiler gerekiyorsa "portrait-style historical illustration of Mustafa Kemal Atatürk in 1919" gibi yazılabilir; çağdaş özel kişiler yok.
- sorular.json'da o soruya `"gorsel_bekleyen": "<KOD>"` alanını ekle; `gorsel` alanına dokunma (görsel gelince değiştirilecek). Kök yeni görsele göre değişmeli ise kökü de güncelle (dil kuralları: DIL_DUZELTME_BRIEFI.md; "Görseldeki…" ile açma), `dil_surum` 3 yap. Şık sırası ve cevap değişmez; yeni görselin verisi tam olarak mevcut doğru cevabı verecek şekilde tasarlanmalı.
- Veri grafiği gerekiyorsa (sütun/çizgi/daire, tablo) Gemini'ye yazma; sorular.json'a `"gorsel_cizilecek": "<kısa tarif + veriler>"` yaz (ben çizeceğim).

## Rapor
Her kazanım klasöründe `denetim/gorsel_yenileme_2026-12-19.md`: görselli soru sayısı, korunan, yenilenen (paylaşım / basit / kutu), çizilecek; 3 örnek. Ayrıca `/mnt/project-files/gemini_kuyruk/_relay/paket_21_<kapsam>.txt` dosyasına bütün istemleri `### <KOD>.png` blokları hâlinde topla.

## Yasak
git, PDF, görsel dosyaları (png/svg) değiştirme; betikler/ altındaki üretim betiklerini çalıştırma; eski/pilot/ornek_v2 klasörleri.
Paylaşılan taban listesi: _gorsel_onarim/paylasilan_tabanlar.json (taban → soru listesi).
