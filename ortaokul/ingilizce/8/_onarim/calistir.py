"""Onarılan 8. sınıf görsellerini doğrudan üretir (üreticilerin tamamını yeniden çalıştırmadan).
python3 -I calistir.py [fonk ...]"""
import sys, os
BURA = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BURA)
import onar8 as O8
U = os.path.join(BURA, "..")
IS = [("E8.1.L1/OYSS", 8, "grafik_ret_8b"), ("E8.1.L1/Test", 3, "grafik_ret_8a"), ("E8.1.L1/Test", 39, "grafik_gec_8d"),
      ("E8.1.R1/Test", 1, "profil4"), ("E8.1.R2/Test", 8, "can_telefon"), ("E8.1.R2/Test", 10, "davetiyeler"),
      ("E8.1.SP1/Test", 3, "emre_doktor"), ("E8.1.SP1/Test", 4, "grafik_parti"), ("E8.1.W1/Test", 12, "gerekce4"),
      ("E8.3.R2/Test", 9, "nine_onluk"), ("E8.3.R2/Test", 16, "ekmek_taze_bayat"), ("E8.3.R2/Test", 17, "baba_bicak"),
      ("E8.3.SI1/Test", 17, "ali_hamur"), ("E8.3.SP1/Test", 3, "adim_misir"), ("E8.3.W1/OYSS", 1, "adim_menemen"),
      ("E8.3.W1/Test", 1, "adim_cay"), ("E8.4.W1/Test", 14, "adim_telefon"), ("E8.5.SI2/OYSS", 5, "elif_kardes")]
if __name__ == "__main__":
    sec = sys.argv[1:]
    for s, n, fn in IS:
        if sec and fn not in sec: continue
        getattr(O8, fn)(os.path.join(U, s, "gorseller"), n)
