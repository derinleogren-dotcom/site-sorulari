"""python3 bas.py TARİF.py ÇIKTI [KOD…]  → ÇIKTI/KOD.png"""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motor, harita, ortakc
T, D, S = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3:]
exec(compile(open(T, encoding="utf-8").read(), T, "exec"), {**vars(motor), **vars(harita), **vars(ortakc)})
os.makedirs(D, exist_ok=True); H = f"/tmp/_h{os.getpid()}"; os.makedirs(H); L = [k for k in motor.TUM if not S or any(x in k for x in S)]
for k in L: open(f"{H}/{k}.html", "w", encoding="utf-8").write(motor.sayfa(motor.CIZ[k]))
subprocess.run(["node", os.path.join(os.path.dirname(os.path.abspath(__file__)), "bas.js"), H, D], check=True)
subprocess.run(["rm", "-r", H]); print(len(L), "çizim")
