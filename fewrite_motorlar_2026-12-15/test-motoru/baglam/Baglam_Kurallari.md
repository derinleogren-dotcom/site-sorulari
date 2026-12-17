# Bağlam Bankası Kuralları (BK5–BK13)

**Durum:** ✅ onaylı (07.12.2026; BK10–BK13 13.12.2026) · sürüm 1.2 · yalnız kimya 9–12

Bağlam Bankası; MEB kitapları, MEBİ, Ferrum, diğer yayınlar, bilim siteleri ve üniversite kitaplarından derlenen bilim hikâyeleri, gündelik hayat örnekleri, deneyler ve gerçek verilerdir. Her kayıt bir öğrenme çıktısına bağlıdır ve bir kimlik taşır (B-10.1.9-04). İyi bağlamın nasıl olacağını BK1–BK4 (`Mufredat_ve_MEB_Mantigi.md` §3), bağlamın nereden alınıp nasıl kullanılacağını bu sayfa söyler.

## 1. Kurallar

| Kod | Kural |
|---|---|
| **BK5** | **Önce bankaya bak.** Soru ya da etkinlik bir olay, hikâye, deney veya gerçek veri istiyorsa bağlamı bankadan seç. Kullanıcı kimlik verdiyse o kaydı kullan (çıktı söylemediyse hedef, kaydın KİM kodudur); kendi bağlamını verdiyse bankaya bakma. Bağlamsız soruya bağlam ekleme: tanecik modeli, X–Y–Z maddeleri ya da soyut tabloyla daha kısa kurulan soru bağlamsız kalır. |
| **BK6** | **Kapsamı istek belirler.** "Kimya", "Soru fikri" ve Tip, Sınıf etiketleri öneridir: hedef ÖÇ'nün dışına ya da sonraki çıktıya taşan kısmı alma, olayı istenen Tip'e sen çevir. "Dikkat" satırı ve program sınırı (M1–M4) bağlayıcıdır. Kayıt hedefe hiç uymuyorsa söyle, uyanı öner. |
| **BK7** | **Metni yeniden yaz, gerçek sayıyı uydurma.** Kaydın cümlesini kopyalama. Gerçek bir yere, kişiye, ürüne ya da araştırmaya bağlanan sayı "Veri" satırından ya da güvenilir bir kaynaktan (kurum, makale, ders kitabı) gelir; bulamazsan sayısız yaz. Kurgu deneyin ölçümleri (öğrenci, mühendis, adsız fabrika) gerçek yasa ve sabitlerden üretilir; ESınıf2'nin "gerçek değerler" koşulunu da karşılar. "Doğrula" ya da "genel bilgi" işaretli kayıttaki sayı, tarih ve adı doğrulamadan basma. |
| **BK8** | **Tekrar etme.** Bir kimlik aynı testte, kitapta ya da deneme kitabında bir kez kullanılır; set bir kez sayılır (TK4, D9). Önceki testleri `--haric` ile çıkar; aynı olayı anlatan iki kaydı birlikte kullanma. "Ferrum'da kullanıldı" işaretli kaydı ancak olayını ya da verisini değiştirerek kullan. Kullanıcı kullanılmış bir kimliği kendisi verdiyse yaz, bir cümleyle hatırlat. |
| **BK9** | **Kimliği yalnız öğretmene yaz.** Öğrenci sayfasında kimlik görünmez. Cevap anahtarının ya da öğretmen sürümünün sonuna tek satır ekle: `Bağlam: 3 → B-10.1.9-05 · 8–9 → B-10.1.9-07 · 6 → banka dışı`. Değiştirerek kullandığın kaydın da kimliği yazılır. Kurgu ölçüm ya da dış kaynak varsa altına yaz: `Kurgu: 3. sorunun tablosu` · `Kaynak: …`. JSON'da sette `baglamlar.<ad>.banka`, tek soruda `banka` alanı. |
| **BK10** | **Sahneye çevir, düz aktarma.** Kayıt düz metinle ya da basit bir tabloyla soruya aktarılmaz. Olay 3–6 cümlelik bir hikâyeye çevrilir: kim, neyi, hangi amaçla yapıyor (atık sudan metal temizliği, aspirin üretimi, mineralde bakır arama); hangi işlem yapılıyor; neler sabit tutuluyor; hangi kabul ve ilişki veriliyor ("yoğunluk farkı ihmal ediliyor", "yüzey gerilimi arttıkça damla büyür", "Z > X > Y"). Hikâye nedeni söylemez; neden sorulur. |
| **BK11** | **Görsel zorunlu, çok katmanlı ve veri taşır.** Her bağlamda en az bir sahne ya da düzenek görseli ve en az bir veri yapısı (tablo, grafik ya da şema) bulunur. Görsel şu biçimlerden en az birini taşır: önce/sonra, numaralı aşamalar (I, II, III, oklu akış), etiketli ölçü (a, b, V), nitel veri (parlak, sönük, yanmayan lamba; renk skalası). En az iki temsil düzeyi (makro sahne, mikro tanecik modeli, sembolik formül ya da denklem) büyüteç dairesi, ok ya da ortak renk koduyla birbirine bağlanır; lejant konur. Görsel metni ve tabloyu yinelemez, cevabı vermez. |
| **BK12** | **Kaynakları birleştirt.** Kök metni, görseli ve tabloyu birlikte işaret eder ("metin, tablo ve görsellerdeki değişimler dikkate alındığında"). Öncüller ya da seçenekler farklı kaynaklara dayanır; en az biri iki kaynağı birleştirmeden çözülmez; çeldiricilerden biri tablodan ya da görselden aşırı genellemedir. Sette en az bir soru şunlardan biridir: değişken kontrolü (hangi iki deneme karşılaştırılır), model değerlendirme (kasıtlı eksik ya da hatalı model), yeni koşula aktarma ("… ısıtılırsa", "… alüminyumla yapılırsa"). |
| **BK13** | **Kalite tabanı örneklerdir.** Bağlam görseli `Gorsel_Standardi.md` §2 "Bağlam sahnesi" tabanını karşılar: yarı gerçekçi ya da fotogerçekçi 3B cam ve metal, gerçek nesne ve mineral görüntüsü, gölgeli tanecik modeli, renk açıklaması. Kullanıcının 13.12.2026'da verdiği örneklerin (bakteri ve ağır metal, aspirin, damlalık ve yüzey gerilimi, DNA, feromon düzeneği, ozon, sabun ve misel, H–Cl potansiyel enerji, NaCl iletkenlik, Orbital mineral, efüzyon, CaCl₂ modeli) altına inen görsel basılmaz. Kompozisyon kopyalanmaz (GS2); yalnız kalite düzeyi alınır. |

