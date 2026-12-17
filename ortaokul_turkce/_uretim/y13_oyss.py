"""T.Y.5.13 · OYSS (5 madde, tek set). Durum metinleri y13_testler.py'den; görseller gorseller/turkce/5/T.Y.5.13."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5"); sys.argv = sys.argv[:1] + ["0"]
from oyss import M, yaz_oyss
from y13_testler import D01, D06, D10, D13, G1, TARIF, ETIKETLI
K = "T.Y.5.13"
def V(v):
    e = {"etiket": False} if v not in ETIKETLI else ({"adlar": ETIKETLI[v]} if ETIKETLI[v] else {})
    return {"_v": (K, v, e), "cizim": {"tur": "grafik" if v[0] == "G" else "resim", "tarif": TARIF[v], "durum": "cizildi", "cizen": "matplotlib" if v[0] == "G" else "vektorkit"}}
OKU = "Metni okuyunuz ve resmi inceleyiniz.\n\n"
S = []
S.append(M("K", "resim", OKU + D01,
  [("a", "Can'ın o anki duygusunu anlatan bir deyimi yazınız.", "Havalara uçmak / ayakları yere değmemek / sevinçten uçmak (uygun bir deyim)", 4),
   ("b", "Yazdığınız deyimi Zeynep'in yazısına uyacak bir cümlede kullanınız.", "Örnek: Adı okununca Can sevinçten havalara uçtu. (Deyim anlamına uygun ve olaya bağlı kullanılmış)", 6)],
  "a ve b doğru: 10 puan.", "a 4 puan; b'de bağlama uygunluk 3, cümle kuruluşu 3 puan.", "Deyim yazılamamış ya da anlamına aykırı kullanılmış.", **V("V01")))
S.append(M("O", "resim", OKU + D06,
  [("a", "Zeynep'in durumunu anlatmak için bir ikileme yazınız.", "Telaşla koşar adım / apar topar / çabuk çabuk / hızlı hızlı (uygun bir ikileme)", 4),
   ("b", "Yazdığınız ikilemeyi kullanarak Zeynep'in ne yaptığını anlatan bir cümle kurunuz.", "Örnek: Zeynep çamaşırları apar topar toplayıp içeri taşıdı.", 6)],
  "a ve b doğru: 10 puan.", "a 4 puan; b'de ikilemenin bağlama uygunluğu 3, cümle kuruluşu 3 puan.", "İkileme yazılamamış.", **V("V06")))
S.append(M("O", "resim", OKU + D10,
  [("a", "Resimdeki akşamı anlatmak için üç ayrı duyuya ait birer sözcük ya da söz öbeği yazınız. Her birinin hangi duyuya ait olduğunu belirtiniz.", "Örnek: çıtırdayan soba (işitme), kestane kokusu (koklama), sıcacık oda (dokunma), dumanı tüten kestane (görme)", 9),
   ("b", "Bu sözcüklerden ikisini kullanarak Defne'nin yazısına uygun bir cümle yazınız.", "Örnek: Sobanın üstünde çıtırdayan kestanelerin kokusu odayı sarmıştı.", 6)],
  "a ve b doğru: 15 puan.", "a'da her sözcük ve duyu 3 puan; b'de her sözcüğün uygun kullanımı 3 puan.", "Duyu sözcüğü yazılamamış.", **V("V10")))
S.append(M("O", "grafik", G1,
  [("a", "Grafiğe göre öğrencilerin yazılarında en az kullandığı söz varlığı unsurunu ve kullanım sayısını yazınız.", "Atasözü · 6", 4),
   ("b", "Öğretmen bu sonuca göre öğrencilere bir öneride bulunacak. Bu öneriyi bir cümleyle yazınız ve oyunla ilgili bir atasözünü örnek veriniz.", "Örnek: Yazılarınızda atasözlerine de yer veriniz. · Örnek atasözü: Birlikten kuvvet doğar. / Damlaya damlaya göl olur. (uygun bir atasözü)", 6)],
  "a ve b doğru: 10 puan.", "a'da her bilgi 2; b'de öneri 3, atasözü 3 puan.", "Grafik okunamamış.", **V("G01")))
S.append(M("Z", "resim", OKU + D13 + "\n\nElif'in yerine siz yazacaksınız. Resimdeki pazar yerini anlatan, en az 8 cümlelik bir yazı yazınız. Yazınızda en az bir deyim, bir ikileme ve üç farklı duyuya ait sözcük kullanınız. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 55 puan.", "Başlık 5; resimdeki ayrıntılara uygun içerik 10; deyimin anlamına uygun kullanımı 8; ikilemenin uygun kullanımı 8; üç farklı duyuya ait sözcük 12 (her biri 4); en az 8 cümle ve anlam bütünlüğü 6; yazım-noktalama 6.", "Yazı yazılmamış.",
  puan=55, beklenen="Tezgâhların renklerini, satıcının sesini, simit kokusunu anlatan; örneğin \"ağzı sulanmak\" deyimi, \"rengârenk\" ya da \"bağıra bağıra\" ikilemesi ve görme, işitme, koklama sözcükleri içeren, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130, **V("V13")))

yaz_oyss(S, "/mnt/project-files/ortaokul_turkce/5_sinif/T.Y.5.13/OYSS", 5, K, "Yazısını zenginleştirecek biçimde söz varlığını kullanabilme", "T5_Y13", "Yazıda Söz Varlığı", "1. Tema Oyun Dünyası · 1-6. hafta", bolumler=[(0, 5)])
