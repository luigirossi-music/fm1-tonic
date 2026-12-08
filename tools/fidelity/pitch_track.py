import sys, numpy as np
sys.path.insert(0,'tools/fidelity')
from sweep_compare import read_wav, SR
def track(w, tmax=0.6):
    a=np.abs(w); idx=np.nonzero(a>3e-4)[0]
    if not len(idx): return None
    x=w[idx[0]:idx[0]+int(tmax*SR)]
    s=np.signbit(x).astype(int); z=np.nonzero(np.diff(s)!=0)[0]
    # linear-interp crossing times
    t=[]; 
    for i in z:
        y0,y1=x[i],x[i+1]; t.append((i+y0/(y0-y1))/SR)
    t=np.array(t); 
    if len(t)<3: return None
    f=0.5/np.diff(t); tm=(t[1:]+t[:-1])/2
    return tm,f
def show(fn, k, label, times=(0.0025,0.005,0.01,0.02,0.04,0.08,0.15,0.3,0.5)):
    w=read_wav(fn); W=6*SR
    out=[]
    r=track(w[k*W:(k+1)*W])
    if r is None: return label+' none'
    tm,f=r
    for T in times:
        j=np.argmin(abs(tm-T)); out.append('%6.0f'%f[j])
    return label+' '+' '.join(out)
if __name__=='__main__':
    n=sys.argv[1]
    print('times ms: 2.5 5 10 20 40 80 150 300 500')
    for k in range(8):
        print('drum',k+1)
        print(show('calib/mt/%s_40_A-H.wav'%n,k,' MT '))
        print(show('calib/ours/%s.wav'%n,k,' our'))
