# Kendi çizimlerimiz
`python3 bas.py t_82.py ÇIKTI [KOD…]` tarif dosyasındaki soru görsellerini PNG basar; sonra `../yerlestir.py ÇIKTI` sorulara koyar.
- `motor.py`: yüzeyler (pano, defter, gazete, telgraf, müze…) ve içerik blokları. `harita.py`: haritalar (`bugun=True` günümüz sınırları, yoksa 1914 dolayı). `ortakc.py`: ortak yardımcılar.
- `t_71…t_73`: 7. sınıf, `t_81…t_86`: 8. sınıf İnkılap tarifleri. `metinler.json`: görselde yazacak metinler.
- Simgeler ve yazı tipleri: `npm i @iconify-json/fluent-emoji-flat @iconify-json/noto @fontsource/…` (klasör `NM` ortam değişkeniyle verilir, yoksa `/tmp/ik/node_modules`).
- Kitapta en küçük yazı 1000 birimde 26 olmalı.
