import numpy as np
from scipy.io import wavfile
from scipy import signal
from sched import schedule
sr,x=wavfile.read('wav/PUBLIC-COMPOSE-EQUATION.wav'); m=x.mean(1)
s=schedule()
def bandenv(f0,bw=150):
    sos=signal.butter(4,[f0-bw,f0+bw],'bp',fs=sr,output='sos'); y=signal.sosfiltfilt(sos,m); return np.abs(signal.hilbert(y))
def check(times,f0,bw=150,win=0.03):
    e=bandenv(f0,bw); base=np.median(e); r=[]
    for t in times:
        i=int(t*sr); seg=e[i:i+int(win*sr)]
        r.append(seg.max()/ (base+1e-12) if len(seg) else np.nan)
    # control: random times
    rng=np.random.default_rng(1); ct=rng.uniform(1,59,200); c=[e[int(t*sr):int(t*sr)+int(win*sr)].max()/(base+1e-12) for t in ct]
    return np.median(r),np.median(c),np.mean(np.array(r)>np.percentile(c,95))
print('perc2000',check([h['t'] for h in s['perc2000']],2000))
print('mist3500',check([h['t'] for h in s['mist3500']],3500))
for k,v in s['decay1200'].items(): print('decay',k,len(v),check(v,1200,100) if v else None)
