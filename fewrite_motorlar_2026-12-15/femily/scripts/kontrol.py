#!/usr/bin/env python3
"""Akış kaydı: her işin son koşusunu journal'dan okur; yarıda kalan (başlayıp sonucu olmayan ajanı olan) ya da hiç bitmemiş koşuları listeler.
Kullanım: python3 kontrol.py [--json]"""
import json, sys, os
W = '/root/.claude/projects/-home-user/2300cc99-d5a4-5201-961d-d14c1e0fbaa2/subagents/workflows/'
K = json.load(open('/home/user/femily/setler/devam/kayit.json'))
out = []
for k in K:
    son = {}; rs = set()
    p = W + k['run'] + '/journal.jsonl'
    if os.path.exists(p):
        for l in open(p):
            try: j = json.loads(l)
            except Exception: continue
            t = j.get('type')
            if t == 'started': son[j.get('label')] = j['agentId']
            elif t == 'result': rs.add(j['agentId'])
    yarim = [lab for lab, aid in son.items() if aid not in rs]
    out.append({'is': k['is'], 'ad': k['ad'], 'run': k['run'], 'baslayan': len(son), 'biten': len(son) - len(yarim), 'yarim': len(yarim), 'yarim_etiket': yarim})
if '--json' in sys.argv: print(json.dumps(out, ensure_ascii=False))
else:
    for o in out: print(f"{o['is']:7} {o['ad']:40} {o['run']}  {o['biten']}/{o['baslayan']}  yarım:{o['yarim']}")
