"""7. sınıf Unit 1 kırık görsel onarımı (denetim ing78): gri yer tutucular yerine gerçek metin, isimli kartlar.
Çalıştır: python3 -I onar7_u1.py [ad ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gk import *
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
def yol(s, ad): return os.path.join(R, s, "gorseller", ad)

ZEY1 = ("My best friend Defne has got long, red, curly hair. She is taller than me. "
        "I have got a ponytail and I am a bit shorter.")
ZEY2 = ("Defne is very talkative and outgoing because she loves meeting new people. "
        "I am quieter than her, but we are both very friendly.")


def dergi(cikti, ust_renk, baslik, alt_baslik):
    W, H = 1200, 1400; c = Tuval(W, H)
    c.ekle(rect(0.06 * W, 0.03 * H, 0.88 * W, 0.94 * H, "#FFFFFF", rx=6, sw=3), rect(0.06 * W, 0.03 * H, 0.88 * W, 0.12 * H, ust_renk, rx=6, sw=3),
           rect(0.1 * W, 0.2 * H, 0.4 * W, 0.4 * H, P["acik_mavi"], sw=2.5),
           kirp("dg", 0.1 * W, 0.2 * H, 0.4 * W, 0.4 * H, K.kisi("defne", "on_duz", 0.22 * W, 0.92 * H, 0.66 * H) + K.kisi("zeynep", "on_duz", 0.38 * W, 0.92 * H, 0.66 * H)),
           line(0.1 * W, 0.66 * H, 0.9 * W, 0.66 * H, sw=2, color=ust_renk))
    c.ciz()
    c.yaz(0.09 * W, 0.04 * H, 0.82 * W, 0.06 * H, baslik, boy=62, kalin=True, hiza="orta", dikey="orta", renk=(255, 255, 255))
    c.yaz(0.09 * W, 0.098 * H, 0.82 * W, 0.045 * H, alt_baslik, boy=32, italik=True, hiza="orta", dikey="orta", renk=(255, 255, 255))
    c.yaz(0.1 * W, 0.61 * H, 0.4 * W, 0.04 * H, "Defne and me", boy=28, italik=True, hiza="orta", renk=(90, 90, 90))
    c.yaz(0.54 * W, 0.2 * H, 0.36 * W, 0.42 * H, ZEY1, boy=40, aralik=1.4)
    c.yaz(0.1 * W, 0.69 * H, 0.8 * W, 0.2 * H, ZEY2, boy=40, aralik=1.4)
    c.yaz(0.1 * W, 0.9 * H, 0.8 * W, 0.05 * H, "— Zeynep, 7/B", boy=36, kalin=True, italik=True, hiza="sag")
    c.kaydet(cikti)


def kart_ikili(cikti, sol, sag, W=1600, H=700):
    """sol/sag: (kisi, renk, ikonlar, ad, metin)"""
    c = Tuval(W, H); kut = []
    for (ki, rk, ik, ad, met), x in zip((sol, sag), (0.02, 0.51)):
        s, a, m = profil_karti(x * W, 0.08 * H, 0.47 * W, 0.84 * H, ki, rk, ik); c.ekle(s); kut.append((a, m, ad, met))
    c.ciz()
    for a, m, ad, met in kut:
        c.yaz(*a, ad, boy=46, kalin=True, dikey="orta")
        c.yaz(*m, met, boy=34, aralik=1.3)
    c.kaydet(cikti)


def gunluk(cikti):
    W, H = 1600, 1000; c = Tuval(W, H)
    c.ekle(K.mektup_kagidi(0.2 * W, 0.03 * H, 0.6 * W, 0.94 * H, 12),
           f'<g transform="translate(0,{f(0.52*H)}) rotate(-6 {f(0.72*W)} {f(0.2*H)})">' + rect(0.6 * W, 0.06 * H, 0.26 * W, 0.34 * H, "#FFFFFF", sw=3) +
           kirp("gf", 0.62 * W, 0.08 * H, 0.22 * W, 0.26 * H, rect(0.6 * W, 0.06 * H, 0.3 * W, 0.4 * H, P["acik_mavi"], sw=0.01) +
                K.kisi("elif", "on_duz", 0.68 * W, 0.6 * H, 0.45 * H) + K.kisi("zeynep", "on_duz", 0.79 * W, 0.6 * H, 0.45 * H)) + "</g>")
    c.ciz()
    sat = 0.82 * H / 12; y0 = 0.03 * H + 0.12 * H
    c.yaz(0.27 * W, y0 - sat * 0.95, 0.3 * W, sat, "Saturday, 14 October", boy=30, italik=True, aile="serif", renk=(60, 60, 110))
    c.yaz(0.27 * W, y0 + sat * 0.05, 0.3 * W, sat, "Dear Diary,", boy=34, italik=True, aile="serif", renk=(40, 50, 120))
    metin = ["Today I met Zeynep's cousin. She is", "older than Zeynep and she has got short", "black hair. She is very funny because she",
             "tells great jokes. But she is a bit messy."]
    for i, s in enumerate(metin):
        c.yaz(0.27 * W, y0 + sat * (i + 1.05), 0.53 * W, sat, s, boy=34, italik=True, aile="serif", renk=(40, 50, 120))
    c.yaz(0.27 * W, y0 + sat * 6.05, 0.25 * W, sat, "Elif", boy=34, italik=True, aile="serif", renk=(40, 50, 120), hiza="sag")
    c.kaydet(cikti)


def u1_r1():
    dergi(yol("E7_1_R1", "T01.png"), P["mor"], "MY BEST FRIEND", "Class 7/B Magazine · Friends Page")
    dergi(yol("E7_1_R1", "O01.png"), P["yesil"], "FRIENDS CORNER", "School Magazine · Issue 3")
    kart_ikili(yol("E7_1_R1", "T04.png"), ("ali", P["turuncu"], ["futbol_topu", "kitap_acik"], "Ali", "I love football and reading. I'm sporty and hard-working."),
               ("can", P["mor"], ["gitar", "kamera"], "Can", "I play the guitar and I take photos. I'm creative and calm."))
    gunluk(yol("E7_1_R1", "T09.png"))


def u1_r1_t10():
    """Mum: Zeynep ödev yapıyor (masada defter-kalem), Ali kanepede telefonda oyun oynuyor."""
    W, H = 1600, 1000; c = Tuval(W, H)
    c.ekle(K.arka("ap_salon", W, H))
    c.ekle(K.masa(0.13 * W, 0.66 * H, 0.27 * W, 0.97 * H))
    c.ekle(K.kisi("zeynep", "yan_oturan", 0.13 * W, 0.97 * H, 0.58 * H))
    c.ekle(K.nesne("kitap_acik", 0.255 * W, 0.665 * H, h=0.06 * H), K.nesne("kitap_yigini", 0.37 * W, 0.665 * H, h=0.1 * H), K.nesne("kalem", 0.31 * W, 0.665 * H, h=0.035 * H, aci=-30))
    c.ekle(K.kisi("ali", "yan_yerde_kitap", 0.80 * W, 0.71 * H, 0.33 * H, ayna=True))
    c.ekle(K.nesne("akilli_telefon", 0.748 * W, 0.572 * H, h=0.1 * H, capa="merkez", aci=-68))
    c.ekle(K.kisi("anne", "yan_duz", 0.54 * W, 0.97 * H, 0.7 * H, ayna=True))
    c.ekle(K.nesne("zar_kup", 0.62 * W, 0.97 * H, h=0.05 * H), K.nesne("top_oyuncak", 0.95 * W, 0.97 * H, h=0.08 * H))
    c.ciz(); c.kaydet(yol("E7_1_R1", "T10.png"))


def balon(c, x, y, w, h, tx, ty, W, H):
    c.ekle(K.konusma_balonu(x * W, y * H, w * W, h * H, tx * W, ty * H))


def u1_si1():
    """Üç ayrı balon: Zeynep (tanıtım) → Ali (boş soru) → Zeynep (cevap)."""
    W, H = 1600, 1000; c = Tuval(W, H)
    c.ekle(K.mini(dict(bg="ap_okul_bahce", kisiler=[("zeynep", "yan_duz", 0.3, 0.6), ("ali", "yan_duz", 0.7, 0.58, True)],
                       dusunce=[(0.37, 0.3, 0.26, 0.26, 0.33, 0.42, ["dede_on_duz"])]))(W, H))
    bl = [(0.02, 0.03, 0.36, 0.17, 0.28, 0.38), (0.62, 0.08, 0.36, 0.15, 0.69, 0.4), (0.01, 0.27, 0.21, 0.17, 0.26, 0.42)]
    for b in bl: balon(c, *b, W, H)
    c.ciz()
    c.yaz(0.04 * W, 0.04 * H, 0.32 * W, 0.15 * H, "This is my grandpa. He has got a white moustache.", boy=34, hiza="orta", dikey="orta")
    c.yaz(0.64 * W, 0.09 * H, 0.32 * W, 0.13 * H, "_______________________ ?", boy=34, kalin=True, hiza="orta", dikey="orta")
    c.yaz(0.02 * W, 0.28 * H, 0.19 * W, 0.15 * H, "He is very kind and funny.", boy=34, hiza="orta", dikey="orta")
    for t, x, y in (("1", 0.015, 0.02), ("2", 0.605, 0.07), ("3", 0.005, 0.26)):
        c.d.ellipse([x * c.im.width, y * c.im.height, x * c.im.width + 44, y * c.im.height + 44], fill=(124, 58, 237))
        c.d.text((x * c.im.width + 22, y * c.im.height + 22), t, font=font(30, True), fill="white", anchor="mm")
    c.kaydet(yol("E7_1_SI1", "T11.png"))


def u1_sp1():
    # T01: sahnede sunum; panodaki kart adlı ve yaşlı
    W, H = 1600, 1000; c = Tuval(W, H)
    c.ekle(K.mini(dict(bg="ap_sahne", kisiler=[("zeynep", "on_gosteren", 0.25, 0.5, False, 0.85)], balon=[(0.02, 0.03, 0.34, 0.18, 0.25, 0.3)]))(W, H))
    s, a, m = profil_karti(0.45 * W, 0.25 * H, 0.45 * W, 0.42 * H, "dede", P["acik_kahve"], ["satranc", "kitap_acik"]); c.ekle(s)
    c.ciz()
    c.yaz(0.04 * W, 0.04 * H, 0.3 * W, 0.16 * H, "Let me tell you about my grandpa.", boy=34, hiza="orta", dikey="orta")
    c.yaz(*a, "My Grandpa", boy=38, kalin=True, dikey="orta")
    c.yaz(*m, "Name: Hasan\nAge: 72", boy=30)
    c.kaydet(yol("E7_1_SP1", "T01.png"))
    # T02 (site) ve O01 (OYSS): nine kartı, farklı bilgi düzeyi
    for ad, met, renk in (("T02.png", "Age: 68", P["mor"]),
                          ("O01.png", "Age: 68   ·   Lives in: İzmir\nPersonality: kind, patient\nLooks: short grey hair, glasses", P["yesil"])):
        W, H = 1600, 1000; c = Tuval(W, H)
        s, a, m = profil_karti(0.08 * W, 0.12 * H, 0.84 * W, 0.76 * H, "nine", renk, ["boya_paleti", "kek"]); c.ekle(s)
        c.ciz(); c.yaz(*a, "Grandma Ayşe", boy=60, kalin=True, dikey="orta"); c.yaz(*m, met, boy=44, aralik=1.35)
        c.kaydet(yol("E7_1_SP1", ad))
    # T03: dört aile kartı
    W, H = 1600, 1200; c = Tuval(W, H); kut = []
    for (ki, rk, ik, ad, met), (x, y) in zip([("anne", P["turuncu"], ["kamera", "salata"], "Mum", "Age: 41"), ("baba", P["mavi"], ["futbol_topu", "gitar"], "Dad", "Age: 44"),
                                             ("nine", P["mor"], ["boya_paleti", "kek"], "Grandma", "Age: 68"), ("dede", P["acik_kahve"], ["satranc", "kitap_acik"], "Grandpa", "Age: 72")],
                                            [(0.03, 0.04), (0.52, 0.04), (0.03, 0.53), (0.52, 0.53)]):
        s, a, m = profil_karti(x * W, y * H, 0.45 * W, 0.42 * H, ki, rk, ik); c.ekle(s); kut.append((a, m, ad, met))
    c.ciz()
    for a, m, ad, met in kut: c.yaz(*a, ad, boy=40, kalin=True, dikey="orta"); c.yaz(*m, met, boy=32)
    c.kaydet(yol("E7_1_SP1", "T03.png"))
    # T11: soy ağacı, adlı
    W, H = 1600, 1200; c = Tuval(W, H)
    src = open("/mnt/project-files/gorseller/ingilizce/7/E7.1.SP1/sahneler.py", encoding="utf-8").read()
    ns = {}; exec(src[src.index("def soy_agaci"):src.index("def gazete")], {**K.__dict__}, ns)
    svg = ns["soy_agaci"](W, H).replace(f'fill="{P["acik_gri"]}"', 'fill="#FFFFFF"')
    c.ekle(svg); c.ciz()
    for ad, x, y in [("Grandpa", 0.38, 0.12), ("Grandma", 0.62, 0.12), ("Dad", 0.38, 0.45), ("Mum", 0.62, 0.45), ("Ali", 0.38, 0.78), ("Zeynep", 0.62, 0.78)]:
        c.yaz(x * W - 0.07 * W, y * H + 0.1 * H * 1.05, 0.14 * W, 0.045 * H, ad, boy=34, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(yol("E7_1_SP1", "T11.png"))
    # T18: okul gazetesi — başlık boş (sorulan), haber metni dolu
    W, H = 1200, 1400; c = Tuval(W, H)
    c.ekle(rect(0.08 * W, 0.03 * H, 0.84 * W, 0.94 * H, "#FFFFFF", rx=6, sw=3), rect(0.12 * W, 0.08 * H, 0.76 * W, 0.08 * H, "#FFFFFF", rx=6, sw=2),
           line(0.12 * W, 0.19 * H, 0.88 * W, 0.19 * H, sw=3), rect(0.12 * W, 0.23 * H, 0.36 * W, 0.42 * H, P["acik_sari"], sw=2.5),
           kirp("gz", 0.12 * W, 0.23 * H, 0.36 * W, 0.42 * H, K.kisi("ali", "on_duz", 0.3 * W, 1.2 * H, 1.15 * H)))
    c.ciz()
    c.yaz(0.12 * W, 0.035 * H, 0.76 * W, 0.04 * H, "THE SCHOOL TIMES  ·  7th Grade News", boy=30, kalin=True, hiza="orta", dikey="orta", renk=(124, 58, 237))
    c.yaz(0.12 * W, 0.08 * H, 0.76 * W, 0.08 * H, "? ? ?", boy=56, kalin=True, hiza="orta", dikey="orta", renk=(150, 150, 150))
    c.yaz(0.52 * W, 0.23 * H, 0.36 * W, 0.42 * H, "Ali is in class 7/B. Everybody in his class knows him because he always tells jokes and makes his friends laugh. "
          "He has got short dark hair and a big smile.", boy=40, aile="serif", aralik=1.35)
    c.yaz(0.12 * W, 0.66 * H, 0.36 * W, 0.04 * H, "Ali in the school garden", boy=24, italik=True, hiza="orta", renk=(90, 90, 90))
    c.yaz(0.12 * W, 0.71 * H, 0.36 * W, 0.24 * H, "Ali is also a great student. He does his homework every day and studies for hours before exams.", boy=38, aile="serif", aralik=1.35)
    c.yaz(0.52 * W, 0.71 * H, 0.36 * W, 0.24 * H, "\"He never gives up,\" says his teacher. \"He works very hard, and he helps his classmates too.\"", boy=38, aile="serif", aralik=1.35)
    c.kaydet(yol("E7_1_SP1", "T18.png"))


def u1_w1():
    kart_ikili(yol("E7_1_W1", "T03.png"), ("zeynep", P["mavi"], ["satranc", "kitap_acik"], "Zeynep", "Age: 12\nClass: 7/B"),
               ("elif", P["sari"], ["boya_paleti", "kamera"], "Elif", "Age: 13\nClass: 7/A"))
    # T15: e-posta — başlıklar dolu, gövde açılışı + boşluk; portreler adlı
    W, H = 1600, 1000; c = Tuval(W, H)
    x, y, w, h = 0.04 * W, 0.04 * H, 0.7 * W, 0.92 * H
    o = [rect(x, y, w, h, "#FFFFFF", rx=14, sw=3), rect(x, y, w, h * 0.09, P["lacivert"], rx=14, sw=3)]
    for i, cc in enumerate([P["kirmizi"], P["sari"], P["yesil"]]): o.append(circle(x + w * 0.03 + i * w * 0.035, y + h * 0.045, h * 0.017, cc, sw=1))
    for i in range(3):
        yy = y + h * 0.12 + i * h * 0.07
        o.append(rect(x + w * 0.04, yy, w * 0.12, h * 0.05, P["acik_gri"], rx=6, sw=1)); o.append(rect(x + w * 0.18, yy, w * 0.78, h * 0.05, "#FFFFFF", rx=6, sw=1.5))
    o.append(line(x + w * 0.03, y + h * 0.34, x + w * 0.97, y + h * 0.34, sw=1.5))
    o.append(rect(x + w * 0.05, y + h * 0.53, w * 0.9, h * 0.22, "#F4F8FC", rx=10, sw=2).replace('stroke="#3A3A3A"', f'stroke="{P["mavi"]}" stroke-dasharray="12 8"'))
    c.ekle("".join(o), K.ikon("can_on_duz")(0.86 * W, 0.28 * H, 0.22 * H), K.ikon("defne_on_duz")(0.86 * W, 0.66 * H, 0.22 * H))
    c.ciz()
    c.yaz(x + w * 0.15, y, w * 0.6, h * 0.09, "New Message", boy=30, kalin=True, dikey="orta", renk=(255, 255, 255))
    for i, (k, v) in enumerate((("From:", "Elif"), ("To:", "Sam (my pen pal)"), ("Subject:", "My two classmates"))):
        yy = y + h * 0.12 + i * h * 0.07
        c.yaz(x + w * 0.04, yy, w * 0.12, h * 0.05, k, boy=24, kalin=True, hiza="orta", dikey="orta")
        c.yaz(x + w * 0.19, yy, w * 0.76, h * 0.05, v, boy=26, dikey="orta")
    c.yaz(x + w * 0.05, y + h * 0.37, w * 0.9, h * 0.15, "Dear Sam,\nLet me tell you about my classmates Can and Defne.", boy=30, aralik=1.4)
    c.yaz(x + w * 0.05, y + h * 0.53, w * 0.9, h * 0.22, "? ? ?", boy=48, kalin=True, hiza="orta", dikey="orta", renk=(120, 140, 170))
    c.yaz(x + w * 0.05, y + h * 0.8, w * 0.9, h * 0.15, "Write back soon!\nElif", boy=30, aralik=1.4)
    c.yaz(0.79 * W, 0.4 * H, 0.14 * W, 0.05 * H, "Can", boy=34, kalin=True, hiza="orta", dikey="orta")
    c.yaz(0.79 * W, 0.78 * H, 0.14 * W, 0.05 * H, "Defne", boy=34, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(yol("E7_1_W1", "T15.png"))
    # T20: yazma kâğıdı + adlı fotoğraflar
    W, H = 1600, 1000; c = Tuval(W, H)
    c.ekle(K.mektup_kagidi(0.15 * W, 0.03 * H, 0.7 * W, 0.94 * H, 12), K.ikon("ali_on_duz")(0.2 * W, 0.12 * H, 0.18 * H), K.ikon("can_on_duz")(0.8 * W, 0.12 * H, 0.18 * H))
    c.ciz()
    c.yaz(0.12 * W, 0.215 * H, 0.16 * W, 0.05 * H, "Ali (me)", boy=30, kalin=True, hiza="orta", dikey="orta")
    c.yaz(0.72 * W, 0.215 * H, 0.16 * W, 0.05 * H, "Can", boy=30, kalin=True, hiza="orta", dikey="orta")
    sat = 0.82 * H / 12; y0 = 0.03 * H + 0.12 * H
    c.yaz(0.3 * W, y0 - sat, 0.4 * W, sat, "Me and My Best Friend", boy=36, kalin=True, italik=True, aile="serif", hiza="orta", renk=(40, 50, 120))
    for i, t in enumerate(["My best friend is Can. We are in the same class.", "We both have got short dark hair, but ..."]):
        c.yaz(0.23 * W, y0 + sat * (i + 2.1), 0.6 * W, sat, t, boy=32, italik=True, aile="serif", renk=(40, 50, 120))
    c.kaydet(yol("E7_1_W1", "T20.png"))


if __name__ == "__main__":
    ads = sys.argv[1:] or [k for k in dict(globals()) if k.startswith("u")]
    for a in ads: globals()[a]()
