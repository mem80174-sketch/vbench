import numpy as np, json
from scipy import signal
from common import *
def feats(m,sr,win_s=2.0,hop_s=1.0):
    # speech band envelope
    sos=signal.butter(4,[300,3000],'bp',fs=sr,output='sos'); y=signal.sosfiltfilt(sos,m)
    env=np.abs(signal.hilbert(y)); env=signal.decimate(env,int(sr/200) if sr>=4000 else 1) ; fe=sr/int(sr/200)
    # frame formant analysis: 25 ms frames hop 10 ms
    fl=int(0.025*sr); hop=int(0.010*sr); nfft=2048
    w=np.hanning(fl); frames=[]; 
    gmax=np.max(np.abs(m))+1e-12
    ft=np.fft.rfftfreq(nfft,1/sr)
    band=(ft>=300)&(ft<=3000)
    res=[]
    for i in range(0,len(m)-fl,hop):
        fr=m[i:i+fl]*w; rms=np.sqrt(np.mean(m[i:i+fl]**2))
        S=np.log(np.abs(np.fft.rfft(fr,nfft))+1e-9); c=np.fft.irfft(S); lift=np.zeros_like(c); q=int(sr*0.003); lift[:q]=1; lift[-q+1:]=1  # keep quefrency < ~1 ms (smooth envelope, formant scale)
        env_s=np.real(np.fft.rfft(c*lift)); env_db=20*env_s/np.log(10)
        e=env_db[band]; pk,pr=signal.find_peaks(e,prominence=3.0); fpk=ft[band][pk]
        ok=False
        # voiced: autocorrelation peak in 70-300 Hz (periodicity >0.45)
        x0=m[i:i+int(0.04*sr)]-m[i:i+int(0.04*sr)].mean(); ac=np.correlate(x0,x0,'full')[len(x0)-1:]; ac=ac/(ac[0]+1e-30); lo,hi=int(sr/300),int(sr/70)
        voiced=len(ac)>hi and ac[lo:hi].max()>0.45
        if voiced and 2<=len(pk)<=4 and rms>10**(-40/20)*gmax*0.1:
            f1,f2=fpk[0],fpk[1]; ok=(f1>=300 and f1<=1000 and 1.2<=f2/f1<=3.5)
        res.append((i/sr,ok,rms))
    res=np.array(res); t=res[:,0]; ok=res[:,1]>0; rms=res[:,2]
    out=[]
    n=len(m)/sr; t0=0.0
    while t0+win_s<=n+1e-9:
        sel=(t>=t0)&(t<t0+win_s); active=sel&(rms>rms.max()*10**(-40/20))
        ff=ok[active].mean() if active.sum()>10 else 0.0
        # AM in window: syllable share
        a=(np.arange(len(env))/fe>=t0)&(np.arange(len(env))/fe<t0+win_s); e_=env[a]; e_=e_-e_.mean()
        if len(e_)<64: out.append((t0,0.0,0.0,ff,0.0)); t0+=hop_s; continue
        E=np.abs(np.fft.rfft(e_*np.hanning(len(e_)),n=4096))**2; fq=np.fft.rfftfreq(4096,1/fe)
        tot=E[(fq>=0.5)&(fq<=30)].sum()+1e-30; syl=E[(fq>=3)&(fq<=8)].sum(); share=syl/tot
        # peak prominence in 3-8 vs median modulation spectrum
        pkdb=10*np.log10(E[(fq>=3)&(fq<=8)].max()/(np.median(E[(fq>=0.5)&(fq<=30)])+1e-30))
        am=float(np.clip((share-0.22)/0.55,0,1)); score=ff*am
        out.append((t0,float(share),float(pkdb),float(ff),float(score))); t0+=hop_s
    return out
def synth_control(sr=22050,dur=8.0):
    # positive control: vowel-like source (120 Hz harmonic) through two formant resonators, syllable AM 4 Hz, vowel changes each 0.25 s
    t=np.arange(int(sr*dur))/sr; src=signal.sawtooth(2*np.pi*120*t); vow=[(700,1200),(300,2300),(500,1000),(350,800)]
    y=np.zeros_like(t); seg=int(0.25*sr)
    for k in range(0,len(t),seg):
        f1,f2=vow[(k//seg)%4]; s=src[k:k+seg]; z=np.zeros_like(s)
        for fc,bw in ((f1,90),(f2,110)):
            b,a=signal.iirpeak(fc/(sr/2),fc/bw); z+=signal.lfilter(b,a,s)
        y[k:k+seg]=z
    y*=0.5+0.5*np.sin(2*np.pi*4*t); return sr,y/np.abs(y).max()*0.7
res={}
for n in TRACKS+['CONTROL-synthetic-vowels','CONTROL-white-noise']:
    if n=='CONTROL-synthetic-vowels': sr,m=synth_control()
    elif n=='CONTROL-white-noise':
        sr=22050; m=np.random.default_rng(0).standard_normal(sr*8); m/=np.abs(m).max()*1.0
    else: sr,x=load(n); m=x.mean(1)
    o=feats(m,sr); sc=np.array([w[4] for w in o])
    res[n]=dict(windows=o,mean_score=float(sc.mean()),max_score=float(sc.max()),best_window_start_s=float(o[int(np.argmax(sc))][0]),mean_syl_share=float(np.mean([w[1] for w in o])),mean_formant_frac=float(np.mean([w[3] for w in o])),mean_AM_peak_dB=float(np.mean([w[2] for w in o])))
    print(f"{n[:34]:34s} mean {sc.mean():.3f} max {sc.max():.3f} @ {res[n]['best_window_start_s']:.0f}s | syl share {res[n]['mean_syl_share']:.2f}  formant-frac {res[n]['mean_formant_frac']:.2f}  AMpk {res[n]['mean_AM_peak_dB']:.1f} dB")
json.dump(res,open('speech.json','w'),indent=1)
