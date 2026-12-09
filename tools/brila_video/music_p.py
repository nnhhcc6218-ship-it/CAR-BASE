import numpy as np, sys
from scipy.io import wavfile
from scipy.signal import butter, lfilter
SR=44100; T=float(sys.argv[2]); DROP=float(sys.argv[3]); END=float(sys.argv[4]); N=int(SR*T); out=np.zeros((N,2))
BPM=120; B=60/BPM
rng=np.random.default_rng(7)
def add(sig,t,g=1.0,pan=0.0):
    i=int(t*SR); n=min(len(sig),N-i)
    if n<=0: return
    out[i:i+n,0]+=sig[:n]*g*(1-pan); out[i:i+n,1]+=sig[:n]*g*(1+pan)
def env(n,a,r):
    e=np.ones(n); a=int(a*SR); r=int(r*SR)
    e[:a]=np.linspace(0,1,a) if a>0 else 1; e[-r:]*=np.linspace(1,0,r); return e
def kick():
    t=np.arange(int(0.35*SR))/SR; f=50+90*np.exp(-t*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def hat():
    n=int(0.06*SR); x=rng.standard_normal(n); b,a=butter(2,7000/(SR/2),'high'); return lfilter(b,a,x)*np.exp(-np.arange(n)/SR*60)*0.35
def clap():
    n=int(0.2*SR); x=rng.standard_normal(n); b,a=butter(2,[900/(SR/2),3000/(SR/2)],'band'); return lfilter(b,a,x)*np.exp(-np.arange(n)/SR*22)*0.6
def note(f,d,kind='saw',g=1):
    t=np.arange(int(d*SR))/SR
    if kind=='saw': s=sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,8))
    else: s=np.sin(2*np.pi*f*t)
    return s*env(len(t),0.02,min(0.2,d/2))*g
def midi(m): return 440*2**((m-69)/12)
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
bass=[45,41,36,43]
K,H,C=kick(),hat(),clap()
bar=4*B
# pad + bass whole track; drums by section
nb=int(T/bar)+1
for i in range(nb):
    t0=i*bar; ch=chords[i%4]
    pad=sum(note(midi(m),bar,'saw',0.05) for m in ch)
    b,a=butter(2,1800/(SR/2)); add(lfilter(b,a,pad),t0,0.9)
    for k in range(8):
        add(note(midi(bass[i%4]),B/2*0.9,'sine',0.35),t0+k*B/2)
for k in range(int(T/B)):
    t=k*B
    if t<3 or DROP-4<=t<DROP: g=0.6
    elif t<DROP: g=1.0
    else: g=1.1
    if t<17 or t>=17:
        add(K,t,0.9*g)
        if k%2==1: add(C,t,0.5*g)
    for h in (0,0.5): 
        if t>=5.5: add(H,t+h*B,0.6*g,pan=0.3)
# riser 15-17
n=int(2*SR); x=rng.standard_normal(n)*np.linspace(0,0.5,n); add(x,DROP-2.0,0.5)
# impact at 17
t=np.arange(int(1.5*SR))/SR; imp=np.sin(2*np.pi*45*t)*np.exp(-t*3)+rng.standard_normal(len(t))*np.exp(-t*10)*0.3
add(imp,DROP,1.0); add(imp,END,0.8)
# fade out
fo=int(1.2*SR); out[-fo:]*=np.linspace(1,0,fo)[:,None]
out/=np.abs(out).max()*1.05
wavfile.write(sys.argv[1],SR,(out*32767).astype(np.int16))
