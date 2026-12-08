#!/usr/bin/env python3
"""band_spec.py NAME [drums] - average spectrum in 1/2-octave bands (first 250 ms of each hit), Microtonic vs ours, in dB.  run from the project folder"""
import sys, numpy as np
sys.path.insert(0,'tools/fidelity')
from sweep_compare import read_wav, SR
name=sys.argv[1]; ours=sys.argv[3] if len(sys.argv)>3 else 'calib/ours/%s.wav'%name
dr=[int(x)-1 for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2]!='all' else range(8)
ed=[40*2**(i/2) for i in range(0,19)]
def spec(w):
    o=np.nonzero(abs(w)>3e-4)[0][0]; x=w[o:o+int(0.25*SR)]; n=len(x)
    S=np.abs(np.fft.rfft(x*np.hanning(n)))**2; f=np.fft.rfftfreq(n,1/SR)
    return [10*np.log10(S[(f>=a)&(f<b)].mean()+1e-20) for a,b in zip(ed[:-1],ed[1:])]
import os
_f='calib/mt/%s_40_A-H.wav'%name
_f=_f if os.path.exists(_f) else 'calib/mt/%s__40__A-H.wav'%name
mt=read_wav(_f); ou=read_wav(ours)
print('band Hz:   '+' '.join('%5.0f'%a for a in ed[:-1]))
for k in dr:
    a=spec(mt[k*6*SR:(k+1)*6*SR]); b=spec(ou[k*6*SR:(k+1)*6*SR])
    print('d%d MT   '%(k+1)+' '.join('%5.0f'%v for v in a)); print('d%d ours '%(k+1)+' '.join('%5.0f'%v for v in b))
