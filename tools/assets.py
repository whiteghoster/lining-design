from PIL import Image, ImageChops
src=Image.open('/mnt/user-data/uploads/1b4f94d9-image.png').convert('RGB')
def alpha(im):
    r,g,b=im.split(); a=ImageChops.lighter(ImageChops.lighter(r,g),b)
    a=a.point(lambda v:0 if v<10 else v)
    px=list(im.getdata()); al=list(a.getdata())
    out=Image.new('RGBA',im.size)
    out.putdata([(0,0,0,0) if x==0 else (min(255,p[0]*255//x),min(255,p[1]*255//x),min(255,p[2]*255//x),x) for p,x in zip(px,al)])
    return out.crop(out.getbbox())
mark=alpha(src.crop((300,320,1010,725))); word=alpha(src.crop((190,735,1070,865)))
mark.save('site/assets/anveon-mark.png',optimize=True)
word.resize((word.width//2,word.height//2),Image.LANCZOS).save('site/assets/anveon-wordmark.png',optimize=True)
def canvas(w,h,mw,name):
    c=Image.new('RGB',(w,h),(0,0,0)); s=src.crop((190,320,1070,865)); s=s.resize((mw,int(mw*s.height/s.width)),Image.LANCZOS)
    c.paste(s,((w-mw)//2,(h-s.height)//2)); c.save('site/assets/'+name,optimize=True)
canvas(1200,630,760,'anveon-social-share.png')
f=Image.new('RGBA',(256,256),(21,21,21,255)); m=mark.copy(); m.thumbnail((224,224)); f.alpha_composite(m,((256-m.width)//2,(256-m.height)//2)); f.save('site/assets/anveon-favicon.png')
print(mark.size,word.size)
