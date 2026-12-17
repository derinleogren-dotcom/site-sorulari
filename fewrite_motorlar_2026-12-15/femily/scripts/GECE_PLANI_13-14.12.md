# Femily gece planı (kullanıcı uyurken; 13→14.12.2026)

Kullanıcı: "sınıra takılırsan sınır başlayınca devam edersin, ben uyuyacağım". Onay gerektiren adımlar sabaha kalır.

## Akış kaydı
- Kayıt: `/home/user/femily/setler/devam/kayit.json` — her iş için {is, ad, run, script, args}. Resume aynı run kimliğini korur.
- Kontrol: `python3 /home/user/femily/setler/devam/kontrol.py` — her koşu için biten/başlayan ajan; `yarım` = başlayıp sonucu olmayan (çalışıyor ya da sınırda düştü).
- Bir koşu BİTTİ bildirimi geldiğinde sonuçta `durum` şunlardan biriyse sorunludur: `denetim eksik`, `düzeltme yapılamadı`, `hata`, sonuç `null`, ya da bildirimde "hit your ... limit" hatası. Sorunlu koşular `sorunlu.json`'a yazılır.
- Sınır sıfırlanınca (hata metnindeki "resets HH:MM (UTC)" saatinden sonra): sorunlu her koşuyu `Workflow({scriptPath: kayit.script, resumeFromRunId: kayit.run, args: kayit.args})` ile sürdür. ÇALIŞAN koşuyu asla yeniden başlatma (bildirimi gelmemiş olan çalışıyordur).

## Betik düzeltmeleri (22:45 UTC)
- KP ve OYSS betikleri artık eksik denetimi "temiz" saymıyor: zorunlu denetçi düşerse `denetim eksik`, Grafit düzeltmesi düşerse `düzeltme yapılamadı` döner.
- Düzeltme ajanları sürüm kopyasının üzerine yazmaz (yarım kalmış denemenin aldığı ilk sürüm korunur).

## Bitince yapılacaklar (onay gerektirmeyen)
1. KP: her partinin sonucunu topla (durum, açık bulgu, eksik_codex). 10-4-2'nin cevap anahtarı döngüsel (C A E B D …): Grafit'e harf karıştırma düzeltmesi + Titrasyon-Denetim kontrolü. Rapor: `soru-havuzu/revizyon/kp-bosluk/v1/RAPOR.md`. Ana havuza aktarım ONAYLA.
2. OYSS: sonuçları topla. Bir parçanın OYSS akışı `temiz` / `küçükler düzeltildi` / `açık bulgu` ile bitince Codex karşı denetimini başlat: `Workflow({scriptPath: '/home/user/femily/femily-oyss-codex.js', args: [<o parçanın oy_items kaydı, y alanı olmadan>]})`; koşuyu kayit.json'a ekle (is: 'oyss-codex'). taslak/oyss'e aktarım, derle.py ve app.html OYSS sekmesi ONAYLA.
3. Görsel (B1–B7 sahneleri): bitince PNG önizleme galerisini artifact olarak yayımla (publish_files; bulut yolu `/home/user/femily/is/gorsel/9-3-1/`). B1–B7 t6 bitince son metne göre sahne farkı varsa Krom DUZELTME.
4. B1–B7 t6 (femily-hatti): kapı kararı ve FEMILY_RAPOR.md; sonucu raporla.
5. ÖSYM uygulama: Prizma son denetimi; açıklar listesi; günlük kaydını "bitti" yap (Sonuç satırıyla).
6. Pano: `python3 /home/user/femily/pano/yap.py "<saat>" '<kp>' '<oyss>'` → publish_files (artifact 3ddb32c6-8f1b-47a9-9505-f6ac795eebf4, base_version: `pano/son_surum.txt`).

## Sabaha (kullanıcı onayı)
- KP ve OYSS sorularının ana havuza aktarımı; derle.py ile HTML; app.html OYSS sekmesi.
- ÖSYM: veri dönüşümü yazıldı (1.682 kayıt; 13 red uygulanmadı). Kalan açıklar: seçenek dizilim eşiklerinin tarayıcıda gözle ayarı, table.tb çerçeve rengi (ÖSYM düz siyah), giriş–kök arası boşluk (ÖY-K1).
- GitHub'a gönderme.

