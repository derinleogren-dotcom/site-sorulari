import sys;from PIL import Image
W=640;H=440;f=sys.argv[2:];o=Image.new('RGB',((W+10)*3,(H+10)*((len(f)+2)//3)),'#888')
for n,p in enumerate(f):
    k,a=p.split(':');i=Image.open(f'/tmp/w/ciz/{k}/{k}_{a}_y.png').convert('RGB');s=min(W/i.width,H/i.height);o.paste(i.resize((int(i.width*s),int(i.height*s)),3),(n%3*(W+10),n//3*(H+10)))
o.save(sys.argv[1])
