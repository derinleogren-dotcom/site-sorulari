from PIL import ImageFont
import json
o={}
ch=' ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZabcçdefgğhıijklmnoöprsştuüvyzqwx0123456789.,:;?!()-–—’‘“”•=/×÷+−₺'
for n,f in(('d','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),('h','caveat.ttf')):
    F=ImageFont.truetype(f,1000)
    if n=='h':
        try:F.set_variation_by_axes([700])
        except Exception as e:print(e)
    nd=F.getmask('\uffff').getbbox()
    print(n,[x for x in ch if x!=' ' and F.getmask(x).getbbox()==nd]);o[n]={x:F.getlength(x)/1000 for x in ch}
json.dump(o,open('w.json','w'));print(o['h'])
