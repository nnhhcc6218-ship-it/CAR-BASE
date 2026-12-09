import sys, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
S,U,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
W,H,FPS=1080,1920,30
BLK=f"{S}/fonts/nkr900.ttf"; BLD=f"{S}/fonts/nkr700.ttf"
GOLD=(255,210,31,255); WHITE=(255,255,255,255); RED=(230,30,30,255); INK=(6,6,6,255)
def load(f,c=1.05,b=1.0):
    im=Image.open(f"{U}/{f}").convert("RGB").resize((2000,1500),Image.LANCZOS)
    return ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(c)).enhance(b)
BEF=load("dbdd73ef-image.webp"); PRO=load("f0b145cf-image.webp",1.05,1.08); AFT=load("3aff386e-image.webp",1.06,1.08)
def F(p,s): return ImageFont.truetype(p,s)
def ease(t): return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
def crop(src,cx,cy,h,ow=W,oh=H):
    w=h*ow/oh; x=min(max(cx-w/2,0),2000-w); y=min(max(cy-h/2,0),1500-h)
    return src.crop((int(x),int(y),int(x+w),int(y+h))).resize((ow,oh),Image.BILINEAR)
CX,MAXW=455,790
def fit(d,s,font,stroke=0):
    while d.textlength(s,font=font)+2*stroke>MAXW and font.size>30: font=ImageFont.truetype(font.path,font.size-4)
    return font
def st(d,y,s,font,fill,stroke=10):
    font=fit(d,s,font,stroke); w=d.textlength(s,font=font); xx=CX-w/2
    d.text((xx+5,y+7),s,font=font,fill=(0,0,0,140),stroke_width=stroke,stroke_fill=(0,0,0,140))
    d.text((xx,y),s,font=font,fill=fill,stroke_width=stroke,stroke_fill=INK)
def box(d,y,s,font,bg,fg,pad=30,x=None):
    font=fit(d,s,font); w=d.textlength(s,font=font); xx=CX-w/2 if x is None else x; sz=font.size
    d.rounded_rectangle([xx-pad,y-6,xx+w+pad,y+sz+26],radius=18,fill=bg); d.text((xx,y-4),s,font=font,fill=fg)
def layer(): im=Image.new("RGBA",(W,H),(0,0,0,0)); return im,ImageDraw.Draw(im)
# split-screen background builder
def split_bg(t):
    ph=870; top=crop(BEF,1100,930,1500*0.85,W,ph); bot=crop(AFT,1000,700,1500*0.85,W,ph)
    im=Image.new("RGBA",(W,H),INK); im.paste(top,(0,176)); im.paste(bot,(0,176+ph+8))
    d=ImageDraw.Draw(im); d.rectangle([0,176+ph,W,176+ph+8],fill=GOLD); return im
# segments: dur, src or 'split', crop a, crop b, flash, punch
SEG=[dict(d=5.5,src=BEF,a=(422,750,1500),b=(820,750,1500)),
     dict(d=3.75,src=BEF,a=(950,880,1500),b=(1100,930,1050)),
     dict(d=3.75,src=BEF,a=(500,500,1100),b=(560,560,900)),
     dict(d=3.5,src=BEF,a=(1450,620,1100),b=(1600,650,850)),
     dict(d=4.0,src=PRO,a=(700,700,1500),b=(800,650,1150)),
     dict(d=3.5,src=AFT,a=(1000,750,1500),b=(1050,700,1250),flash=True,punch=1.14),
     dict(d=2.5,src='split'),
     dict(d=4.5,src=AFT,a=(1000,750,1500),b=(1000,750,1350),flash=True,dark=True)]
L=[[] for _ in SEG]
def add(i,t,draw):
    im,d=layer(); draw(d); L[i].append((im,t))
