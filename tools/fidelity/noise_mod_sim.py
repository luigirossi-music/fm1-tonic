import sys, numpy as np
sys.path.insert(0,'tools/fidelity'); sys.path.insert(0,'tools/fidelity')
from pitch_track import track
SR=44100
def osc(m, amt=24.0, f0=200.0, dcy=0.8):
    n=len(m); t=np.arange(n)/SR
    ph=np.cumsum(f0/SR*2**(m*amt/12)); ph=np.concatenate([[0],ph[:-1]])
    return np.sin(2*np.pi*ph)*10**(-60/20*t/dcy)*0.3
def stats(w):
    r=track(w,0.5)
    tm,f=r; g=np.arange(0.002,0.45,0.001)
    st=12*np.log2(np.interp(g,tm,f)/200.0)
    d=np.abs(np.diff(st)).mean()*1000
    x=st-st.mean(); ac=np.correlate(x,x,'full')[len(x)-1:]; ac/=ac[0]
    lag=np.argmax(ac<0.5) if (ac<0.5).any() else len(ac)
    return st.std(), np.abs(st).max(), d, lag
def onepole(n,fc,rng,order=1,gain='inv'):
    a=1-np.exp(-2*np.pi*fc/SR); x=rng.uniform(-1,1,n)
    for _ in range(order):
        y=np.empty(n); s=0.0
        for i in range(n): s=s*(1-a)+x[i]*a; y[i]=s
        x=y
    return x,a
def sh_interp(n,fc,rng,kind):
    P=SR/fc; k=int(n/P)+3; v=rng.uniform(-1,1,k); t=np.arange(n)/P; i=t.astype(int); fr=t-i
    if kind=='lin': return v[i]*(1-fr)+v[i+1]*fr
    if kind=='cos': w=(1-np.cos(np.pi*fr))/2; return v[i]*(1-w)+v[i+1]*w
    if kind=='cub':
        p0,p1,p2,p3=v[np.maximum(i-1,0)],v[i],v[i+1],v[i+2]
        return p1+0.5*fr*(p2-p0+fr*(2*p0-5*p1+4*p2-p3+fr*(3*(p1-p2)+p3-p0)))
rates=[10,30,100,300]
MT={10:(9.12,20.9,508,18),30:(8.0,21.0,1109,8),100:(9.48,31.1,2700,4),300:(7.87,40.4,3572,2)}
n=int(0.6*SR)
for name in ['onepole1','onepole2','lin','cos','cub']:
    print('==',name)
    for fc in rates:
        res=[]
        for seed in range(12):
            rng=np.random.default_rng(seed)
            if name.startswith('onepole'):
                o=int(name[-1]); m,a=onepole(n,fc,rng,o)
                if o==1: m=m/np.sqrt(a)
                else: m=m/np.sqrt(a)*1.0
            else: m=sh_interp(n,fc,rng,name)
            res.append(stats(osc(m)))
        r=np.array(res); print('rate %4d  sim std %.2f max %.1f rough %.0f lag %.1f   | MT %s'%(fc,*r.mean(0),MT[fc]))
