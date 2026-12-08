#!/usr/bin/env python3
"""env_db.py NAME [ours.wav] - RMS envelope (10 ms frames) in dB at fixed times after the onset, Microtonic vs ours, per drum. run from the project folder"""
import sys, numpy as np
sys.path.insert(0,'tools/fidelity')
from sweep_compare import read_wav, SR
name=sys.argv[1]; ours=sys.argv[2] if len(sys.argv)>2 else 'calib/ours/%s.wav'%name
T=[0.005,0.02,0.05,0.1,0.2,0.3,0.5,0.7,1.0,1.5,2.0,3.0]
def env(w):
    o=np.nonzero(abs(w)>3e-4)[0][0]; x=w[o:]; h=int(0.01*SR)
    return [20*np.log10(np.sqrt((x[int(t*SR):int(t*SR)+h]**2).mean())+1e-9) for t in T]
mt=read_wav('calib/mt/%s__40__A-H.wav'%name); ou=read_wav(ours)
print('time s    '+' '.join('%6.3f'%t for t in T))
for k in range(8):
    print('d%d MT   '%(k+1)+' '.join('%6.1f'%v for v in env(mt[k*6*SR:(k+1)*6*SR])))
    print('d%d ours '%(k+1)+' '.join('%6.1f'%v for v in env(ou[k*6*SR:(k+1)*6*SR])))
