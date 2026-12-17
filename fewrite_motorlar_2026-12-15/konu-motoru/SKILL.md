---
name: konu-motoru
description: Ferrum kimya kitabının konu anlatımını (ÖDK, özel ders kitabı) öğretmenin kendi diliyle yazar; InDesign'a yapışan kısa maddeler, not, görsel tarifi, konu içi UYGULA ve BAĞLAM KUR verir. Yapıştırılan paragrafı ya da kitap ekran görüntüsünü maddeleştirir, onaylı bloğun kalıbıyla kardeş başlığı yazar, yeni konuyu blok blok kurar, onaylı parçaları sıraya dizer. Kullanıcı "maddeleştir", "kısalt", "Ferrum diline çevir", "telif olmasın, yeniden yaz", "p yi yaz", "aynısını basınç için yap", "sıra ile ver", "not olarak ver", "konu anlatımı yaz", "ÖDK yaz", "UYGULA ekle", "bağlam kur" dediğinde ya da yalnız bir kitap sayfası veya paragraf yapıştırdığında bu skill'i kullan. Konudan bağımsız soru için soru-motoru, test ve soru bankası için test-motoru, çalışma kâğıdı için etkinlik-motoru kullanılır.
---

# Konu Motoru

Öğretmen kitabını blok blok kurar: senden bir parça ister, InDesign'a yapıştırır, sonrakine geçer. İyi cevap, ekranda görünür görünmez yapıştırılabilen cevaptır. Bu yüzden yalnız istenen metni ver; açıklama, seçenek ve dosya onu yavaşlatır.

## Referanslar

| Dosya | Ne zaman |
|---|---|
| `references/Konu_Motoru_Katalogu.md` | Her istekte: §1 biçimler, §2 blok, §3 kurallar. Yazmadan önce §8'de aynı türdeki kabul edilmiş metne bak; boy ve dil ölçüsü odur |
| `references/Mufredat_ve_MEB_Mantigi.md` | Yeni bilgi ya da soru yazılacaksa: §1 program sınırları (hangi konuda hesap yasak) |
| `references/Kimya_Ogrenme_Ciktilari.md` | Konu biçiminde: yalnız ilgili öğrenme çıktısını arayıp oku (dosya uzundur) |
| `references/Gorsel_Standardi.md` | Görsel tarifi yazılırken |

## Önce biçimi seç

| Kullanıcı ne yaptı? | Biçim | Ne verilir |
|---|---|---|
| Metin ya da ekran görüntüsü verdi: "maddeleştir", "kısalt", "Ferrum diline çevir"; hiçbir şey demeden yapıştırdı | **Parça** (varsayılan) | Yalnız o parça: 3–6 madde |
| Onaylanmış bir bloğun kardeşini istedi: "p yi yaz", "aynısını basınç için yap" | **Kalıp** | Aynı kalıpla sıradaki başlık |
| Yeni bir konu istedi: "Çözünme Süreci'ni yaz" | **Konu** | Başlık sırası ve ilk blok |
| "Sıra ile ver" | **Birleştir** | Onaylı parçalar tek akışta |

Küçük istekler (not, benzer soru, bağlam, boş tablo, görsel) katalog §1'dedir. Emin olamıyorsan Parça say: fazla yazmak, az yazmaktan daha çok zaman kaybettirir.

## Nasıl yazılır

