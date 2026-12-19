# İTA.8.3.4 · Görsel planı

İTA.8.3.4 görselleri: Tekâlif-i Millîye Emirleri doğrultusunda yapılan uygulamalar. Görselde yazı yok.
Grafik verisi emirlerdeki oranlardır: erzak %40, ticari mal %40, taşıt %20 (ayda bir sefer).

Gerçek kişi portresi yok, genel figür. Kod: `sahneler.py` (17 görsel, PNG 2400 px + SVG).

| Kod | Sahne | Hizmet ettiği mantık / kalıp | Cevabı belirleyen öğe | Boş etiket yeri |
|---|---|---|---|---|
| ITA834_V01 | Tekâlif komisyonu: masada defter, sırada eşya getiren halk | Sahne / şema: bağlam, K1 çıkarım, K3 konum, Tip3c | Sahnede tarif edilen öğeler | Halkalar / bantlar |
| ITA834_V02 | toplanan eşyalar: çorap, çamaşır, çarık, çuvallar, nal | Sahne / şema: bağlam, K1 çıkarım, K3 konum, Tip3c | Sahnede tarif edilen öğeler | Halkalar / bantlar |
| ITA834_V03 | çubuk grafik: erzak %40, ticari mal %40, taşıt %20 (kategori adları boş) | Grafik (matplotlib): bağlam, K1 çıkarım, K3 konum, Tip3c | Sahnede tarif edilen öğeler | Halkalar / bantlar |
| ITA834_V04 | daire grafik: %40 teslim edilen pay, %60 kalan | Grafik (matplotlib): bağlam, K1 çıkarım, K3 konum, Tip3c | Sahnede tarif edilen öğeler | Halkalar / bantlar |
| ITA834_V05 | evde dikiş/örgü yapan kadınlar, sepet (cephe için giyecek) | Sahne / şema: bağlam, K1 çıkarım, K3 konum, Tip3c | Sahnede tarif edilen öğeler | Halkalar / bantlar |
| ITA834_V06 | demirci ocağı: örs, çekiç, nal (emir: demirci-marangoz çalışacak) | Sahne / şema: bağlam, K1 çıkarım, K3 konum, Tip3c | Sahnede tarif edilen öğeler | Halkalar / bantlar |
| ITA834_V07 | Belge kâğıdı (tur=resmi) | Belge, H1 kaynak | Belge metni (sonra) | Metin alanı |
| ITA834_V08 | Boş tablo (ikonlu satırlar) (satir=4, sutun=3, ikonlar=['kagni', 'top_mermisi', 'ekmek', 'kitap_acik']) | Tablolu, K6 / K10 | Satır ikonları | Hücreler |
| ITA834_V09 | Neden-sonuç şeması: n sebep kutusu → 1 sonuç (n=3) | K9 neden-sonuç | Okların birleştiği kutu | Tüm kutular |
| ITA834_V10 | Tek olay → n sonuç kutusu (n=4) | K9 / K4 çok yönlü sonuç | Dallanan oklar | Tüm kutular |
| ITA834_V11 | Kadro öğrencileri ve boş konuşma balonları (emre/defne/ali) | K13 görüş / Tip3d düzeltme | Kimin balonu | Balonlar |
| ITA834_V12 | Numara halkalı olay kartları (n=6) | K7 sıralama / K10 numaralı bilgi | Kart numaraları | Kartlar |
| ITA834_V13 | D/Y dallanma ağacı, 8 çıkış () | K12 D/Y | Dallanma | 7 kutu, 8 çıkış |
| ITA834_V14 | İki sütun eşleştirme kutuları (n=5, m=5) | K6 eşleştirme | Numara-harf halkaları | Tüm kutular |
| ITA834_V15 | Kavram haritası: merkez + dallar (n=6) | K8 kavram-özellik | Merkez-dal | Kutular |
| ITA834_V16 | İkili Venn şeması () | K2 karşılaştırma | Kesişim alanı | 2 başlık, 3 alan |
| ITA834_V17 | Yatay zaman şeridi (n=4, isaretli=None) | K7 sıralama / K5 eksik halka (kesikli kutu) | Durak sırası | Kutular |
