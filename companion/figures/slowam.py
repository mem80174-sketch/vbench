import numpy as np, json
from scipy import signal
from common import *
m=json.load(open('measure.json')); out={}
for tr in TRACKS:
    sr,x=load(tr); y=x.mean(1) if x.ndim>1 else x
    dur=len(y)/sr
    e=np.abs(signal.hilbert(signal.sosfiltfilt(signal.butter(2,[20,2000],'bp',fs=sr,output='sos'),y))); e=signal.decimate(e,int(sr/100),zero_phase=True) if sr>=200 else e; fe=100.0
    e=e-e.mean(); n=len(e); N=1<<int(np.ceil(np.log2(n*8)))
    E=np.abs(np.fft.rfft(e*np.hanning(n),n=N))**2; fq=np.fft.rfftfreq(N,1/fe)
    lo=max(0.05,1.5/dur); s=(fq>=lo)&(fq<=1.0)
    if dur<=13 or s.sum()<3: 
        out[tr]=dict(dur=dur,note='shorter than 20 cycles at 0.05 Hz; reported only if >=1.5 cycles',peak_Hz=float(fq[s][np.argmax(E[s])]) if s.sum()>2 else None,depth_pct=None)
    pk=fq[s][np.argmax(E[s])] if s.sum()>2 else None
    # depth: amplitude of that modulation component relative to mean envelope (narrow band)
    ee=np.abs(signal.hilbert(signal.sosfiltfilt(signal.butter(2,[20,2000],'bp',fs=sr,output='sos'),y))); ee=signal.decimate(ee,int(sr/100),zero_phase=True)
    if pk:
        t=np.arange(len(ee))/fe; c=2*abs(np.sum((ee-ee.mean())*np.exp(-2j*np.pi*pk*t))/len(ee))/ee.mean()*100
    else: c=None
    # low steady lines <150 Hz and noise floor
    lows=[(round(l['f'],1),round(l['dB'],1)) for l in m[tr]['lines'] if l['f']<150][:3]
    out[tr]=dict(dur_s=round(dur,1),slowAM_peak_Hz=None if pk is None else round(float(pk),3),slowAM_depth_pct=None if c is None else round(float(c),1),low_lines=lows,floor_dB_below_peak=round(m[tr]['median_floor_dB_below_peak_150_4k'],1),flat=None)
    print(tr,out[tr])
json.dump(out,open('slowam.json','w'),indent=1)