add(0,0.0,lambda d:box(d,250,"BEFORE",F(BLK,50),RED,WHITE))
add(0,0.0,lambda d:st(d,350,"신차 벤츠 E200",F(BLK,110),WHITE,12))
add(0,0.0,lambda d:st(d,500,"술 먹고 토했다",F(BLK,110),GOLD,12))
add(1,0.2,lambda d:st(d,1080,"시트 레일 밑까지",F(BLK,96),WHITE,11))
add(2,0.0,lambda d:st(d,1080,"매트 밑까지",F(BLK,96),WHITE,11))
add(2,0.4,lambda d:st(d,1220,"다 스며들었다",F(BLK,96),GOLD,11))
add(3,0.1,lambda d:st(d,1000,"물티슈로 닦으면?",F(BLD,84),WHITE,9))
add(3,1.0,lambda d:st(d,1130,"냄새, 얼룩",F(BLK,104),(255,70,70,255),12))
add(3,1.8,lambda d:st(d,1270,"그대로 남는다",F(BLK,104),WHITE,12))
add(4,0.0,lambda d:box(d,250,"PROCESS",F(BLK,54),GOLD,INK))
add(4,0.3,lambda d:st(d,1100,"레일 틈새까지",F(BLK,100),WHITE,12))
add(4,1.4,lambda d:st(d,1240,"세척하고 흡입",F(BLK,100),GOLD,12))
add(5,0.0,lambda d:box(d,250,"AFTER",F(BLK,64),GOLD,INK,pad=40))
add(5,0.3,lambda d:st(d,1150,"신차처럼 복구",F(BLK,110),WHITE,12))
def lbl(d):
    box(d,250,"BEFORE",F(BLK,50),RED,WHITE,pad=22,x=60); box(d,176+878+40,"AFTER",F(BLK,50),GOLD,INK,pad=22,x=60)
add(6,0.0,lbl)
def end(d):
    d.rectangle([0,176,W,H],fill=(6,6,6,190))
    box(d,260,"구토 오염 SOS",F(BLK,54),GOLD,INK)
    st(d,370,"실내 특수크리닝",F(BLK,100),WHITE,10)
    for i,s in enumerate(["레일 틈새 세척, 흡입","오염물 제거","냄새 원인까지 탈취"]): st(d,530+i*80,s,F(BLD,56),WHITE,6)
    d.rectangle([90,800,820,806],fill=GOLD)
    st(d,840,"브릴라 코리아",F(BLK,104),GOLD,10); st(d,970,"팀명지",F(BLK,130),WHITE,12)
    st(d,1140,"부산 강서구 명지동",F(BLD,56),WHITE,6)
    box(d,1260,"DM \"견적\" 보내주세요",F(BLK,58),GOLD,INK,pad=40)
add(7,0.0,end)
chrome,d=layer()
d.rectangle([0,0,W,170],fill=(6,6,6,200)); d.rectangle([0,170,W,176],fill=GOLD)
st(d,40,"BRILA KOREA 팀명지",F(BLK,68),WHITE,stroke=0)
starts=[0]
for s in SEG[:-1]: starts.append(starts[-1]+s['d'])
total=starts[-1]+SEG[-1]['d']
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
  "-c:v","libx264","-crf","19","-preset","medium","-pix_fmt","yuv420p",OUT],stdin=subprocess.PIPE)
def fade(l,a):
    if a>=1: return l
    l=l.copy(); l.putalpha(l.getchannel("A").point(lambda v:int(v*a))); return l
def frame(i,t):
    sg=SEG[i]
    if sg['src']=='split': bg=split_bg(t)
    else:
        u=ease(min(max(t/sg['d'],0),1)); a,b=sg['a'],sg['b']
        bg=crop(sg['src'],lerp(a[0],b[0],u),lerp(a[1],b[1],u),lerp(a[2],b[2],u)).convert("RGBA")
    pk=sg.get('punch',1.07); pd=0.35 if 'punch' in sg else 0.3
    if t<pd:
        s=pk-(pk-1)*ease(t/pd); w,h=int(W*s),int(H*s)
        bg=bg.resize((w,h),Image.BILINEAR).crop(((w-W)//2,(h-H)//2,(w-W)//2+W,(h-H)//2+H))
    for l,ap in L[i]:
        al=(t-ap)/0.25 if ap>0 else 1
        if al>0: bg.alpha_composite(fade(l,min(al,1)))
    if sg.get('flash') and t<0.15: bg=Image.blend(bg,Image.new("RGBA",bg.size,WHITE),1-t/0.15)
    return bg
XF=0.25
for n in range(int(total*FPS)):
    t=n/FPS; i=max(k for k in range(len(SEG)) if starts[k]<=t)
    fr=frame(i,t-starts[i])
    if i>0 and not SEG[i].get('flash') and t-starts[i]<XF:
        fr=Image.blend(frame(i-1,t-starts[i-1]),fr,(t-starts[i])/XF)
    if i==0 and t<0.3:
        dx=int(14*math.sin(t*90)); fr=fr.transform(fr.size,Image.AFFINE,(1,0,dx,0,1,0))
    fr.alpha_composite(chrome)
    p.stdin.write(fr.convert("RGB").tobytes())
p.stdin.close(); p.wait(); print("done",total)
