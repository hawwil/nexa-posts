# Original synth track for the fake New-Year-gift reel (Jan 1, 2027): 97 bpm, Bb-Dm-Eb-F, gift-box sparkle + SMS ping in the hook, hit at 0, accents per card/ring, impacts at 3.0 and 9.0
import numpy as np, wave
SR=44100; D=11.0; N=int(SR*D)
L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(20270101)
def note(m): return 440*2**((m-69)/12)
def env(n,a,r):
    e=np.ones(n); A=min(n,int(a*SR)); Rr=min(n,int(r*SR))
    if A: e[:A]=np.linspace(0,1,A)
    if Rr: e[-Rr:]*=np.linspace(1,0,Rr)
    return e
def add(sig,start,gl=1,gr=1):
    s=int(start*SR)
    if s>=N: return
    e=min(N,s+len(sig)); L[s:e]+=sig[:e-s]*gl; R[s:e]+=sig[:e-s]*gr
B=60/97; BAR=4*B
prog=[[46,50,53],[50,53,57],[51,55,58],[53,57,60]]
for i in range(6):
    st=i*BAR; ch=prog[i%4]; n=int((BAR+.3)*SR); tt=np.arange(n)/SR
    for m in ch:
        f=note(m+12); w=sum(np.sin(2*np.pi*f*(1+d)*tt) for d in(-.004,0,.004))/3+.25*np.sin(2*np.pi*2*f*tt)
        add(w*env(n,.5,.7)*0.055,st,1.1,.9)
def pluck(m,l=.45):
    f=note(m); n=int(l*SR); tt=np.arange(n)/SR
    return (np.sin(2*np.pi*f*tt)+.35*np.sin(2*np.pi*3*f*tt))*np.exp(-tt*6)
mel=[70,74,77,74,72,70,74,69]
for j,b in enumerate(np.arange(0.05,2.95,B/2)): add(pluck(mel[j%8])*0.12,b,1.2 if j%2 else .8,.8 if j%2 else 1.2)
for j,b in enumerate(np.arange(3.0,8.95,B/2)):
    ch=prog[int(b//BAR)%4]; add(pluck(ch[(j*2)%3]+24,.3)*0.05,b)
for i in range(6):
    st=i*BAR
    if st+BAR<3.0: continue
    s0=max(st,3.0); e0=min(st+BAR,8.95)
    if e0-s0<.3: continue
    f=note(prog[i%4][0]-12); n=int((e0-s0)*SR); tt=np.arange(n)/SR
    add(np.tanh(2.2*np.sin(2*np.pi*f*tt))*env(n,.01,.25)*0.12,s0)
def kick():
    n=int(.35*SR); tt=np.arange(n)/SR; f=48+95*np.exp(-tt*28)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*9)
k=kick()
for b in np.arange(3.0,8.95,B): add(k*0.55,b)
def hat():
    n=int(.05*SR); x=np.diff(np.r_[0,rng.standard_normal(n)]); return x*np.exp(-np.arange(n)/SR*80)
for b in np.arange(3.3,8.95,B): add(hat()*0.11,b,.7,1.3)
for b in np.arange(5.0,8.95,B/2): add(hat()*0.05,b,1.3,.7)
def clap():
    n=int(.18*SR); return rng.standard_normal(n)*np.exp(-np.arange(n)/SR*25)
for b in np.arange(3.6,8.95,2*B): add(clap()*0.10,b)
def riser(l):
    n=int(l*SR); x=rng.standard_normal(n); tt=np.linspace(0,1,n); y=np.zeros(n); a=0
    for i in range(n):
        c=.02+.4*tt[i]**2; a+=c*(x[i]-a); y[i]=a
    return y*tt**2
add(riser(1.3)*0.35,1.7); add(riser(0.9)*0.3,8.1)
def impact():
    n=int(1.6*SR); tt=np.arange(n)/SR
    return np.sin(2*np.pi*45*tt)*np.exp(-tt*3)+rng.standard_normal(n)*np.exp(-tt*12)*.3
add(impact()*0.5,3.0); add(impact()*0.45,9.0)
for m,dt in [(65,0),(70,.12),(74,.24),(77,.36)]: add(pluck(m,1.6)*0.06,9.3+dt)
add(impact()*0.4,0.0)
for a in (3.2,3.55,3.95,4.4,4.9,5.4,6.6,7.1,7.6,8.0): add(pluck(86,.6)*0.08,a)
def drop(f0):
    n=int(.18*SR); tt=np.arange(n)/SR; f=f0*(1+2.5*tt/.18)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*22)
add(riser(0.5)*0.2,0.2,1.4,.6)
for j,b in enumerate((0.6,0.66,0.72,0.78,0.84)): add(pluck(94+j*2,.5)*0.07,b,1.3-j*.15,.7+j*.15)
for b in (0.35,0.5): add(drop(1800)*0.08,b)
mix=np.stack([L,R],1)
mix*=np.r_[np.ones(N-int(1.2*SR)),np.linspace(1,0,int(1.2*SR))][:,None]
mix/=np.abs(mix).max()/0.89
w=wave.open('music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix*32767).astype('<i2').tobytes()); w.close()
