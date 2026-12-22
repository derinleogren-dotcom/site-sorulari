ES = {"A": "T", "T": "A", "G": "C", "C": "G"}
def serit(x, y, d, tur, w=20):
    """tur: e eski, y yeni, b boş"""
    f, r = {"e": ("#0b5e44", "#fff"), "y": ("#fbdcae", "#222"), "b": ("#fff", "#fff")}[tur]
    return "".join(f'<rect x="{x+i*w}" y="{y}" width="{w}" height="21" fill="{f}" stroke="#444"/>' + ("" if tur == "b" else f'<text x="{x+i*w+w/2}" y="{y+15.5}" font-size="13" font-weight="700" fill="{r}" text-anchor="middle">{c}</text>') for i, c in enumerate(d))
def dna(x, y, d, u, a, w=20, d2=None):
    d2 = d2 or "".join(ES[c] for c in d)
    return serit(x, y, d, u, w) + "".join(f'<path d="M{x+i*w+w/2} {y+21}v7" stroke="#888" stroke-width="2"/>' for i in range(len(d))) + serit(x, y + 28, d2, a, w)
def panel(x, y, ad, d):
    return f'<rect x="{x}" y="{y}" width="342" height="142" rx="6" fill="#fafdfc" stroke="#b9d9cd"/><text x="{x+12}" y="{y+22}" font-size="15" font-weight="700">{ad}</text><text x="{x+70}" y="{y+40}" font-size="12" text-anchor="middle">Önce</text>' + dna(x+20, y+48, d, "e", "e") + f'<path d="M{x+134} {y+73}h34m-8-5l9 5-9 5" fill="none" stroke="#c01f1f" stroke-width="2.4"/>' + dna(x+216, y+12, d, "e", "y") + dna(x+216, y+80, d, "y", "e") + f'<text x="{x+206}" y="{y+41}" font-size="12" text-anchor="end">1.</text><text x="{x+206}" y="{y+109}" font-size="12" text-anchor="end">2.</text>'