## Açık bulgular
- OYSS akışları 3 turdan sonra kalan önemli bulguları `setler/devam/acik_bulgular.json`'a yazıyor (karar değil, düzeltme işi). Bütün OYSS ve Codex karşı denetimleri bitince bunlar için tek bir Grafit düzelt + Platin kontrol akışı çalıştırılacak.

## Model dağılımı (kullanıcı, 14.12: "alt modellerin yapacağı işleri onlara yaptır; haftalık limit bitmeden işleri bitir")
- haiku: Codex koşturucu ajanlar (KP kurul codex, OYSS-codex, görsel), OYSS-codex paket hazırlığı, görsel teslim.
- sonnet: Argon-Denetim (dil/dizgi) ve Rodyum (özgünlük) denetimleri.
- opus (varsayılan): Grafit yazım/düzeltme, Platin, Titrasyon-Denetim, Prizma, Krom.
- Yeni akış açmadan önce eldeki işleri bitirmeye öncelik ver.

## KULLANICI ONAYI (14.12, sabah): "onay gereken her şeyi onaylıyorum, sence en iyi olacağı onayla"
Kararlarım (her biri günlüğe yazılır):
1. KP: bütün partiler bitince (açık bulgusu kalmayan sorular) ana havuza aktarılır — taslak/konu/<grup>/sorular.json'a yeni id'lerle eklenir, yedek alınır, kaynak.ham() ile doğrulanır, derle.py. Açık kritik/önemli bulgusu kalan soru aktarılmaz, listelenir. 10-4-2 cevap harfleri aktarım öncesi karıştırılır.
2. OYSS: açık bulgular toplu Grafit düzelt + Platin turuyla kapanınca taslak/oyss/<grup>/oyss.json'a aktarılır (zumre_uygun:false, kullanim:hazirlik); derle.py window.OYSS'i gömer; app.html'e OYSS sekmesi (kart, öğretmen anahtarı) eklenir. Eski 36 soru göç edilmez (sonraki iş).
3. ÖSYM "hatalıdır": ÖY-V1 kapsamında çizili sayılır (yapı "yanlıştır" ile aynı; Prizma önerisi). Tablo çerçevesi: soru içi veri tablolarında ÖSYM gibi düz siyah ince çerçeve; öğretmen/künye tabloları Ferrum rengi kalır.
4. B1–B7: kapı geçerse ana havuz 9-3-1'e aktarılır (ÖSYM dönüşümleri uygulanarak); sahneler revizyonda kalır (bulut→Mac aktarım yolu yok).
5. Commit: Mac'te yerel commit yapılabilir; GitHub'a gönderme Mac'ten ağ kapalı olduğu için yapılamaz — kullanıcıya bırakılır.

## Sıra (08:15)
ÖSYM 3. tur (wf_ea0cb500-8d3) bitince → KP aktarım: Workflow({scriptPath:'/home/user/femily/femily-kp-aktar.js', args: <setler/devam/kp_aktar_args.json>}) (OYSS aktarım kullanıcı isteğiyle 08:35te başlatıldı: wf_256ae3b2-1f0). Üçü havuza/derle.py'ye yazdığı için sırayla. OYSS toplu düzeltme: 19/19 temiz.

## 22.00 (TR) devam
Kullanıcı: limit biterse 22.00'de kaldığı yerden başlasın. Tek seferlik oturum görevi a6e4797a (19:00 UTC) kuruldu: kontrol.py → yarım koşuları resume → Sıra bölümü (KP aktarım → OYSS aktarım) → nöbet cron'u yoksa kur → günlük kapat, yerel commit, özet.

## Son adım (kullanıcı: "skill'leri ve GitHub'ı da güncelle")
KP aktarım ve OYSS aktarım bitince: Workflow({scriptPath:'/home/user/femily/femily-toparla.js'}) → OYSS kuralları standart/'a + skill'ler + skill_derle --paket, günlük kapat, yerel commit. GitHub: Mac'te uzak depo yok (git remote boş), gh oturumu geçersiz, korumalı alan api.github.com'u engelliyor → kullanıcıya push komutları verilecek (depo: yferrum/FeWrite, dal ortak-calisma).

## OYSS kaynak etiketi (14.12, kullanıcı: "sormadan başla, her iznin var")
wf_57c1f21a-0b8 (femily-oyss-etiket.js, 17 grup). Bitince: günlük kaydını kapat, skill_derle --paket gerekmez, Mac'te yerel commit (OYSS kaynak etiketi). Push: Mac korumalı alanı + gh belirteci geçersiz → kullanıcıda.
