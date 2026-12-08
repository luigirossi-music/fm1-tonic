import sys, numpy as np
sys.path.insert(0,'tools/fidelity'); sys.path.insert(0,'tools/fidelity')
from pitch_track import track
from sweep_compare import read_wav, SR
def stats(w):
    r=track(w,0.5)
    if r is None: return None
    tm,f=r
    g=np.arange(0.002,0.45,0.001)
    st=12*np.log2(np.interp(g,tm,f)/200.0)
    d=np.abs(np.diff(st)).mean()*1000/1  # st per second
    # decorrelation: lag where autocorr of (st-mean) < 0.5
    x=st-st.mean(); ac=np.correlate(x,x,'full')[len(x)-1:]; ac=ac/ac[0]
    lag=np.argmax(ac<0.5) if (ac<0.5).any() else len(ac)
    return st.mean(), st.std(), np.abs(st).max(), d, lag
n=sys.argv[1]
print('drum   MT: mean std maxabs |dst|/s lag50ms     OURS: same')
for k in range(8):
    a=stats(read_wav('calib/mt/%s_40_A-H.wav'%n)[k*6*SR:(k+1)*6*SR]); b=stats(read_wav('calib/ours/%s.wav'%n)[k*6*SR:(k+1)*6*SR])
    print(k+1,' '.join('%7.2f'%v for v in a),' | ',' '.join('%7.2f'%v for v in b))
