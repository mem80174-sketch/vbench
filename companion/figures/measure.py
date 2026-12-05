import numpy as np, json, math
from scipy import signal
from common import *
from sched import schedule
C=cands()
out={}
for n in TRACKS:
    sr,x=load(n); m=x.mean(1); N=len(m)
    r={}
    r['sr']=sr; r['channels']=x.shape[1]; r['duration_s']=N/sr
    r['peak_dBFS']=20*np.log10(np.abs(x).max())
    up=signal.resample_poly(x,4,1,axis=0); r['true_peak_dBFS_4x']=20*np.log10(np.abs(up).max())
    r['samples_ge_0.999_pct']=float((np.abs(x)>=0.999).mean()*100); r['samples_ge_1.0']=int((np.abs(x)>=1.0).sum())
    r['dc_offset']=float(m.mean()); r['rms_dBFS']=20*np.log10(np.sqrt(np.mean(m**2))); r['crest_dB']=r['peak_dBFS']-r['rms_dBFS']
    w=np.hanning(N); S=np.abs(np.fft.rfft(m*w))**2; f=np.fft.rfftfreq(N,1/sr); tot=S.sum()
    bands={'0-20':(0,20),'20-60':(20,60),'60-150':(60,150),'150-500':(150,500),'500-2000':(500,2000),'2000-8000':(2000,8000),'8000+':(8000,sr/2)}
    r['band_power_pct']={k:float(100*S[(f>=a)&(f<b)].sum()/tot) for k,(a,b) in bands.items()}
    r['below_150Hz_pct']=float(100*S[f<150].sum()/tot)
    # tonal lines
    Sd=10*np.log10(S/S.max()+1e-30); fmin=max(8,2.0/(N/sr))
    pk,_=signal.find_peaks(Sd,prominence=18,distance=max(3,int(1.5*N/sr)))
    pk=[p for p in pk if f[p]>=8]; top=sorted(pk,key=lambda i:-Sd[i])[:16]
    lines=[]
    for i in top:
        # parabolic refine
        a,b_,c=Sd[i-1],Sd[i],Sd[i+1]; d=0.5*(a-c)/(a-2*b_+c) if (a-2*b_+c)!=0 else 0
        fr=float(f[i]+d*(f[1]-f[0])); mt=None if n in ('PUBLIC-BAO-REWIND','PUBLIC-TRACK-MOON-SONG') else match(fr,C,0.003,allow_negarm=('FIBNEG' in n))
        lines.append(dict(f=fr,dB=float(Sd[i]),label=(mt[2] if mt else None),src=(mt[3] if mt else None),match_Hz=(mt[1] if mt else None),cents=(None if not mt else float(1200*math.log2(fr/mt[1])))))
    r['lines']=lines
    # envelope (roughness) spectrum of 20-300 Hz band
    sos=signal.butter(4,[20,300],'bp',fs=sr,output='sos'); y=signal.sosfiltfilt(sos,m)
    env=np.abs(signal.hilbert(y)); env=signal.decimate(env,10) ; sr_e=sr/10
    env=env-env.mean(); E=np.abs(np.fft.rfft(env*np.hanning(len(env)))); fe=np.fft.rfftfreq(len(env),1/sr_e)
    sel=(fe>=1)&(fe<=40); pe,_=signal.find_peaks(E[sel],prominence=E[sel].max()*0.12)
    r['envelope_mod_peaks_Hz']=[float(fe[sel][i]) for i in sorted(pe,key=lambda i:-E[sel][i])[:6]]
    r['envelope_mod_depth_5_30Hz_pct']=float(100*np.sqrt(np.sum(E[(fe>=5)&(fe<=30)]**2)/np.sum(E[(fe>=0.5)]**2)))  # share of modulation power
    r['mod_index_20_300']=float(np.std(np.abs(signal.hilbert(y)))/np.mean(np.abs(signal.hilbert(y))))
    # impulsive: HP>1k kurtosis & count of >6sigma samples
    sos2=signal.butter(6,1000,'hp',fs=sr,output='sos'); h=signal.sosfilt(sos2,m)
    r['hp1k_kurtosis']=float(((h-h.mean())**4).mean()/h.var()**2)
    r['hp1k_rms_dBFS']=float(20*np.log10(np.sqrt(np.mean(h**2))+1e-12))
    # spectral flatness 150-4000 of noise floor between lines: median of spectrum vs max
    sm=signal.medfilt(S[(f>=150)&(f<4000)],501); r['median_floor_dB_below_peak_150_4k']=float(10*np.log10(np.median(sm)/S.max()))
    out[n]=r
json.dump(out,open('measure.json','w'),indent=1)
for n,r in out.items():
    print(n[:30],'below150 %.1f%%'%r['below_150Hz_pct'],'dc %.1e'%r['dc_offset'],'modpk',[round(v,1) for v in r['envelope_mod_peaks_Hz'][:4]],'kurt %.1f'%r['hp1k_kurtosis'],'rms %.1f'%r['rms_dBFS'])
