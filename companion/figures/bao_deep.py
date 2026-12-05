import numpy as np, json
from scipy import signal
from common import *
sr,x=load('PUBLIC-BAO-REWIND'); m=x.mean(1) if x.ndim>1 else x
print(sr,len(m)/sr)
out={}
# 1) spectrogram peak tracking, 0.25 s windows
f,t,S=signal.spectrogram(m,sr,nperseg=16384,noverlap=16384-4410,mode='magnitude'); A=S
fs=lambda lo,hi:(f>=lo)&(f<=hi)
def top(tt,n=5,lo=60,hi=1000):
    i=np.argmin(abs(t-tt)); a=A[:,i].copy(); a[~fs(lo,hi)]=0; p,_=signal.find_peaks(a,height=a.max()*0.25); p=p[np.argsort(a[p])[::-1][:n]]; return [(round(f[j],1),round(20*np.log10(a[j]/A.max()),1)) for j in p]
for tt in [0.5,2,4,6,7.8,8.5,9.5,10.5,12,14,16,17.8,18.5,19.5,20.5,21.5]: print(tt,top(tt))
# 2) centroid track in 60-1000 Hz
cen=[(A[fs(60,1000),i]*f[fs(60,1000)]).sum()/A[fs(60,1000),i].sum() for i in range(len(t))]
for tt in [0.5,2,4,6,7.8,9,12,16,17.8]: print('centroid',tt,round(cen[np.argmin(abs(t-tt))],1))
# 3) segment envelope modulation spectra (20-300 Hz band env) and low-end content
segs={'rewind 0-8':(0,8),'hold 8-10':(8,10),'replay 10-18':(10,18),'scan 18-22':(18,22)}
res={}
for k,(a,b) in segs.items():
    y=m[int(a*sr):int(b*sr)]
    sos=signal.butter(4,[20,300],'bp',fs=sr,output='sos'); e=np.abs(signal.hilbert(signal.sosfiltfilt(sos,y))); e=e-e.mean()
    E=np.abs(np.fft.rfft(e*np.hanning(len(e))))**2; fq=np.fft.rfftfreq(len(e),1/sr); s=(fq>=1)&(fq<=60); p,_=signal.find_peaks(E[s],height=E[s].max()*0.2); pk=sorted([(round(fq[s][j],2),float(E[s][j])) for j in p],key=lambda z:-z[1])[:4]
    P=np.abs(np.fft.rfft(y*np.hanning(len(y))))**2; ff=np.fft.rfftfreq(len(y),1/sr); tot=P.sum()
    below=P[ff<150].sum()/tot*100; b60=P[(ff>=60)&(ff<150)].sum()/tot*100
    hp=signal.sosfiltfilt(signal.butter(4,1000,'hp',fs=sr,output='sos'),y); kurt=float(((hp-hp.mean())**4).mean()/hp.var()**2); rms=20*np.log10(np.sqrt((y**2).mean())); pkl=20*np.log10(abs(y).max())
    res[k]=dict(mod_peaks_Hz=[p_[0] for p_ in pk],below150_pct=round(below,1),p60_150_pct=round(b60,1),hp1k_kurtosis=round(kurt,1),rms_dBFS=round(rms,1),peak_dBFS=round(pkl,1)); print(k,res[k])
out['segments']=res
# 4) pulses in scan: onset times via HP>1k envelope peaks
hp=signal.sosfiltfilt(signal.butter(4,1000,'hp',fs=sr,output='sos'),m); e=np.abs(signal.hilbert(hp)); e=signal.savgol_filter(e,201,2); p,_=signal.find_peaks(e,height=e.max()*0.2,distance=int(0.15*sr)); print('HP1k bursts at',np.round(p/sr,2))
out['hp1k_bursts_s']=(p/sr).tolist()
# 5) close pairs among strongest lines (beats) over whole track
a=A.mean(1); sel=fs(40,700); pk,_=signal.find_peaks(a*sel,height=a[sel].max()*0.1); pk=pk[np.argsort(a[pk])[::-1][:14]]; L=sorted([(round(f[j],1),round(20*np.log10(a[j]/a.max()),1)) for j in pk]); print(L)
pairs=[(L[i][0],L[j][0],round(L[j][0]-L[i][0],1)) for i in range(len(L)) for j in range(i+1,len(L)) if 0<L[j][0]-L[i][0]<=20]; print('beat pairs',pairs)
out['lines']=L; out['beat_pairs']=pairs
json.dump(out,open('bao_deep.json','w'),indent=1)
