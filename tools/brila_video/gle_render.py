import sys, subprocess, math, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
S,MODE,VARIANT,OUT=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]   # MODE v|h, VARIANT ig|yt
U="/root/.claude/uploads/09cb37da-d35b-5c5f-8575-b53208b4c83a"; IMG="/tmp/claude-0/-home-user-CAR-BASE/09cb37da-d35b-5c5f-8575-b53208b4c83a/images"
G=f"{S}/gle"; V=MODE=='v'
W,H=(1080,1920) if V else (1920,1080); FPS=30
BLK=f"{S}/fonts/nkr900.ttf"; BLD=f"{S}/fonts/nkr700.ttf"
GOLD=(255,210,31,255); WHITE=(255,255,255,255); RED=(230,30,30,255); INK=(6,6,6,255)
PH={1:'dd468335',2:'5fc507ce',3:'bf9c5396',4:'389b14d5',5:'345edfee',6:'1a90401b',7:'13186605',8:'e25856cd',9:'d3b2ff13',
    10:'8e98a3d4',11:'0257fae2',12:'c9d35355',13:'54190019',14:'12bf067b',15:'3fc6ab19',16:'cbe61e13',17:'e133f547',18:'1a7e30c8',19:'fb0d0197',20:'0fb21366'}
_c={}
def P(k):
    if k not in _c:
        if isinstance(k,str): im=Image.open(f"{IMG}/{k[1:]}.jpg").convert("RGB")
        else: im=Image.open(f"{U}/{PH[k]}-image.webp").convert("RGB")
        im=im.resize((2000,int(2000*im.height/im.width)),Image.LANCZOS)
        if k==20:  # hide plate
            box=(1700,1250,2000,1500); im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(30)),box[:2])
        _c[k]=ImageEnhance.Contrast(im).enhance(1.05)
    return _c[k]
def ease(t): return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
def crop(src,cx,cy,hf,ow=W,oh=H):
    sw,sh=src.size; h=min(hf*sh, sw*oh/ow); w=h*ow/oh
    x=min(max(cx*sw-w/2,0),sw-w); y=min(max(cy*sh-h/2,0),sh-h)
    return src.crop((int(x),int(y),int(x+w),int(y+h))).resize((ow,oh),Image.BILINEAR)
