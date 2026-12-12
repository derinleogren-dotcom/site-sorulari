# SVG'leri tek PNG'de önizle: python3 onizle.py çıktı.png a.svg b.svg ...
import sys,subprocess,os,html
out=sys.argv[1]; fs=sys.argv[2:]
h='<html><body style="margin:0;width:800px;background:#ddd">'+''.join(f'<div style="background:#fff;margin:6px;width:310px;display:inline-block;vertical-align:top"><div style="font:10px sans-serif">{os.path.basename(f)}</div><img src="file://{os.path.abspath(f)}" style="width:302px"></div>' for f in fs)+'</body></html>'
open('/tmp/onizle.html','w').write(h)
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--screenshot={out}','--window-size=800,1400','--force-device-scale-factor=1.5','file:///tmp/onizle.html'],capture_output=True)
print(out)
