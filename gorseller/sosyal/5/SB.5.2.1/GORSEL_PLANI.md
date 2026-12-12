# SB.5.2.1 · Yaşadığı ilin göreceli konumu · Görsel planı (14 görsel)

Haritalar kodla çizildi. İl sınırları tr-geojson verisinden, komşu ülkeler Natural Earth 1:50m (kamu malı) verisinden alındı. Veriler `gorseller/sosyal/_harita_veri/` klasöründe. Haritalarda yazı yok. Yön oku harfsiz (K sonra eklenir). Atlas paleti: kara #F1E6CC, deniz #BFDCEF, vurgu #E07A3F, komşu #F7C948.
"Yaşadığı il" sorularında örnek il kullanılır: Konya, Kayseri, Samsun, Eskişehir, Bursa, Ankara.

| Kod | Tür | Sahne | Soru mantığı | Cevabı belirleyen öğeler | Boş etiket yeri |
|---|---|---|---|---|---|
| V01 | harita | Türkiye: Konya turuncu, 9 komşusu sarı | Tip3e doğru, Tip4c | Komşu il sayısı ve yönleri | Başlık bandı |
| V02 | harita | Kayseri turuncu; Sivas, Niğde, Yozgat, K.Maraş'ta boş işaret | Tip2c eşleştirme (yön–işaret) | İşaretlerin Kayseri'ye göre yönü | 4 işaret |
| V03 | harita | Samsun (kıyı) ve Kırşehir (iç) karşılaştırma | Tip5c yargı sütunlu, Tip3b | Denize kıyısı olup olmaması | Alt bant |
| V04 | harita | Ankara'dan 6 ile şematik ulaşım hatları, otobüs ve tren simgesi | Tip3j neden (kavşak konumu), Tip3k | Hatların toplandığı il | Alt bant |
| V05 | harita (yakın) | Eskişehir ve 5 komşusu, her ilde boş kutu | Tip2c, Tip3f problem | Komşuların yönü | 6 kutu |
| V06 | kroki | Okul çevresi: hastane, okul, cami, orman, muhtarlık, market, kütüphane, itfaiye; raptiye | Tip3i, Tip3k (yer tarifi) | Raptiyenin konumu, sokaklar | (yazısız) |
| V07 | sahne | Dağ gezisinde pusula ve harita kullanan öğrenciler | Tip1, Tip3h | Pusula, harita | Kişi altları |
| V08 | harita | Ankara vurgulu; Edirne, Trabzon, Antalya, Van'da boş işaret | Tip4b sütunlu (yön), Tip3e | İşaretlerin Ankara'ya göre yönü | 4 işaret |
| V09 | silüet + harita | Trabzon, Erzurum, Antalya silüetleri ve Türkiye'deki yerleri | Tip2a eşleştirme, Tip5c | Kıyı/iç, kuzey/güney | Numara daireleri |
| V10 | belge | Defterde Bursa ve komşuları çizimi, sağ sayfa boş satırlar | OYSS K3/K18, Tip3d | Bursa'nın denize ve komşulara göre konumu | Sağ sayfa |
| V11 | şema | Samsun merkezde, oklarla liman, akarsu, dağ, havalimanı, demiryolu | Tip3l, Tip4d | İkonlar | İkon altları |
| V12 | harita (güzergâh) | Ankara → Kırıkkale → Çorum → Amasya → Samsun kesik çizgi | Tip3i sıralama, Tip5d | Geçilen iller | Durak daireleri |
| V13 | sahne | Sınıfta duvar haritası (Konya vurgulu), öğretmen ve öğrenciler | Tip1, Tip3c | Haritadaki vurgulu il | Kişi altları |
| V14 | 4 harita kutusu | Konya ile Karaman / Adana / Aksaray / Kütahya | Tip3a olumsuz (komşu olmayan), Tip4a | Ortak sınır var mı: Adana ve Kütahya yok | Numara daireleri |

## 2. tur (soru yazımı sırasında eklenenler, 11.12)
| Kod | Tür | İçerik | Bant / işaret sırası |
|---|---|---|---|
| V15 | yakın harita | Samsun ve 5 komşusu, kuzeyde Karadeniz | 0 Amasya, 1 Çorum, 2 Ordu, 3 Sinop, 4 Tokat, 5 Samsun |
| V16 | yakın harita | Kayseri ve 6 komşusu | 0 Adana, 1 K.Maraş, 2 Nevşehir, 3 Niğde, 4 Sivas, 5 Yozgat, 6 Kayseri |
| V17 | yakın harita | Konya ve 9 komşusu | 0 Afyon … 8 Niğde (alfabetik), 9 Konya |
| V18 | yakın harita | Trabzon ve 4 komşusu | 0 Bayburt, 1 Giresun, 2 Gümüşhane, 3 Rize, 4 Trabzon |
| V19 | Türkiye + işaret | Kayseri vurgulu | i0 Trabzon, i1 İzmir, i2 Hatay, i3 Van; bant 4 başlık |
| V20 | Türkiye + işaret | Eskişehir vurgulu | i0 İstanbul, i1 Antalya, i2 Samsun, i3 Diyarbakır |
| V21 | Türkiye + işaret | Denizler: Trabzon, Antalya, İzmir, Eskişehir renkli | i0–i3 aynı sırada |
| V22 | konum kartı | Eskişehir: tren, akarsu, uçak, kitap, dağ | 0–4 (4 dağ: zemin={4}) |
| V23 | Türkiye | Bursa vurgulu, komşular sarı | bant 0 başlık |
| V24 | yakın harita | İzmir ve 3 komşusu | 0 Aydın, 1 Balıkesir, 2 Manisa, 3 İzmir |
| V25 | yakın harita | Antalya ve 6 komşusu | 0 Burdur, 1 Isparta, 2 Karaman, 3 Konya, 4 Mersin, 5 Muğla, 6 Antalya |
| V26 | yakın harita | Erzurum ve 9 komşusu, komşu ülkeler gri | 0 Ağrı … 8 Rize (alfabetik), 9 Erzurum |
| V27 | yakın harita | Mersin ve 5 komşusu | 0 Adana, 1 Antalya, 2 Karaman, 3 Konya, 4 Niğde, 5 Mersin |
| V28 | yakın harita | Edirne, Bulgaristan ve Yunanistan gri | 0 Çanakkale, 1 Kırklareli, 2 Tekirdağ, 3 Edirne |
| V29 | yakın harita | Van, Van Gölü, doğuda İran | 0 Ağrı, 1 Bitlis, 2 Hakkari, 3 Siirt, 4 Şırnak, 5 Van |
| V30 | Türkiye + işaret | Antalya vurgulu | i0 Edirne, i1 Sinop, i2 Van, i3 İzmir |
| V31 | Türkiye + işaret | Erzurum vurgulu | i0 İstanbul, i1 Adana, i2 Trabzon, i3 Hakkari |
Not: V06 krokiye 8 bina etiket kutusu eklendi (KROKI sözlüğü, s5_2_1_ortak.py).