def frames(d): return sorted(os.listdir(f"{G}/{d}"))
FR={d:frames(d) for d in ('e1','e2','p3')}
def vf(d,i): fs=FR[d]; return Image.open(f"{G}/{d}/"+fs[min(i,len(fs)-1)]).convert("RGB")
def framed(im,z=1.0):   # fit whole frame with blurred fill
    bg=crop(im,.5,.5,1.0).filter(ImageFilter.GaussianBlur(40)); bg=ImageEnhance.Brightness(bg).enhance(0.5)
    if V: w=int(W*z); h=int(w*im.height/im.width)
    else: h=int(H*z); w=int(h*im.width/im.height)
    fg=im.resize((w,h),Image.LANCZOS); bg.paste(fg,((W-w)//2,(H-h)//2-(60 if V else 0))); return bg
F=lambda p,s: ImageFont.truetype(p,s)
CX,MAXW=(455,790) if V else (960,1700)
def fit(d,s,font,stroke=0,maxw=None):
    mw=maxw or MAXW
    while d.textlength(s,font=font)+2*stroke>mw and font.size>30: font=ImageFont.truetype(font.path,font.size-4)
    return font
def st(d,y,s,font,fill,stroke=10,x=None):
    font=fit(d,s,font,stroke); w=d.textlength(s,font=font); xx=CX-w/2 if x is None else x
    d.text((xx+5,y+7),s,font=font,fill=(0,0,0,150),stroke_width=stroke,stroke_fill=(0,0,0,150))
    d.text((xx,y),s,font=font,fill=fill,stroke_width=stroke,stroke_fill=INK)
def box(d,y,s,font,bg,fg,pad=30,x=None):
    font=fit(d,s,font); w=d.textlength(s,font=font); xx=CX-w/2 if x is None else x; sz=font.size
    d.rounded_rectangle([xx-pad,y-6,xx+w+pad,y+sz+26],radius=18,fill=bg); d.text((xx,y-4),s,font=font,fill=fg)
def layer(): im=Image.new("RGBA",(W,H),(0,0,0,0)); return im,ImageDraw.Draw(im)
CHIPC={'BEFORE':(RED,WHITE),'PROCESS':(GOLD,INK),'AFTER':(GOLD,INK)}
def caption(chip,l1,l2=None,c2=GOLD):
    im,d=layer()
    if V:
        if chip: box(d,250,chip,F(BLK,54),*CHIPC[chip])
        if l1: st(d,1080 if l2 else 1150,l1,F(BLK,100),WHITE,12)
        if l2: st(d,1220,l2,F(BLK,104),c2,12)
    else:
        grad=Image.new("L",(1,H)); [grad.putpixel((0,y),int(max(0,(y-620)/460)*200)) for y in range(H)]
        im.paste(Image.new("RGBA",(W,H),(0,0,0,255)),(0,0),grad.resize((W,H)))
        d=ImageDraw.Draw(im)
        if chip: box(d,70,chip,F(BLK,46),*CHIPC[chip],pad=26,x=110)
        y=850 if l2 else 920
        if l1: st(d,y,l1,F(BLK,84),WHITE,9,x=100)
        if l2: st(d,y+105,l2,F(BLK,88),c2,9,x=100)
    return im
# ---- story (vertical durations; landscape uses its own list)
VSEG=[('endo','e2',3.0,('BEFORE','에어컨 속','이 상태였습니다')),
      ('img','n1',2.0,('BEFORE','블로워 팬 축','녹까지 슬었다')),
      ('vid','p3',3.0,('PROCESS','글로브박스 아래','직접 분해')),
      ('img','n3',2.0,('PROCESS','세척 후','송풍 건조')),
      ('img','n2',3.0,(None,'세척수 색 변화','탁한 물 → 맑은 물')),
      ('endo','e1',2.5,('AFTER','에바 핀','다시 확인')),
      ('img',1,2.0,('BEFORE','매트 먼지',None)),
      ('img',4,1.5,('BEFORE','손 닿는 곳마다',None)),
      ('img',10,2.0,('BEFORE','본닛 안쪽까지',None)),
      ('img',14,2.0,('PROCESS','폼 세척',None)),
      ('img',9,1.5,('PROCESS','휠 브러시',None)),
      ('img',19,3.0,('AFTER','광 복원',None),'drop'),
      ('img',12,2.0,('AFTER','본닛 안쪽도',None)),
      ('img',16,2.0,('AFTER','엔진룸까지',None)),
      ('split',(10,12),2.5,None),
      ('img',20,2.5,(None,'외부 · 실내','엔진룸 · 에바')),
      ('end',None,4.5,None)]
HSEG=[('endo','e2',4.0,('BEFORE','벤츠 350d 쿠페, 에어컨 속','이 상태였습니다')),
      ('img','n1',3.0,('BEFORE','블로워 팬 축','녹까지 슬었습니다')),
      ('vid','p3',8.0,('PROCESS','글로브박스 아래 직접 분해',None)),
      ('img','n3',3.0,('PROCESS','세척 후 송풍 건조',None)),
      ('img','n2',4.0,(None,'세척수 색 변화','탁한 물에서 맑은 물까지')),
      ('endo','e1',3.5,('AFTER','에바 핀 다시 확인',None)),
      ('img',1,2.5,('BEFORE','실내 매트 먼지',None)),
      ('img',2,2.0,('BEFORE','운전석 발밑',None)),
      ('img',4,2.0,('BEFORE','터치패드 지문',None)),
      ('img',5,2.0,('BEFORE','송풍구 먼지',None)),
      ('img',3,2.0,('BEFORE','핸들',None)),
      ('img',10,2.5,('BEFORE','본닛 안쪽 오염',None)),
      ('img',11,2.0,('BEFORE','엔진룸 먼지',None)),
      ('img',13,2.5,('PROCESS','폼 세척',None)),
      ('img',14,2.0,('PROCESS','폼 세척',None)),
      ('img',9,2.0,('PROCESS','휠 브러시 세척',None)),
      ('img',19,3.5,('AFTER','광 복원',None),'drop'),
      ('img',17,2.5,('AFTER','광 복원',None)),
      ('img',12,2.5,('AFTER','본닛 안쪽도 깨끗하게',None)),
      ('img',16,2.5,('AFTER','엔진룸까지',None)),
      ('split',(10,12),3.0,None),
      ('img',20,3.5,(None,'외부 · 실내 · 엔진룸 · 에바','한 번에 끝냈습니다')),
      ('end',None,5.5,None)]
SEG=VSEG if V else HSEG
CROPV={'n1':(.5,.5),'n2':(.6,.6),'n3':(.5,.45),1:(.55,.6),4:(.45,.5),10:(.5,.4),14:(.5,.45),9:(.4,.5),19:(.5,.4),12:(.5,.45),16:(.5,.4),20:(.33,.5),
       2:(.4,.5),5:(.6,.6),3:(.5,.5),11:(.5,.4),13:(.5,.5),17:(.45,.4)}
def endcard():
    im,d=layer(); d.rectangle([0,0,W,H],fill=(10,10,12,235))
    if V:
        box(d,260,"벤츠 350d 쿠페",F(BLK,54),GOLD,INK)
        st(d,370,"외부 · 실내 · 엔진룸",F(BLK,84),WHITE,8); st(d,480,"에바크리닝",F(BLK,110),GOLD,10)
        d.rectangle([90,650,820,656],fill=GOLD)
        st(d,700,"브릴라 코리아",F(BLK,104),GOLD,10); st(d,830,"팀명지",F(BLK,130),WHITE,12)
        st(d,1000,"부산 강서구 명지동",F(BLD,56),WHITE,6)
        if VARIANT=='ig': box(d,1120,"DM \"견적\" 보내주세요",F(BLK,58),GOLD,INK,pad=40); st(d,1250,"@brila_team_myeongji",F(BLD,50),(230,230,230,255),0)
        else: st(d,1110,"예약 010.8543.1575",F(BLK,74),WHITE,8); box(d,1240,"구독하고 다음 작업 보기",F(BLK,54),GOLD,INK,pad=40)
    else:
        st(d,170,"벤츠 350d 쿠페  |  외부 · 실내 · 엔진룸 · 에바크리닝",F(BLD,54),WHITE,0)
        d.rectangle([460,280,1460,285],fill=GOLD)
        st(d,330,"브릴라 코리아 팀명지",F(BLK,130),GOLD,0)
        st(d,520,"부산 강서구 명지동 · 차량 외장관리 전문",F(BLD,56),(220,220,220,255),0)
        st(d,640,"예약 010.8543.1575",F(BLK,96),WHITE,0)
        box(d,800,"구독 · 좋아요 · 견적은 전화나 인스타 DM",F(BLK,50),GOLD,INK,pad=40)
    return im
CAP=[caption(*s[3]) if s[3] else None for s in SEG]
def lbls():
    im,d=layer()
    if V: box(d,250,"BEFORE",F(BLK,50),RED,WHITE,pad=22,x=60); box(d,176+878+40,"AFTER",F(BLK,50),GOLD,INK,pad=22,x=60)
    else: box(d,70,"BEFORE",F(BLK,46),RED,WHITE,pad=22,x=80); box(d,70,"AFTER",F(BLK,46),GOLD,INK,pad=22,x=W//2+80)
    return im
LBL=lbls(); END=endcard()
chrome,d=layer()
if V:
    d.rectangle([0,0,W,170],fill=(6,6,6,200)); d.rectangle([0,170,W,176],fill=GOLD); st(d,40,"BRILA KOREA 팀명지",F(BLK,68),WHITE,0)
else:
    t="BRILA KOREA 팀명지"; f=F(BLK,40); w=d.textlength(t,font=f); d.rounded_rectangle([W-w-110,52,W-60,118],radius=14,fill=(6,6,6,190)); d.text((W-w-85,60),t,font=f,fill=WHITE)
def base(sg,t):
    kind,src,dur=sg[0],sg[1],sg[2]; u=ease(min(max(t/dur,0),1))
    if kind=='endo': return framed(vf(src,int(t*FPS)),1.0+0.05*u)
    if kind=='vid':
        im=vf(src,int(t*FPS)); return crop(im,.5,.5,1.0) if V else im.resize((W,H))
    if kind=='split':
        a,b=src; bg=Image.new("RGB",(W,H),(6,6,6))
        if V:
            ph=870; bg.paste(crop(P(a),.5,.28,.8,W,ph),(0,176)); bg.paste(crop(P(b),.5,.28,.8,W,ph),(0,176+ph+8)); ImageDraw.Draw(bg).rectangle([0,176+ph,W,176+ph+8],fill=GOLD[:3])
        else:
            bg.paste(crop(P(a),.5,.3,.9,W//2-4,H),(0,0)); bg.paste(crop(P(b),.5,.3,.9,W//2-4,H),(W//2+4,0)); ImageDraw.Draw(bg).rectangle([W//2-4,0,W//2+4,H],fill=GOLD[:3])
        return bg
    if kind=='end': return crop(P(19),.5,.45,1.0-0.05*u)
    cx,cy=CROPV.get(src,(.5,.5))
    return crop(P(src),cx+0.03*u,cy,1.0-0.15*u)
starts=[0]
for s in SEG[:-1]: starts.append(starts[-1]+s[2])
total=starts[-1]+SEG[-1][2]
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
  "-c:v","libx264","-crf","20","-preset","medium","-pix_fmt","yuv420p",OUT],stdin=subprocess.PIPE)
def frame(i,t):
    sg=SEG[i]; bg=base(sg,t).convert("RGBA"); drop=len(sg)>4
    pk=1.14 if drop else 1.06; pd=0.35 if drop else 0.25
    if t<pd:
        s=pk-(pk-1)*ease(t/pd); w,h=int(W*s),int(H*s)
        bg=bg.resize((w,h),Image.BILINEAR).crop(((w-W)//2,(h-H)//2,(w-W)//2+W,(h-H)//2+H))
    if sg[0]=='split': bg.alpha_composite(LBL)
    if sg[0]=='end': bg.alpha_composite(END if t>0.15 else Image.blend(Image.new("RGBA",(W,H),(0,0,0,0)),END,t/0.15))
    if CAP[i] is not None: bg.alpha_composite(CAP[i])
    if (drop or sg[0]=='end') and t<0.15: bg=Image.blend(bg,Image.new("RGBA",bg.size,WHITE),1-t/0.15)
    return bg
for n in range(int(total*FPS)):
    t=n/FPS; i=max(k for k in range(len(SEG)) if starts[k]<=t)
    fr=frame(i,t-starts[i])
    if i>0 and len(SEG[i])<5 and SEG[i][0]!='end' and t-starts[i]<0.2:
        fr=Image.blend(frame(i-1,t-starts[i-1]),fr,(t-starts[i])/0.2)
    if i==0 and t<0.3:
        dx=int(14*math.sin(t*90)); fr=fr.transform(fr.size,Image.AFFINE,(1,0,dx,0,1,0))
    fr.alpha_composite(chrome)
    p.stdin.write(fr.convert("RGB").tobytes())
p.stdin.close(); p.wait(); print("done",MODE,VARIANT,total,[round(x,1) for x in starts if True][-6:])
