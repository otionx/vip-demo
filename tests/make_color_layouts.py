# coloured venture layouts: filled plots, coloured roads, park, numbers and sizes inside
from PIL import Image, ImageDraw, ImageFont
import json, random
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
def make(name,bg,fill,line,txt,road,lw=3,W=3000,H=2100,alt=None,jpgq=None,sep=None):
    random.seed(7); im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im); truth={}
    d.rectangle([40,40,W-40,H-40],outline=line,width=6)
    d.text((W/2,90),"GREEN VALLEY - LAYOUT PLAN",fill=txt if bg!=(255,255,255) else (20,20,20),font=F(54),anchor='mm')
    n=1; pw,ph=150,200
    for band in range(4):
        y0=190+band*460
        # road between bands
        d.rectangle([120,y0+2*ph+10,W-120,y0+2*ph+50],fill=road)
        d.text((W/2,y0+2*ph+30),"40' WIDE ROAD",fill=(255,255,255) if sum(road)<380 else (30,30,30),font=F(22),anchor='mm')
        for row in range(2):
            for c in range(17):
                x=150+c*(pw+ (sep or 0)); y=y0+row*(ph+(sep or 0))
                if band==1 and row==0 and 6<=c<=9:
                    if c==6:
                        d.rectangle([x,y,x+4*pw,y+ph],fill=(96,170,80),outline=line,width=lw); d.text((x+2*pw,y+ph/2),"PARK",fill=(255,255,255),font=F(40),anchor='mm')
                    continue
                f=fill if not alt else alt[(c+row+band)%len(alt)]
                d.rectangle([x,y,x+pw,y+ph],fill=f,outline=line if not sep else None,width=lw if not sep else 0)
                d.text((x+pw/2,y+ph/2-30),str(n),fill=txt,font=F(40),anchor='mm')
                d.text((x+pw/2,y+ph/2+35),random.choice(["200 SY","167 SY","233 SY","267 SY"]),fill=txt,font=F(22),anchor='mm')
                truth[n]=[x+pw/2,y+ph/2]; n+=1
    fn=name+('.jpg' if jpgq else '.png'); im.save(fn,quality=jpgq) if jpgq else im.save(fn); json.dump(truth,open(name+'.json','w')); print(fn,len(truth),'plots')
make('yellow',(255,255,255),(255,221,64),(20,20,20),(20,20,20),(90,90,90))                       # yellow plots, black lines
make('pastel',(250,247,235),None,(60,60,60),(30,30,30),(120,120,120),alt=[(255,224,130),(174,213,129),(244,143,177),(129,212,250)],jpgq=82)  # mixed pastel fills, jpeg
make('dark',(24,40,72),(33,150,243),(255,255,255),(255,255,255),(60,60,60))                      # blue plots, white lines and numbers on navy
make('noline',(245,245,245),None,(0,0,0),(20,20,20),(110,110,110),alt=[(255,213,79),(129,199,132)],sep=6)   # coloured blocks separated only by a light gap
make('green',(255,255,255),(76,175,80),(255,255,255),(255,255,255),(70,70,70),lw=4)              # green plots, white lines, white numbers
