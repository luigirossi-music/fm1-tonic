import sys, numpy as np
sys.path.insert(0,'tools/fidelity')
from sweep_compare import read_wav, SR
name=sys.argv[1]; drums=[int(x) for x in sys.argv[2].split(',')]; fr=float(sys.argv[3]); tmax=float(sys.argv[4]); mode=sys.argv[5] if len(sys.argv)>5 else 'lin'
ours=sys.argv[6] if len(sys.argv)>6 else 'calib/ours/%s.wav'%name
mt=read_wav('calib/mt/%s__40__A-H.wav'%name); ou=read_wav(ours)
def env(w):
    o=np.nonzero(abs(w)>3e-4)[0][0]; x=w[o:]; h=int(fr*SR); n=int(tmax/fr)
    r=[np.sqrt((x[i*h:(i+1)*h]**2).mean()) for i in range(n)]
    return np.array(r)
for k in drums:
    a=env(mt[(k-1)*6*SR:k*6*SR]); b=env(ou[(k-1)*6*SR:k*6*SR])
    pk=a.max()
    f=(lambda v:20*np.log10(v/pk+1e-9)) if mode=='db' else (lambda v:v/pk)
    print('drum',k,'MT peak',round(20*np.log10(pk),1),'ours peak',round(20*np.log10(b.max()),1))
    print(' MT  ',' '.join('%5.2f'%x if mode!='db' else '%5.1f'%x for x in f(a)))
    print(' ours',' '.join('%5.2f'%x if mode!='db' else '%5.1f'%x for x in f(b)))
