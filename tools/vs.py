# Yan yana karşılaştırma görseli: sol/sağ yarı + alt kartlar
import sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B="/usr/share/fonts/opentype/inter/Inter-Bold.otf"; S="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
W,H=1080,1920
def half(path, focus=0.5):
    im=Image.open(path).convert("RGB").resize((W,H))
    # 540 genişlikte kırp, odak yatay merkezde
    cx=int(W*focus); x0=max(0,min(W-540,cx-270))
    return im.crop((x0,0,x0+540,H))
def card(d, box, name, value, sub, hot):
    x0,y0,x1,y1=box
    d.rounded_rectangle(box, 36, fill=(255,255,255,255))
    cx=(x0+x1)//2
    f1=ImageFont.truetype(S,46); f2=ImageFont.truetype(B,74); f3=ImageFont.truetype(S,36)
    col=(210,100,63) if hot else (78,91,52)
    d.text((cx,y0+58),name,font=f1,fill=(30,30,30),anchor="mm")
    d.text((cx,y0+145),value,font=f2,fill=col,anchor="mm")
    d.text((cx,y0+222),"karbonhidrat",font=ImageFont.truetype(S,40),fill=col,anchor="mm")
    if sub: d.text((cx,y0+292),sub,font=f3,fill=(70,70,70),anchor="mm")
def make(a,b,out):
    L=half(a["img"],a.get("focus",.5)); R=half(b["img"],b.get("focus",.5))
    im=Image.new("RGB",(W,H)); im.paste(L,(0,0)); im.paste(R,(540,0))
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    d.rectangle((536,0,544,H),fill=(255,255,255,255))
    top=1370; hgt=350 if (a.get("sub") or b.get("sub")) else 280
    card(d,(30,top,510,top+hgt),a["name"],a["value"],a.get("sub"),a.get("hot"))
    card(d,(570,top,1050,top+hgt),b["name"],b["value"],b.get("sub"),b.get("hot"))
    im=Image.alpha_composite(im.convert("RGBA"),ov).convert("RGB"); im.save(out,quality=93)
if __name__=="__main__":
    for spec in json.load(open(sys.argv[1])): make(spec["a"],spec["b"],spec["out"])
