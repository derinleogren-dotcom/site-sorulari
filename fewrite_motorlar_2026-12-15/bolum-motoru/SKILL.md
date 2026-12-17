---
name: bolum-motoru
description: Bir kimya bölümünü baştan sona hazırlar, diğer motorları sırayla çalıştırır. Her konunun planını, ders notunu, etkinliğini, simülasyon tarifini, ödevini ve denemesini, sonunda bölüm denemesi, GİS ve yazılı hazırlığı çıkarır; denetletir, çizdirir, öğrenci ve öğretmen PDF'sine kadar götürür. Ödev ve deneme sorularını havuzdan kurallara uygun kendisi seçer. Kullanıcı "10-2'yi hazırla", "Mol Kavramı bölümünü çıkar", "sıradaki bölüme geç", "bölüm ne durumda", "nerede kaldık", "bu konunun içeriğini hazırla", "ödevi ve denemeyi seç" dediğinde bu skill'i kullan.
---

# Bölüm Motoru

Kullanıcı yalnız bölümü söyler: "10-2'yi hazırla." Bütün parçalar sırayla çıkar; kullanıcıya **iki kez** sorulur: içerik bitince ve PDF basılınca. Arada soru sorma, karar verip ilerle.

Parçaların ölçüsü ve kontrol listesi `icerik-yonergesi/Yonerge.md` dosyasında, dolu örneği `icerik-yonergesi/10-1/10-1-6.md` ve `10-1-son.md` dosyalarında. Başlarken ikisini de oku.

## Her başlayışta

```bash
python3 standart/araclar/bolum.py durum 10-2
```

Nerede kalındığını ve sıradaki adımı söyler. Kullanıcı "devam" derse de önce bunu çalıştır. `durum` yalnız yazılırsa bütün bölümler görünür.

**Başlamama koşulu:** Bölüm "soruları eksik" görünüyorsa ya da 3–4. çeyrek konusuysa başlama; tek cümleyle söyle. Kullanıcının istemediği bölüme geçme.

## Sıra

| # | İş | Motor | Çıktı |
|---|---|---|---|
| 1 | Konu kartı ve haftalık plan | müfredat dosyaları | `icerik-yonergesi/10-2/10-2-1.md` |
| 2 | Ders notu | konu-motoru, `konu_denetle.py` | aynı dosya, §2 |
| 3 | Etkinlik ve simülasyon tarifi | etkinlik-motoru | §3, §4 |
| 4 | Ödev ve konu denemesi | `bolum.py sec 10-2-1` | §5, §6 |
| 5 | 1–4'ü bölümün her konusu için yinele | | |
| 6 | Bölüm denemesi, GİS, yazılı hazırlık | `bolum.py son 10-2`, deneme-motoru | `10-2-son.md` |
| 7 | Soruları çözdür | denetim-motoru (`paket`) | Codex çözer |
| 8 | **1. onay: içerik** | kullanıcı | `Durum: onaylı` |
| 9 | Görseller ve baskı | Codex (gorsel-motoru) | `output/pdf/10-2_…_Ogrenci.pdf`, `_Ogretmen.pdf` |
| 10 | Sayfaları denetle | denetim-motoru (`pdf`) | basılır / basılmaz |
| 11 | **2. onay: baskı** | kullanıcı | dağıtıma hazır |

Yıllık planda haftası bulunmayan konuya hafta uydurma; "yok" yaz, içerik onayında sor.

## Soruları seçme (4. ve 6. adım)

`bolum.py` havuzdan kurallara uyan soruları seçer ve yapıştırılacak tabloyu verir. Set sorularını, "Bir öğrenci" diye başlayanları, çizimi eksikleri, programın istemediği hesabı ve başka konuda kullanılanları almaz. Harf, zorluk, biçim ve görsel dengesini `test_denetle.py` ile doğrular.

Makinenin göremediği tek şey **öğretilmemiş kavramdır**. Verdiği komutla seçilen soruları oku; konu kartındaki "bu konuda geçmez" satırına çarpanı çıkar ve yeniden seç:

```bash
python3 standart/araclar/bolum.py sec 10-2-1 --haric 137,143
```

Denetim satırında ✗ kalırsa havuzda o tür soru azdır: eksik türü Soru Motoru ile yaz ya da içerik onayında tek satırla söyle. Kart "hesap yok" diyorsa A8, tek öğrenme çıktılı konuda D5 geçer.

## Takip

- Konu dosyasının ikinci satırı durumdur: `Durum: taslak.` → onaydan sonra `Durum: onaylı (öğretmen, 12 Aralık 2026).` Onayı yalnız kullanıcı verir.
- `icerik-yonergesi/Takip.csv` hücrelerini her adımda güncelle: Boş → Taslak → Kontrolde → Onaylı → Yayında. Dosya noktalı virgüllüdür; kodların başındaki sekmeyi ve dosya başındaki işareti bozma.
- Ortak günlüğe başlarken "devam ediyor", Codex'in sırası gelince `Haber: Codex` yaz: hangi bölüm, hangi dosyalar, ne basılacak. Codex'i kendiliğinden çalıştırma.

## Onay mesajı

Kısa ve tek seferde: hangi parçalar hazır (dosya bağlantılarıyla), Codex'in çözümü tuttu mu, kullanıcının karar vermesi gereken en çok üç şey. Baskı onayında iki PDF'yi gönder ve denetim sonucunu tek cümleyle yaz.
