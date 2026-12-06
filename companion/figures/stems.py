import numpy as np, json
from scipy import signal
from common import *
from sched import schedule
S=schedule()
out={}
def stats(ts):
    ts=np.array(sorted(ts)); d=np.diff(ts)
    if len(d)<2: return dict(n=len(ts),intervals=d.tolist())
    return dict(n=len(ts),intervals=d.tolist(),mean_s=float(d.mean()),sd_s=float(d.std(ddof=1)),cv=float(d.std(ddof=1)/d.mean()),rate_Hz=float(1/d.mean()),min_s=float(d.min()),max_s=float(d.max()))
def env_band(m,sr,f0,bw):
    sos=signal.butter(4,[f0-bw,f0+bw],'bp',fs=sr,output='sos'); y=signal.sosfiltfilt(sos,m); e=np.abs(signal.hilbert(y)); return signal.savgol_filter(e,int(0.004*sr)|1,2)
def peaks(e,sr,thr_rel,dist_s):
    p,_=signal.find_peaks(e,height=e.max()*thr_rel,distance=int(dist_s*sr)); return p/sr
def noise_bed(m,sr):
    f,t,Sx=signal.stft(m,sr,nperseg=4096,noverlap=3072)[:3]; A=20*np.log10(np.abs(Sx)+1e-9); q=np.percentile(A,20,axis=1)
    top=A.max(); ok=np.where(q>top-85)[0]; 
    # band: smooth the 20th percentile with 50 bins
    qs=signal.medfilt(q,51); mx=qs.max(); band=f[qs>mx-12]
    return dict(p20_peak_dB_rel_max=float(mx-top),band_Hz=[float(band.min()),float(band.max())],p20_at_Hz=float(f[np.argmax(qs)]))
# MIST
sr,x=load('PUBLIC-STEM-MIST-12s'); m=x.mean(1); e=env_band(m,sr,3500,300); t=peaks(e,sr,0.35,0.3)
sched=[h['t'] for h in S['mist3500'] if h['t']<12]
out['MIST']=dict(detected=t.tolist(),detected_stats=stats(t),scheduled=sched,scheduled_stats=stats(sched),pitch_Hz=3500.0,kind='data-scaled clock: sea-level muon rate 1/cm2/min x 100 cm2 = 100/min = 1.6667 Hz (PDG value used as a rhythm, not a measurement)',noise=noise_bed(m,sr),noise_source='mist = 0.02 x brook noise: brown-noise (cumulative sum of white, seed 4471) through a 1-pole 200 Hz high-pass; droplet-scatter bed',kind_class='data-derived rate, production-generated clicks')
# BUBBLES
sr,x=load('PUBLIC-STEM-BUBBLES-12s'); m=x.mean(1)
ev=[]
for f,ts in S['bubbles'].items():
    for t_ in ts:
        if t_<12: ev.append((t_,float(f)))
ev.sort(); ts=[a for a,b in ev]
# verify by detection: energy rise in 40 ms after each scheduled onset in the note band vs before
ver=[]
for t_,f in ev:
    e=env_band(m,sr,f,max(6,f*0.04)); i=int(t_*sr); a=e[max(0,i-int(0.05*sr)):i].mean() if i>int(0.05*sr) else 0; b=e[i:i+int(0.05*sr)].mean(); ver.append(float(b/(a+1e-9)))
out['BUBBLES']=dict(scheduled=[dict(t=a,f_Hz=b,rise_ratio=r) for (a,b),r in zip(ev,ver)],scheduled_stats=stats(ts),pitches_Hz=sorted(set(b for a,b in ev)),
  kind='production: 8 note-pool pitches (55,89,144,220,233,377,528,610 Hz), 8 random onsets each over 60 s (numpy seed 4471), Minnaert radius R=3.26/f m; onset times are random numbers, not data',noise={'note':'no noise bed in this stem; a quiet 141 Hz cloud tone (mean of notes / 2) with 0.07 Hz swell'},kind_class='production (seeded random)')
# BIG-SMALL
sr,x=load('PUBLIC-STEM-BIG-SMALL-12s'); m=x.mean(1)
bs={}
for name,f0 in [('HI 21 cm',5418.418),('Cs-133',4383.388),('H-alpha vis',251.417),('H-beta vis',339.415)]:
    e=env_band(m,sr,f0,25 if f0>1000 else 6); d=np.diff(e); 
    # rising edges: where e jumps by >30% within 20 ms
    w=int(0.02*sr); r=(e[w:]-e[:-w])/(e[:-w]+1e-6); p,_=signal.find_peaks(r,height=0.25,distance=int(0.5*sr)); tt=(p+w/2)/sr
    bs[name]=dict(f_Hz=f0,detected=tt.tolist(),stats=stats(tt) if len(tt)>1 else None)
gate=[float(k) for k in range(1,12)]
out['BIG-SMALL']=dict(per_line=bs,scheduled_gate_attacks=gate,scheduled_stats=stats(gate),pitches_Hz=[5418.418,4383.388,251.417,339.415],kind='production clock: every voice is multiplied by the 1 s on/off gate (open 0.5 s of each 1.0 s, exponential tail after each closing edge, tau 0.5 s) so each line re-attacks once per second; pitches are data lines (HI 21 cm, Cs-133 transition, H-alpha, H-beta) mapped by exact octave/visible-octave rules',noise={'note':'no noise bed; four sine lines only'},kind_class='production clock on data pitches')
# ELEMENT-CHORD
sr,x=load('PUBLIC-STEM-ELEMENT-CHORD-12s'); m=x.mean(1)
f,t,Sx=signal.stft(m,sr,nperseg=2048,noverlap=1536)[:3]; fl=np.sum(np.abs(Sx),axis=0); 
out['ELEMENT-CHORD']=dict(detected=[],pings=0,note='steady sum of six sine lines (no gate, no envelope except 0.3 s fades); amplitude variation across the 12 s body: %.2f dB p-p'%(20*np.log10(fl[20:-20].max()/fl[20:-20].min())),pitches_Hz=[251.4,339.4,280.8,422.5,2246.0,406.6],noise={'note':'no noise bed (silence between lines about -81 dB)'},kind_class='steady chord, no pings')
# HARMONICA
sr,x=load('PUBLIC-STEM-HARMONICA-12s'); m=x.mean(1)
f,t,Sx=signal.stft(m,sr,nperseg=4096,noverlap=3072)[:3]; A=np.abs(Sx)
fl=np.sum(np.abs(np.diff(np.log1p(100*A),axis=1)).clip(0),axis=0); p,_=signal.find_peaks(fl,height=np.percentile(fl,99)*0.5,distance=int(1.0*sr/1024)); tt=t[1:][p]
out['HARMONICA']=dict(detected=tt.tolist(),detected_stats=stats(tt),scheduled=[2.0,4.0,6.0,8.0,10.0],scheduled_stats=stats([2.0,4.0,6.0,8.0,10.0]),kind='production: blow/draw alternation at 0.25 Hz (4 s period, 2 s per phase); changes of chord, not clicks; notes are just-intonation ratios on 93.12 Hz',pitches_Hz=[186.2,209.5,232.8,248.3,279.3,310.4,349.2,372.5,558.8,139.9],noise={'note':'no noise bed; harmonic tones only'},kind_class='production clock (breath-style alternation as a rhythm value only)')
json.dump(out,open('stems.json','w'),indent=1,default=float)
for k,v in out.items():
    print(k,{kk:(vv if not isinstance(vv,(list,dict)) or kk in ('detected_stats','scheduled_stats') else '...') for kk,vv in v.items() if kk in('detected_stats','scheduled_stats','noise','pings')})
