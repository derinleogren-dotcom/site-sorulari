"""istem/*.json dosyalarını tek listeye toplar: python3 istem_listesi.py çıktı.json KOD [KOD…]"""
import json, sys, os
H = os.path.dirname(os.path.abspath(__file__)); ek = open("/mnt/project-files/gemini_kuyruk/_relay/00_STIL_EKI_VEKTOR.txt").read().strip()
L = [x for k in sys.argv[2:] for x in json.load(open(f"{H}/istem/{k}.json"))]
json.dump({"aciklama": "Her kayıt bir PNG. Dosya adı 'ad' ile aynı olmalı. 'istem' sonuna 'stil' eklenir. Nesne sayısı istemdekiyle birebir tutmalı; tutmazsa yeniden üretilir.", "stil": ek, "gorseller": [{"ad": x["ad"], "istem": x["istem"]} for x in L]}, open(sys.argv[1], "w"), ensure_ascii=False, indent=1); print(len(L))
