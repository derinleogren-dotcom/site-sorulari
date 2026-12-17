# Kitap Motoru Kataloğu

Onay: kullanıcı, 2026-12-11. Örnekler `output/konu-kitabi/` klasöründe: GK1 Gazlar, TUS-BIY Karbonhidrat, OLI Denge, IB S1.4, GK1 final çalışma kağıdı.

Kitap Motoru, hatlardaki onaylı içerikten öğrenciye verilecek PDF'yi basar. Hatlar IB, olimpiyat, TUS ve üniversitedir. İçerik yazmaz; ders notunu, çözümlü örneği, soruyu ve sınavı olduğu gibi dizer. Eksik ya da yanlış içerik Hat Motoru'yla düzeltilir.

## 1. Ürünler

| Ürün | Ne içerir | Komut |
|---|---|---|
| **Konu anlatımlı soru kitabı** (tam ders) | Kapak, içindekiler, her ünite için açılış, konu anlatımı, çözümlü örnekler, sorular, çözümler, cevap anahtarı | `konu_kitabi.py <KOD>` |
| **Örnek bölüm** | Aynı kitap, tek ünite. Kapak bütün dersi sayar, öteki üniteler içindekilerde soluk görünür. | `konu_kitabi.py <KOD> --blok <klasör>` |
| **Sınav çalışma kağıdı** | Vize, final, TUS denemesi ya da IB mock: kapak (KM11), formül kağıdı (KM12), başlık kutuları, ad satırı, sorular, klasik sorular, çözümler, puan anahtarı, cevap anahtarı | `konu_kitabi.py x --sinav <sınav>` |

Her çıktı iki boyda basılır: A4 (baskı, kenar 15/15/16 mm) ve tablet (200 × 267 mm, kenar 11/11/13 mm). Dosya adı `output/konu-kitabi/<ad>-a4.pdf` ve `-tablet.pdf` olur.

## 2. Kodlar

`python3 standart/araclar/konu_kitabi.py liste` güncel listeyi yazar.

| Hat | Kod | Kaynak |
|---|---|---|
| Üniversite | GK1, GK2, ORG1, ORG2, FK1, FK2, AK1, AK2, AN1, AN2, BK, EA, KK | `universite/kimya/<blok>/` ders_notu.md, cozumlu_problemler.md, sorular.json |
| TUS | TUS-BIY, TUS-ANAT, TUS-FIZ, TUS-HIST, TUS-MIK, TUS-PAT, TUS-FAR, TUS-DAH, TUS-CER, TUS-PED, TUS-KD | Aynı klasör. Ders "TUS", kitap modüle göre ayrılır. |
| Olimpiyat | OLI | `olimpiyat/kimya/<blok>/` konu_notu.md, cozumlu_ornekler.md, sorular.json |
| IB | IB | `ib/kimya/<konu>/` ders_notu.md, havuz.json (yalnız `practice` havuzu). Kitap İngilizcedir. |
| Sınav | Dosya adı (uzantısız) | `universite/sinavlar/*.json`, `ib/sinavlar/*.json` |

Olimpiyat denemeleri (`olimpiyat/kimya/_Denemeler/*.md`) henüz JSON değil; çalışma kağıdına girmez.

## 3. Tasarım kuralları (KM)

