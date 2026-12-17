# İzotop — Karar defteri

Sürümlü proje hafızası (Femily §1, talimat §13). Her satır bir kullanıcı kararı ya da revizyon döngüsüdür. Satır silinmez; yanlış kayıt altına "düzeltme" satırıyla düzeltilir.

**Durum:** `onaylandı` (kullanıcı açıkça kabul etti; kurala dönüşebilir) · `önerildi` (Femily/İzotop önerisi; kural değildir) · `reddedildi` (gerekçesiyle) · `bekliyor` (kullanıcı görmedi).
**Kurala dönüşme:** onaylı ilke Motorları Eğit akışıyla ilgili standarda ve `standart/Ogrenme_Gunlugu.md`'ye girer; o satırın numarası "Kural" sütununa yazılır. Öğrenme Günlüğü'ndeki 1–18. satırlar bu defterden önceki onaylı kararlardır ve geçerlidir.

| # | Tarih | Talep (kullanıcı sözü) | İlk ürün | Eleştiri | Değişiklik | Kabul edilen sürüm | Başarılı özellik / tekrarlanmayacak hata | İlke | Durum | Kural |
|---|---|---|---|---|---|---|---|---|---|---|
| İ1 | 13.12.2026 | "Bağlam bankasındaki bilgilerden dümdüz soru getiriyorsun veya basit bir tablo çıkartıp getiriyorsun. Öyle istemiyorum… görsel kalitesi … buradakilerin hiçbir zaman altına girmesin." (10 örnek sayfa) | 9-3-1 bağlam setleri: düz metin + banka tablosu | Hikâyesiz, tek katmanlı görsel, kaynak birleştirmeyen kök | BK10–BK13: hikâye, çok katmanlı sahne, çapraz okuma, örnekler taban | Baglam_Kurallari 1.2 | Hata: bankadan düz aktarım, basit tablo | Bağlam görseli veri taşır ve kalite tabanı kullanıcının 10 örneğidir | onaylandı ("ekle") | ÖG 17 |
| İ2 | 13.12.2026 | Kaynak etiketi: yalnız MEB, MEBİ, OGM Materyal, program; "Orbital'in şu sorusunun benzeridir deme"; havuz MEB, MEBİ, OYSS'nin her soru türünü karşılasın | — | — | KE1–KE5, KP1–KP5 | Mufredat_ve_MEB_Mantigi 1.2 | Hata: etikette Ferrum/piyasa adı | Etiket öğretmene, basılmaz; sayfa basılı ve görülerek | onaylandı | ÖG 18 |
| İ3 | 13.12.2026 | "Bir soruda herhangi bir şey bulamadıysan … oraya herhangi bir kaynakta yok yazma … müfredattaki dayanağını yazarsın. O soru niye oraya kondu?" | "Program KİM.x.y.z b — MEB'de doğrudan karşılığı yok" | Boş/olumsuz etiket istenmiyor | KE4: karşılık yoksa programdaki dayanak, ilişki "dayanak" | Mufredat_ve_MEB_Mantigi (KE4 güncel) | Hata: "karşılığı yok" yazmak | Hiçbir etiket boş kalmaz | onaylandı | Mufredat KE4 |
| İ4 | 13.12.2026 | "Codex bana sormasın. Sen onla hallet; yaklaşık 5000 soru vardı hepsini güncelleyin." | — | — | Claude–Codex ortak çalışma, kullanıcıya soru sorulmadan; ana havuza aktarım yine onayla | — | — | Çözülebilir sorun kullanıcıya taşınmaz (talimat kural 11) | onaylandı | Femily §6 |
| İ5 | 13.12.2026 | B1 "Bakır Kablonun Yolculuğu" sahnesi Codex'e: "codex e çizdiri görselli son halini ver" | Codex 1. tur: 4 istasyon, büyüteçler, lejant; 95 mm yükseklik | Claude: mercek zemini, elektron denizi yalnız örgüde, 170×85 mm, metin uyumu | Codex 2. tur | `/home/user/codex-is/B1/` (bulut; Mac'e aktarılmadı) | Başarılı: istasyon + büyüteç kompozisyonu, sıcaklık renk ölçeği | — | bekliyor (kullanıcı görmedi/onaylamadı) | — |
| İ6 | 13.12.2026 | Femily çok ajanlı yayıncılık sistemi (talimat: `2026-12-13_Femily_talimati.md`); "denetçi bağımsız ajanlar kur … daha önce başka bir Claude yapmıştı ama şu an sen hata buluyorsun … bunun olmaması için" | — | Önceki sorularda sonradan bulunan hatalar: tek gözle yazım ve öz denetim | Femily_Yayin_Sistemi 1.0, kural matrisi, ajan dosyaları, femily-hatti.js, Codex köprüsü | Femily 1.0 | Hata: yazan modelin kendi işini denetlemesi; cevabı bilen denetçi | Her kuralın üreticisi ve ondan farklı bağımsız denetçisi var; iki kör çözüm | onaylandı (kullanıcı talimatı) | Femily 1.0 |

## Kalıcı kullanıcı kararları (önceki oturumlardan, geçerli)
- Asıl havuz değişmez; revizyonlar sürümlü kopyaya (`soru-havuzu/revizyon/<bölüm>/v<n>/`). İnsan onayı olmadan ana havuza aktarılmaz. Derlenmiş HTML elle değiştirilmez.
- Commit, GitHub'a gönderme ve silme yalnız kullanıcının açık onayıyla; GitHub'a gönderimi Claude yapar, her seferinde izin ister. Dış FeWrite deposundaki commit'ler yalnız bilgisayarda kalır.
- Dosya değiştirmeden önce ORTAK_GUNLUK.md'ye "devam ediyor" kaydı; bitince "bitti"; Codex'in açık kaydındaki dosyalara dokunulmaz.
- Görsel çizimi Codex'te; kalite Orbital 1. Aşama'nın ve kullanıcının 13.12.2026 örneklerinin altına düşmez.
- 3. ve 4. çeyrek konuları kullanıcı isteyince başlar (2026-12-07).
- Kullanıcıyla Türkçe, kısa; tekrar tekrar soru sorulmaz.
