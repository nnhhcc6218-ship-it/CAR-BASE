import sys, subprocess, math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
S,U,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
W,H,FPS=1080,1920,30
BLK=f"{S}/fonts/nkr900.ttf"; BLD=f"{S}/fonts/nkr700.ttf"
GOLD=(255,210,31,255); WHITE=(255,255,255,255); INK=(6,6,6,255); CARDGOLD=(214,178,98,255)
random.seed(7)
def F(p,s): return ImageFont.truetype(p,s)
def ease(t): return t*t*(3-2*t)
CX,MAXW=540,960
def st(d,y,s,font,fill,stroke=10,cx=CX):
    while d.textlength(s,font=font)+2*stroke>MAXW: font=ImageFont.truetype(font.path,font.size-4)
    w=d.textlength(s,font=font); xx=cx-w/2
    d.text((xx+5,y+7),s,font=font,fill=(0,0,0,150),stroke_width=stroke,stroke_fill=(0,0,0,150))
    d.text((xx,y),s,font=font,fill=fill,stroke_width=stroke,stroke_fill=INK)
def fill916(im,cx=.5,cy=.5,hf=1.0):
    sw,sh=im.size; h=min(hf*sh,sw*H/W); w=h*W/H
    x=min(max(cx*sw-w/2,0),sw-w); y=min(max(cy*sh-h/2,0),sh-h)
    return im.crop((int(x),int(y),int(x+w),int(y+h))).resize((W,H),Image.LANCZOS)
# --- assets
card=Image.open(f"{U}/73294385-image.png").convert("RGB")
owner=Image.open(f"{U}/b2a12cca-image.jpg").convert("RGB")
# flyer = card with white border + binder clip + shadow
def make_flyer(wid):
    c=card.resize((wid,int(wid*card.height/card.width)),Image.LANCZOS)
    pad=14; fl=Image.new("RGBA",(c.width+2*pad,c.height+2*pad),(245,245,240,255)); fl.paste(c,(pad,pad))
    out=Image.new("RGBA",(fl.width+80,fl.height+150),(0,0,0,0))
    sh=Image.new("RGBA",out.size,(0,0,0,0)); ImageDraw.Draw(sh).rectangle([40+14,90+20,40+fl.width+14,90+fl.height+20],fill=(0,0,0,150))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    out.alpha_composite(fl,(40,90))
    d=ImageDraw.Draw(out); cxm=out.width//2
    d.rounded_rectangle([cxm-90,62,cxm+90,128],radius=10,fill=(20,20,20,255))       # clip body
    d.rectangle([cxm-90,100,cxm+90,108],fill=(60,60,60,255))
    d.arc([cxm-60,10,cxm-10,90],180,360,fill=(170,170,170,255),width=8)             # clip handles
    d.arc([cxm+10,10,cxm+60,90],180,360,fill=(170,170,170,255),width=8)
    return out
