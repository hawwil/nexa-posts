# Original synth track for the kinetic-type reel: 120 bpm, Am-F-C-G, a hit on every word/scene change
import numpy as np, wave
SR=44100; D=17.0; N=int(SR*D)
L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(1212)
def note(m): return 440*2**((m-69)/12)
def env(n,a,r):
    e=np.ones(n); A=min(n,int(a*SR)); Rr=min(n,int(r*SR))
    if A: e[:A]=np.linspace(0,1,A)
    if Rr: e[-Rr:]*=np.linspace(1,0,Rr)
    return e
def add(sig,start,gl=1,gr=1):
    s=int(start*SR)
    if s>=N or s<0: return
    e=min(N,s+len(sig)); L[s:e]+=sig[:e-s]*gl; R[s:e]+=sig[:e-s]*gr
B=0.5; BAR=2.0
prog=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]
HITS=[0,1.5,3.0,4.5,7.0,9.5,12.0,14.5]
# pads
for i in range(9):
    st=i*BAR; ch=prog[i%4]; n=int((BAR+.3)*SR); tt=np.arange(n)/SR
    for m in ch:
        f=note(m); w=sum(np.sin(2*np.pi*f*(1+d)*tt) for d in(-.005,0,.005))/3
        add(w*env(n,.2,.5)*0.05,st,1.1,.9)
def pluck(m,l=.3):
    f=note(m); n=int(l*SR); tt=np.arange(n)/SR
    return (np.sin(2*np.pi*f*tt)+.3*np.sin(2*np.pi*2*f*tt)+.15*np.sin(2*np.pi*3*f*tt))*np.exp(-tt*9)
# arpeggio 16ths
for j,b in enumerate(np.arange(0,14.4,B/2)):
    ch=prog[int(b//BAR)%4]; add(pluck(ch[j%3]+12)*0.07,b,1.2 if j%2 else .8,.8 if j%2 else 1.2)
# bass on 8ths
for j,b in enumerate(np.arange(0,14.4,B/2)):
    f=note(prog[int(b//BAR)%4][0]-24); n=int(.22*SR); tt=np.arange(n)/SR
    add(np.tanh(2*np.sin(2*np.pi*f*tt))*np.exp(-tt*8)*0.13,b)
def kick():
    n=int(.3*SR); tt=np.arange(n)/SR; f=50+110*np.exp(-tt*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*10)
for b in np.arange(0,14.4,B): add(kick()*0.5,b)
def hat():
    n=int(.04*SR); x=np.diff(np.r_[0,rng.standard_normal(n)]); return x*np.exp(-np.arange(n)/SR*90)
for b in np.arange(B/2,14.4,B): add(hat()*0.10,b,.7,1.3)
def clap():
    n=int(.16*SR); return rng.standard_normal(n)*np.exp(-np.arange(n)/SR*28)
for b in np.arange(B,14.4,2*B): add(clap()*0.10,b)
def whoosh(l):
    n=int(l*SR); x=rng.standard_normal(n); tt=np.linspace(0,1,n); y=np.zeros(n); a=0
    for i in range(n):
        c=.02+.4*tt[i]**2; a+=c*(x[i]-a); y[i]=a
    return y*tt**2
def hit():
    n=int(.9*SR); tt=np.arange(n)/SR
    return np.sin(2*np.pi*55*tt)*np.exp(-tt*5)+rng.standard_normal(n)*np.exp(-tt*18)*.25
for h in HITS[1:]:
    add(whoosh(.35)*0.25,h-.35); add(hit()*0.35,h)
# glitch on "wrong digit" moment
for k in range(6): add(pluck(84-k*3,.06)*0.12,10.3+k*.04)
# end chord
for m,dt in [(57,0),(60,.1),(64,.2),(69,.3),(72,.4)]: add(pluck(m,2.2)*0.08,14.6+dt)
mix=np.stack([L,R],1)
mix*=np.r_[np.ones(N-int(1.2*SR)),np.linspace(1,0,int(1.2*SR))][:,None]
mix/=np.abs(mix).max()/0.89
w=wave.open('music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix*32767).astype('<i2').tobytes()); w.close()