## 2. Arama

Komutu kullanıcının klasöründe çalıştır, betiği tam yoluyla yaz (`<skill>`: bu skill'in klasörü). Öneriler her çağrıda değişir; hedef süreç bileşenini en çok besleyen, sete yetecek veri taşıyan, herkesin tanıdığı durumu seç. ✓ kaydın istenen Tip, tür ya da veriyi taşıdığını gösterir; ✓ yoksa olayı istenene sen çevir. Öneriler zayıfsa bütün listeye bak.

```bash
python3 <skill>/baglam/bul.py --oc 10.1.9 --oneri 4                                # hedef çıktı için 4 öneri
python3 <skill>/baglam/bul.py --oc "9. sınıf hâl değişimi" --oneri 4               # kodu bilinmeyen konu
python3 <skill>/baglam/bul.py --oc 10.1.8-11 --oneri 2                             # bölüm ya da deneme: her çıktıya 2 öneri
python3 <skill>/baglam/bul.py --oc 10.1.9 --oneri 4 --haric B-10.1.9-05,testler/   # kullanılanlar çıkar (kimlik, dosya, klasör)
python3 <skill>/baglam/bul.py --oc 10.1.9 --ozet                                   # çıktının bütün listesi
python3 <skill>/baglam/bul.py --id B-10.1.9-04                                     # kimliği bilinen kayıt
python3 <skill>/baglam/bul.py --ara "limon" --ozet                                 # yalnız bağlam aranıyorsa
```

| Ne yazılıyor? | Komuta ekle |
|---|---|
| Gündelik hayat öncüllüsü (Tip1) | `--tip Tip1 --tur GH` |
| Grafikli, tablolu soru (Tip5) | `--tip Tip5 --veri` |
| Deney sorusu (Tip6), ESınıf4, ETip8 | `--tip Tip6 --tur DG` |
| Bağlam seti | Sınıf3: `--tip Sınıf3` · Sınıf4: `--tip Sınıf4,Sınıf3` |
| Karar sorusu (Tip3k), ESınıf5a | `--tip Tip3k,ÖM13` |
| Keşif etkinliği (ESınıf1) | `--tur GH,BH,DG` |
| OYSS (Sınıf5) | `--tip Sınıf5,Sınıf3` |

Türler: GH gündelik hayat · BH bilim hikâyesi · BB bilimsel bilgi · TS teknoloji ve sanayi · SB sağlık ve beden · ÇS çevre ve sürdürülebilirlik · KK kültür, tarih, sanat · DG deney ve gözlem.

## 3. Kayıttan soruya

1. **Nedeni metinden çıkar.** Kayıt çoğu zaman olayı açıklamasıyla anlatır. Gözlem ve veri metinde kalır, açıklama sorulur; yoksa cevap metinde hazır durur.
2. **Bağlamı sil, soruyu çöz.** Yine çözülüyorsa bağlam süstür; kökü metindeki veriye bağla (BK1).
3. **Kayıt sete yetmiyorsa besle.** Aynı olaya ikinci bir koşul, öğrenci gözlemi ya da ölçüm ekle (BK7); olmuyorsa soru sayısını azalt (denemede azaltılmaz) ya da başka kayıt seç.
4. **Yapay hikâye kurma, süsü at.** Olay gerçek hayatta böyle olur mu? Kalan her cümle ve görsel bir soruya hizmet eder; yalnız set ve keşif sahnesinin görseli veri taşımadan durumu tanıtabilir (metinle çelişmez). Kullanıcı bilim hikâyesi istediyse kim, nerede, ne zaman ve neyi merak etti, metinde dursun; kayıtta eksikse güvenilir kaynaktan tamamla.
5. **Etkinlikte** "Soru fikri" görev olur (çoktan seçmeli yasak): metin → ETip7a, grafik ve tablo → ETip6a, deney → ETip7c ya da ETip8, karar → ETip7b ve ETip4a. Karar etkinliği tek kayda sığmaz: olayı bir kayıttan, seçenekleri ve veriyi 1–2 kayıttan al.
6. **Sahneyi planla (BK10–BK13).** Kartın "Sahne" ve "Kanıt haritası" satırlarını yaz. Kanıt haritasında her soru ve her öncül ya da seçenek için hangi kaynak parçası (metin cümlesi, görsel paneli, tablo satırı) kullanıldığı görünür; kullanılmayan parça çıkarılır, tek kaynaktan çözülen set BK12'yi karşılamaz.
7. **`cizim` alanı sahne tarifidir.** Codex'in tek okumada çizebileceği kadar ayrıntılı: panel sayısı ve soldan sağa yerleşim; her nesne, malzeme ve bakış; etiketler ve konumları; renk kodu ve lejant; büyüteç daireleri ve içlerindeki tanecik sayısı; görselde bilerek gösterilmeyen (cevabı verecek) ayrıntı. "Bir iki cümle" yetmez.
8. **Bölüm testinde ve denemede** olaylar birbirinden farklı olsun; iki soruda da balon, iki soruda da dalgıç olmaz.