FLY=make_flyer(820)
# backgrounds: shop photos + clip frames
G='18bdf8c4 baf1f348 247c6f74 89338376 2aa2c3a7 36110504 93018c75 a51029c3 f2c721a9 ec60851c 11888a2f dbd31d27'.split()
B=['f0b145cf','3aff386e']
bgs=[]
for f in G+B:
    im=Image.open(f"{U}/{f}-image.webp").convert("RGB"); im=im.resize((im.width//2,im.height//2),Image.LANCZOS)
    for k in range(2 if f in ('93018c75','a51029c3','ec60851c','f2c721a9') else 1):
        bgs.append(fill916(im,random.uniform(.3,.7),.5,random.uniform(.8,1.0)))
def vf(d,i):
    fs=sorted(os.listdir(f"{S}/gv/{d}")); return Image.open(f"{S}/gv/{d}/"+fs[i]).convert("RGB")
for d,i in [('fa',10),('fa',45),('fa',80),('fb',30),('fb',100),('fb',160)]: bgs.append(vf(d,i))
random.shuffle(bgs)
NC=28; bgs=(bgs*2)[:NC]
rots=[random.uniform(-5,5) for _ in range(NC)]
# --- text layers
def layer(): im=Image.new("RGBA",(W,H),(0,0,0,0)); return im,ImageDraw.Draw(im)
hook,d=layer()
st(d,1040,"직원은 나 혼자,",F(BLK,104),WHITE,11)
st(d,1170,"광고비는 0원일 때",F(BLK,104),WHITE,11)
st(d,1300,"홍보하는 방법",F(BLK,120),GOLD,12)
endL,d=layer()
d.rectangle([0,0,W,H],fill=(10,10,12,255))
d.polygon([(0,900),(W,250),(W,520),(0,1170)],fill=(40,34,22,255))
st(d,330,"B R I L A   K O R E A",F(BLD,44),CARDGOLD,0)
st(d,420,"브릴라 코리아",F(BLK,130),WHITE,0); st(d,580,"팀명지",F(BLK,170),CARDGOLD,0)
st(d,800,"부산 강서구 명지 · 차량 외장관리 전문",F(BLD,48),(220,220,220,255),0)
d.rectangle([160,900,W-160,903],fill=CARDGOLD)
st(d,950,"RESERVATION",F(BLD,40),(180,180,180,255),0)
st(d,1010,"010.8543.1575",F(BLK,118),WHITE,0)
st(d,1180,"@brila_team_myeongji",F(BLD,56),CARDGOLD,0)
bx=F(BLK,60); s='DM "견적" 보내주세요'; w=d.textlength(s,font=bx)
d.rounded_rectangle([CX-w/2-44,1300,CX+w/2+44,1400],radius=20,fill=CARDGOLD); d.text((CX-w/2,1312),s,font=bx,fill=INK)
holdT,d=layer()
st(d,380,"광 내는 건 자신 있습니다",F(BLK,84),WHITE,10)
st(d,1380,"전화 한 통이면 됩니다",F(BLK,84),GOLD,10)
# --- timeline
T_HOOK,T_CUT,T_HOLD,T_END=2.5,0.25,2.5,3.0
total=T_HOOK+NC*T_CUT+T_HOLD+T_END
ownerbg=fill916(owner,.5,.42,1.0)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
  "-c:v","libx264","-crf","20","-preset","medium","-pix_fmt","yuv420p",OUT],stdin=subprocess.PIPE)
def zoom(im,s):
    w,h=int(W*s),int(H*s); return im.resize((w,h),Image.BILINEAR).crop(((w-W)//2,(h-H)//2,(w-W)//2+W,(h-H)//2+H))
holdcard=card.resize((1040,int(1040*card.height/card.width)),Image.LANCZOS)
for n in range(int(total*FPS)):
    t=n/FPS
    if t<T_HOOK:
        fr=zoom(ownerbg,1.0+0.06*t/T_HOOK).convert("RGBA"); fr.alpha_composite(hook)
    elif t<T_HOOK+NC*T_CUT:
        k=int((t-T_HOOK)/T_CUT); u=(t-T_HOOK-k*T_CUT)/T_CUT
        fr=zoom(bgs[k],1.06-0.04*u).convert("RGBA")
        fl=FLY.rotate(rots[k],resample=Image.BICUBIC,expand=True)
        fr.alpha_composite(fl,(W//2-fl.width//2,H//2-fl.height//2-60))

    elif t<T_HOOK+NC*T_CUT+T_HOLD:
        u=(t-T_HOOK-NC*T_CUT)/T_HOLD
        fr=Image.new("RGBA",(W,H),(10,10,12,255))
        c=holdcard.resize((int(holdcard.width*(1.0+0.04*u)),int(holdcard.height*(1.0+0.04*u))),Image.BILINEAR)
        fr.paste(c,(W//2-c.width//2,H//2-c.height//2-40)); fr.alpha_composite(holdT)
        if u<0.06: fr=Image.blend(fr,Image.new("RGBA",fr.size,WHITE),1-u/0.06)
    else:
        u=(t-T_HOOK-NC*T_CUT-T_HOLD)/T_END
        fr=zoom(endL.convert("RGB"),1.03-0.03*ease(min(u*2,1))).convert("RGBA")
    p.stdin.write(fr.convert("RGB").tobytes())
p.stdin.close(); p.wait(); print("done",total)