SEMA = '<svg viewBox="0 0 700 316" width="176mm">' + panel(2,2,"K","ACGTT") + panel(356,2,"L","GGATC") + panel(2,150,"M","TTCAG") + panel(356,150,"N","CAAGT") + '<rect x="150" y="299" width="14" height="13" fill="#0b5e44" stroke="#444"/><text x="170" y="310" font-size="12">Eski zincir</text><rect x="350" y="299" width="14" height="13" fill="#fbdcae" stroke="#444"/><text x="370" y="310" font-size="12">Yeni zincir</text></svg>'
KARE = '<svg viewBox="0 0 700 165" preserveAspectRatio="xMidYMid meet">' + "".join(f'<rect x="{4+i*174}" y="22" width="168" height="138" fill="#fff" stroke="#888"/><text x="{88+i*174}" y="15" font-size="13" font-weight="700" text-anchor="middle">{i+1}. kare</text>' for i in range(4)) + dna(38, 66, "ACGTT", "e", "e") + dna(560, 32, "ACGTT", "e", "y") + dna(560, 100, "ACGTT", "y", "e") + '</svg>'
SINA = '<svg viewBox="0 0 700 172" width="172mm"><text x="4" y="16" font-size="14" font-weight="700">R parçası</text><text x="75" y="54" font-size="12" text-anchor="middle">Önce</text>' + dna(15, 62, "GATCCA", "e", "e") + '<path d="M144 86h34m-8-5l9 5-9 5" fill="none" stroke="#c01f1f" stroke-width="2.4"/>' + dna(195, 24, "GATCCA", "b", "b", 22) + dna(195, 98, "GATCCA", "b", "b", 22) + '<path d="M362 4V166" stroke="#aaa" stroke-dasharray="5 4"/><text x="376" y="16" font-size="14" font-weight="700">S parçası (Tarık’ın çizimi)</text><text x="431" y="54" font-size="12" text-anchor="middle">Önce</text>' + dna(376, 62, "TGCAG", "e", "e", 22) + '<path d="M500 86h34m-8-5l9 5-9 5" fill="none" stroke="#c01f1f" stroke-width="2.4"/>' + dna(560, 24, "TGCAG", "e", "e", 22) + dna(560, 98, "TGCAG", "y", "y", 22, "ACGCC") + '</svg>'
O = lambda s: ("o", s)
E = dict(
 kod="F.8.2.1.3", sinif=8, tur="Yapılandırma (konu sırasında)", baslik="Kertenkelenin Yeni Kuyruğu", bicim="Grup çalışması (3–4 kişi)", sure="30 dakika",
 kazanim="DNA'nın kendini nasıl eşlediğini ifade eder.",
 amac="DNA’nın kendini nasıl eşlediğini örneklerden kendimiz bulmak ve kendi cümlemizle anlatmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.2.1.3_E2_G1", en=66, metin="<p>Bahçe duvarında yaşayan bir geko, kediden kaçarken kuyruğunu bırakıyor. Haftalar içinde yerine yeni bir kuyruk uzuyor. Bunun için hücreler bölünüyor, her bölünmeden önce de DNA’nın miktarı iki katına çıkıyor.</p><p>Biyolog Meltem, kuyruk hücrelerinden dört DNA parçasını önce ve sonra modelliyor. Baştaki zincirleri koyu, sonradan oluşanları açık renkle gösteriyor.</p>"),
  dict(t="gorev", no=1, tur="Modelleri incele", k="Dört DNA parçasını önceki ve sonraki hâlleriyle karşılaştırınız. K sütununu örnek alarak tabloyu doldurunuz.", ciz=SEMA,
       tablo=dict(yuk=11, gen=["70mm","27mm","27mm","27mm","27mm"], bas=["Neye bakıyoruz?", "K", "L", "M", "N"], satir=[
        ["Sonunda kaç DNA var?", O("2"), ("?","2"), ("?","2"), ("?","2")],
        ["1. DNA’da kaç eski, kaç yeni zincir var?", O("1 eski, 1 yeni"), ("?","1 eski, 1 yeni"), ("?","1 eski, 1 yeni"), ("?","1 eski, 1 yeni")],
        ["2. DNA’da kaç eski, kaç yeni zincir var?", O("1 eski, 1 yeni"), ("?","1 eski, 1 yeni"), ("?","1 eski, 1 yeni"), ("?","1 eski, 1 yeni")],
        ["Eski zincirdeki A’nın karşısına hangi baz gelmiş?", O("T"), ("?","T"), ("?","T"), ("?","T")],
        ["Eski zincirdeki G’nin karşısına hangi baz gelmiş?", O("C"), ("?","C"), ("?","C"), ("?","C")],
        ["İki DNA’nın baz dizilişi baştakiyle aynı mı?", O("Evet"), ("?","Evet"), ("?","Evet"), ("?","Evet")]])),
  ],[
  dict(t="gorev", no=2, tur="Aradaki kareleri çiz", k="K parçasının ilk ve son hâli bellidir. Arada neler olmuş olabileceğini 2. ve 3. karede çiziniz.", kutu=46, zemin=KARE,
       cev="2. kare: İki eski zincir birbirinden ayrılır (ACGTT ile TGCAA). 3. kare: Ayrılan her eski zincirin karşısına serbest nükleotidler yerleşir (A–T, G–C); yeni zincirler yarım görünür."),
  dict(t="gorev", no=3, tur="Kuralını yaz", k="DNA’nın kendini nasıl eşlediğini üç cümleyle yazınız: Önce ne olur? Yeni zincir nasıl oluşur? Sonuçta oluşan DNA’lar nasıldır?", satir=4,
       cev="Önce DNA’nın iki zinciri birbirinden ayrılır. Her eski zincirin karşısına uygun nükleotidler gelir; A ile T, G ile C eşleşir. Sonunda baştakiyle aynı baz dizilişinde iki DNA oluşur, her birinde bir eski bir yeni zincir vardır."),
  dict(t="gorev", no=4, tur="Kuralını sına", k="<b>R parçası:</b> Kuralınıza göre boş kareleri harflerle doldurunuz, eski zincirleri karalayınız. <br><b>S parçası:</b> Tarık’ın çiziminde kuralınıza uymayan iki yer var. Hangileri, neden?", ciz=SINA, satir=2,
       cev="R: İki DNA da GATCCA / CTAGGT dizilişindedir. Birinde üstteki, ötekinde alttaki zincir eskidir. S: 1) İki eski zincir aynı DNA’da kalmış; her DNA’da bir eski, bir yeni zincir olmalıydı. 2) 2. DNA’da A’nın karşısına C gelmiş; T gelmeliydi."),
  dict(t="gorev", no=5, tur="Çıkış sorusu", k="Kuyruk hücresi DNA’sını eşlemeden bölünseydi yeni hücrelerde ne eksik olurdu? Nedeniyle açıklayınız.", satir=3,
       cev="Hücrelere DNA’nın tamamı ulaşmazdı; kalıtsal bilgi eksik kalırdı. Eşlenme sayesinde iki yeni hücre de aynı ve eksiksiz bilgiyi alır."),
 ]],
 ogretmen=[
  ("Uygulama", ["8 dk: Metin ve 1. görev. Grup üyeleri L, M ve N sütunlarını paylaşır, sonra birbirini denetler.", "7 dk: 2. görevi önce herkes tek başına çizer, sonra çizimler karşılaştırılır.", "5 dk: 3. görevde grup ortak cümlelerde uzlaşır.", "10 dk: 4 ve 5. görev bireysel yapılır."]),
  ("Dikkat", "Eşlenmenin basamaklarını etkinlikten önce anlatmayınız; 3. görevde kendileri yazar. Enzim adları ve “yarı korunumlu” terimi bu düzeyde istenmez."),
  ("Kabul edilen farklı yanıtlar", ["2. görev: Zincirlerin fermuar gibi bir uçtan açıldığı ya da tamamen ayrıldığı çizimler kabul edilir.", "3. görev: “Eski zincir yenisine örnek olur” ya da “kalıp olur” denebilir.", "4. görev: R’nin iki DNA’sının yeri değişebilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Eski DNA olduğu gibi kalır, yanına yepyeni bir DNA yapılır.” Sorunuz: K’nin 1. DNA’sında kaç koyu zincir görüyorsun?", "“Yeni zincir, karşısındaki eski zincirle aynı harflerden oluşur.” Sorunuz: Eski zincirdeki A’nın karşısında hangi harf var?", "“Eşlenme sonunda iki farklı DNA oluşur.” Sorunuz: İki DNA’nın üst zincirlerini soldan sağa okur musun?"]),
  ("İsteğe bağlı puanlama", "Örüntüyü bulma, kuralı yazma ve sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "2. görev için harfleri kâğıt parçalarına yazdırıp önce sıra üstünde ayırtınız ve eşleştirtiniz, sonra çizdiriniz."),
  ("Zenginleştirme", "R’nin iki DNA’sı bir kez daha eşlensin. Oluşan dört DNA’da kaç zincir baştaki eski zincirdir? (İki zincir; iki DNA’da birer tane.)"),
  ("Dayanak", "Program F.8.2.1.3. Gekolar bırakılan kuyruğu yeniden uzatır; yeni kuyruk eskisinin birebir aynısı değildir (iç desteği kemik yerine kıkırdaktır). Biyolog ve DNA dizilişleri kurgudur."),
 ],
 istem={"F.8.2.1.3_E2_G1": "Wide 16:9 scene of a sunny stone garden wall in a Mediterranean yard. In the center, two small house geckos cling to the wall side by side, both facing left, seen from above. The left gecko has a normal long, slender, banded tail. The right gecko has a clearly shorter, thicker, plain unbanded regrowing tail with a visible line where the new part starts. In the background on the ground at the right, a tabby cat sits and looks up at the wall. Correct gecko anatomy, four legs with toe pads. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
)