- **KM1 Renk ve yazı.** Kırmızı #b71f18, koyu #231c1b, sarı #f4c64a, yazı Avenir Next. Sayfa altında solda "www.ferrumone.com | <ders adı>", sağda sayfa numarası yazar.
- **KM2 Kapak.** Üst bant kırmızıdır. Bantta hat etiketi, ders adı ve "Konu anlatımlı soru kitabı" yazar. Sağda derse özgü özgün çizim olur. Altta ünite listesi ve "n ünite · n soru · n çizim" yazar. Örnek bölümde sarı "Örnek bölüm" kutusu çıkar. IB kapağında "not endorsed by the IB" uyarısı zorunludur.
- **KM3 Numara.** Kitap içinde her başlık ünite numarasıyla yazılır (4.3.2). Soru kodu "ünite.no" biçimindedir (4.17), köprü soruları "4.K1" olur. Notlardaki "§3.2" bağlantısı kitapta "Konu 4.3.2" diye yazılır ve o başlığa gider.
- **KM4 Bağlantı.** Soruda "Çözüm →" düğmesi çözüme götürür, çözümde "← Soru" soruya döner. Cevap anahtarındaki her kutu kendi sorusunu açar. İçindekiler ve ünite haritası ilgili başlığa gider.
- **KM5 Soru.** Sorunun başında kırmızı numara etiketi, zorluk yıldızı (★ temel, ★★ orta, ★★★ zor) ve alt başlık bulunur. Çizim sağda durur, metin solda. Seçenekler uzunluğa göre 5, 3 ya da 1 sütuna dizilir. Soru sayfa arasında bölünmez.
- **KM6 Çözüm.** Çözümler iki sütundadır: İlke, Veri, Sonuç, "Neden diğerleri değil?" kutusu ve kırmızı CEVAP kutusu. IB yapılandırılmış sorusunda markscheme maddeleri ile accept, reject ve ECF notları, sonunda TOPLAM puan yer alır.
- **KM7 Çözümlü örnek.** Her örnek kutu içindedir: İlke, Veri (numaralı adım), Sonuç (kırmızı) ve Tuzak (sarı) bölümleri. Uzun örnek sayfa arasında bölünebilir, başlığı tek başına kalmaz. TUS'ta bu bölümün adı "Çözümlü klinik vaka"dır.
- **KM8 Ünite açılışı.** Büyük kırmızı ünite numarası ve ünite adı yer alır. Altında künye (ders, modül, hafta, köprü), "Bu ünitede öğreneceklerin" kutusu (IB'de "Guiding question"), köprü bölümü, tıklanır konu haritası ve dört sayı kutusu bulunur.
- **KM9 Çalışma kağıdı.** Üstte kırmızı çizgi, "ÇALIŞMA KAĞIDI · <fakülte>" etiketi ve sınav adı bulunur. Sayı kutuları soru sayısını, süreyi ve puanı gösterir. Altında ad, numara ve tarih satırı vardır. Her soruda kitaptaki ünite ve konu yazar. Klasik sorunun altında cevap alanı bırakılır.
- **KM11 Sınav kapağı** (kullanıcı kararı, 2026-12-11). Her vize, final, deneme ve test çalışma kağıdı tam sayfa kapakla başlar. Kapakta şunlar bulunur:
  - kırmızı bant, ders adı ve derse özgü çizim,
  - sayı kutuları: soru, klasik, süre, puan,
  - "Hangi ünite ne kadar önemli?" tablosu: ünite, soru sayısı (klasik puanı "+ K n p"), puan, pay çubuğu ve önem etiketi. Önem puan payından hesaplanır: %15 ve üstü "Çok önemli" (kırmızı), %8 ve üstü "Önemli" (sarı), altı "Az".
  - zorluk dağılımı (temel, orta, zor),
  - tıklanır içindekiler,
  - "Nasıl çalışmalı?" üç adımı.
- **KM12 Formül kağıdı** (kullanıcı kararı, 2026-12-11). Kapaktan sonra, sorulardan önce gelir. Kaynağı `universite/formul/<DERS>.json` dosyasıdır; IB'de sınav dosyasındaki `data_booklet` kullanılır.
  - Yalnız sınavın kapsadığı üniteler basılır. Her ünite bir karttır: kırmızı başlıkta ünite numarası, adı ve "n soru" yazar.
  - Kartın satırlarında solda formül, sağda birim ve ne zaman kullanılacağı bulunur. Altta sarı "dikkat" kutusu sık yapılan hatayı yazar.
  - Sonda koyu başlıklı "Sabitler ve dönüşümler" kartı ve atom kütleleri yer alır. Kartlar iki sütuna dizilir, sayfa arasında bölünmez.
  - Formül dosyası yoksa betik uyarı verir ve kağıdı formülsüz basar. Yeni dersin formül dosyasını Claude yazar, Codex bilimsel denetimden geçirir.
- **KM10 Dil.** Türkçe hatlarda etiketler Türkçe, IB'de İngilizcedir. Kitaba giren içerik de etiketlerle aynı dilde olmalıdır (§5).

## 4. İş akışı

1. **Ne basılacak?** `liste` ile kodu ve sınavı bul. Kullanıcı "örnek" dediyse `--blok` ile tek ünite bas. "Final" ya da "vize" derse sınav çalışma kağıdı ister; tam kitap değildir.
2. **Bas:** `python3 standart/araclar/konu_kitabi.py <KOD> [--blok …] [--boy a4|tablet|ikisi] [--ad …]`. Headless Chrome gerektiğinden sandbox dışında çalıştır.
3. **Göz denetimi:** `swift standart/araclar/pdf_resim.swift <pdf> <klasör> 1,3,…` ile sayfaları PNG yap ve bak. En az şu sayfalar görülür:
   - kapak ve ünite açılışı,
   - bir konu sayfası ve bir çözümlü örnek,
   - görselli bir soru sayfası,
   - bir çözüm sayfası ve cevap anahtarı.

   Uzun kitapta her üniteden bir sayfa seçilir. Şunlar aranır: taşma, kesik çizim, boş sayfa, bozuk liste, görünmeyen renk.
4. **İçerik denetimi:** Kitap, Denetim Motoru'ndan geçmiş ve mühürlenmiş sorudan basılır. Yeni sınav için önce `denetim.py` çalıştırılır.
5. **Teslim:** PDF'yi kullanıcıya gönder. Baskı ve tashih işi AGENTS iş bölümüne göre Codex'e geçer; Claude kitabı kurar ve gösterir.

## 5. Bilinen açıklar (2026-12-11)

- Formül dosyası şimdilik yalnız GK1 için var (`universite/formul/GK1.json`). Öteki dersler ve TUS modülleri kapak ile basılır, formül kağıdı olmadan.

- IB havuzundaki `explanation` ve `distractors` notları Türkçedir. Bu notlar İngilizce kitapta çevrilmeden basılmaz.
- 22 IB konusundan yalnız S1.4'ün ders notu var. Öteki IB konuları kitaba ancak notları yazılınca girer.
- Ders notlarında konu içi şekil yok. Kitaptaki çizimlerin tamamı soru çizimleridir.
- Bazı notlarda "u_rms", "P_gaz" gibi alt çizgili yazım kalmıştır; bunlar notta düzeltilir.
