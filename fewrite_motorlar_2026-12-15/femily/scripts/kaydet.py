#!/usr/bin/env python3
"""kaydet.py <oyss parça adı ör. 10-5/p2> <codex run> <durum>: OYSS parçasının durumunu yazar ve codex koşusunu kayda ekler."""
import json,sys
ad,run,durum=sys.argv[1],sys.argv[2],sys.argv[3]
K=json.load(open('/home/user/femily/setler/devam/kayit.json'))
args=None
for k in K:
    if k['is']=='oyss' and k['ad']==ad:
        k['durum']=durum; args=[{x:y for x,y in k['args'][0].items() if x!='y'}]
if run!='-': K.append({'is':'oyss-codex','ad':ad,'run':run,'script':'/home/user/femily/femily-oyss-codex.js','args':args})
json.dump(K,open('/home/user/femily/setler/devam/kayit.json','w'),ensure_ascii=False,indent=1)
print('ok',ad,durum)