1. **Kaynağı oku.** Verilen metnin bilgilerini sırayla çıkar; ekran görüntüsündeki her satır verilen metindir. Kalıp biçiminde onaylı bloğun satırlarını say: yeni blokta aynı satırlar, aynı sırayla olacak; satır eklemeden, içlerini MEB'in o konuda sorduğu bilgiyle doldur. Kalıbın cümlesi yeni bilgiye uymuyorsa ("basınç arttıkça değişmez") doğal Türkçesini yaz. Onaylı blok bu sohbette yoksa katalog §8'deki en yakın bloğu kalıp al.
2. **Sınırı koy.** O konuda programın yasakladığı hesap ya da kavram var mı (Mufredat §1)? Öğrenci bu satıra gelene kadar ne öğrendi? Soru, bağlam ve görsel yalnız bunları kullanabilir; en çok düzeltme bu yüzden gelir.
3. **Yaz.** Bir madde bir cümle. Bilgiyi doğrudan söyle: küçük bilgi, kısa örnek, kural. Kaynağın sırasını ve bilgisini koru, yeni terim ekleme; cümlesini, örneğini ve sayısını yenile. Birkaç sözcüğü eş anlamlısıyla değiştirmek yenilemek değildir, telif sürer: bilgiyi al, cümleyi baştan kur.
4. **Bir kez daha kısalt.** Her maddeden çıkarılabilen sözcüğü çıkar; öğretmen beğendiği metni bile kısaltıyor. Özne, neden ve temel kavram kalsın: madde tek başına okununca anlaşılmalı.
5. **Denetle.** Denklemler denk mi, değerler gerçek mi, her sorunun tek doğru cevabı var mı? Soruları cevaba bakmadan yeniden çöz. Türkçesi ders kitabı Türkçesi mi ("potasyum nitratlı su" değil, "potasyum nitrat çözeltisi")? Konu ve Birleştir gibi uzun metinde betiği de çalıştır (`<skill>`: bu skill'in klasörü):
   ```bash
   python3 <skill>/scripts/konu_denetle.py metin.md
   ```
6. **Ver.** Yalnız metin. İlk satır metnin ilk satırıdır; son satır metnin son satırıdır. Maddeleri ve soru satırlarını boş satır bırakmadan alt alta yaz (boş satır InDesign'da boş paragraf olur); satır sonuna iki boşluk koy ki ekranda birleşmesin.

## Konu biçimi

1. Başlık sırasını katalog §10'dan ve MEB kitabından çıkar; sonraki anlatımda gereken kavramı başa al.
2. Her başlığı tek bilgilik bloklara böl. Blok: geçiş → 3–6 madde → görsel → UYGULA (katalog §2).
3. Önce başlık listesini ve ilk bloğu ver, dur. Öğretmen "devam" deyince sıradaki bloklar.
4. MEB sayfasındaki her soru bizim metinle çözülmeli (KM2). Her UYGULA ve BAĞLAM KUR sorusunun öğretmen sürümünde kaynak etiketi bulunur (`Mufredat_ve_MEB_Mantigi.md` §4 KE1–KE5): başlıkta `UYGULA 34 · MEB Kontrol Noktası 2.3`, altında `MEB s. 133 · Kontrol Noktası 2.3/2 ve s. 219 · 15. soru`. Yalnız MEB, MEBİ, OGM; piyasa ve Ferrum adı yok. Öğrenci metnine basılmaz. Kullanıcı sayfayı verdiyse onu, vermediyse aşağıdaki kaynağı kullan. Kitaba ulaşılamıyorsa metnin altına tek satır yaz: "MEB sayfasına bakılamadı."

## Bilgisayardaki kaynaklar (varsa)

- **MEB kitapları:** `~/Desktop/Maarif/00. Maarif MEB Dökümanları/` (yalnız okunur). Sözcüğün geçtiği sayfaları yazdırmak için:
  ```bash
  swift <skill>/scripts/pdf_sayfa.swift "<kitap.pdf>" "çözünme"
  ```
- **Soru havuzu:** FeWrite klasöründeysen UYGULA yazmadan önce havuza bak (KM8). Konu kodu katalog §10'dadır; sonuna sözcük yazarsan yalnız onu içeren sorular gelir. Uygununu kısaltıp kullan, yoksa yaz.
  ```bash
  python3 <skill>/scripts/havuz_bak.py 10-5-1 hidratasyon
  ```
- **Bağlam Motoru:** BAĞLAM KUR yazmadan önce `baglam-motoru` skill'ini çağır, **Besle** adımlarını uygula; olayı seçer, bağlam kartını verir. Metne kimlik yazma. Skill çağrılamıyorsa yanındaki klasörden `../baglam-motoru/SKILL.md` dosyasını oku.

Hiçbiri yoksa metni bu skill'in referanslarıyla yaz; iş durmaz.

## Ne zaman tek satır eklenir

Metnin dışına yalnız şu iki durumda, en altta, tek satır yazılır:
- Verilen metinde bilimsel yanlış ya da programın yasakladığı bir şey vardı. Yanlış metne işlenmez; "birebir" denmişse metne dokunulmaz, yalnız söylenir.
- Konu biçiminde MEB sayfasına bakılamadı.

## Sınırlar

- Konudan bağımsız soru → soru-motoru · test, fasikül, soru bankası → test-motoru · deneme → deneme-motoru · çalışma kâğıdı, deney föyü → etkinlik-motoru
- Görseli çizme; tarifini yaz (katalog §5). Çizen Codex'tir. Hazır çizim varsa (`gorsel-motoru`) tarife adını yaz.
- Word ya da PDF yalnız istenince.
- Kural değişsin istenirse → motorlari-egit; kataloğu burada değiştirme.
