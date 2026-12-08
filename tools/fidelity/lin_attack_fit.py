import sys, numpy as np
sys.path.insert(0,'tools/fidelity')
from sweep_compare import read_wav, SR
name='33_nenv_lin_atk'
mt=read_wav('calib/mt/%s__40__A-H.wav'%name); ou=read_wav('calib/ours/%s.wav'%name)
setv=[0.3,1,3,10,30,100,300,1000]
fr=0.002
def env(w):
    o=np.nonzero(abs(w)>3e-4)[0][0]; x=w[o:o+int(3*SR)]; h=int(fr*SR); n=len(x)//h
    return np.array([np.sqrt((x[i*h:(i+1)*h]**2).mean()) for i in range(n)])
def fit(e):
    t=(np.arange(len(e))+0.5)*fr
    # smooth 
    k=int(max(1,0.02/fr)); s=np.convolve(e,np.ones(k)/k,'same')
    pk=s.max(); ip=int(np.argmax(s))
    # descending line fit between 70% and 15% of peak after the peak
    idx=[i for i in range(ip,len(s)) if 0.15*pk<s[i]<0.7*pk]
    # restrict to first contiguous run
    run=[idx[0]]
    for i in idx[1:]:
        if i==run[-1]+1: run.append(i)
        else: break
    p=np.polyfit(t[run],e[run],1); tend=-p[1]/p[0]
    # slope per second relative: amplitude at peak
    return tend, t[ip], pk
for k in range(8):
    a=env(mt[k*6*SR:(k+1)*6*SR]); b=env(ou[k*6*SR:(k+1)*6*SR])
    ta,ia,pa=fit(a); tb,ib,pb=fit(b)
    print('atk set %6.1f ms | MT tend %.3f (peak at %.3f) -> atk~%.0f ms | ours tend %.3f (peak at %.3f) -> atk~%.0f ms'%(setv[k],ta,ia,(ta-1.0)*1000,tb,ib,(tb-1.0)*1000))
