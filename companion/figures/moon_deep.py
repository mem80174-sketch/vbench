import numpy as np, obspy, json
from scipy.signal import butter, sosfiltfilt
from scipy.io import wavfile
D='/workspace/legal/09-new-ideas/full-run-t4255u/step4/crystal-hyperlink-t4460u/PUBLIC-SONG/digital-twins/data-apollo/'
st=obspy.read(D+'xa.s12.00.mhz.1969.324.0.mseed')[0]; fs=st.stats.sampling_rate; t0=st.stats.starttime; x=st.data.astype(float); tt=np.arange(len(x))/fs
imp=obspy.UTCDateTime(1969,11,20,22,17,17.7)-t0
xs=x-np.median(x); sos=butter(4,0.2/(fs/2),'high',output='sos'); xh=sosfiltfilt(sos,xs)
K=270.0; a,b=imp-900,imp+4500; m=(tt>=a)&(tt<b); seg=xh[m]; raw=x[m]; tm=(tt[m]-tt[m][0])/K; sr=22050; ta=np.arange(0,tm[-1],1/sr); y=np.interp(ta,tm,seg); y=y/np.max(np.abs(y))*0.8
out=dict(real_fs_Hz=float(fs),window_real_s=float(b-a),n_real_samples=int(m.sum()),audio_s=float(len(y)/sr),effective_real_rate_in_audio_Hz=float(fs*K),upsample_factor=float(sr/(fs*K)),
 real_nyquist_in_audio_Hz=float(fs*K/2),n_raw_at_rail=int(((raw>=1023)|(raw<=0)).sum()),pct_raw_at_rail=float(100*((raw>=1023)|(raw<=0)).mean()),raw_min=float(raw.min()),raw_max=float(raw.max()),
 median_count=float(np.median(x)),n_distinct_raw_levels=int(len(np.unique(raw))),
 largest_abs_hp_count=float(np.max(np.abs(seg))),rms_hp_count=float(np.sqrt(np.mean(seg**2))),crest_factor_dB=float(20*np.log10(np.max(np.abs(seg))/np.sqrt(np.mean(seg**2)))),
 impact_in_track_s=float((imp-a)/K),peak_time_in_track_s=float(ta[np.argmax(np.abs(y))]),
 coda_peak_after_impact_real_s=360.0)
Y=np.abs(np.fft.rfft(y*np.hanning(len(y))))**2; f=np.fft.rfftfreq(len(y),1/sr)
for lo,hi in [(0,54),(54,894),(894,1788.75),(1788.75,3000),(3000,11025)]: out[f'gen_wav_power_pct_{lo}-{hi}']=float(100*Y[(f>=lo)&(f<hi)].sum()/Y.sum())
# image peaks
from scipy.signal import find_peaks
Yd=10*np.log10(Y/Y.max()+1e-30); pk,_=find_peaks(Yd[(f>894)&(f<6000)],prominence=15); fh=f[(f>894)&(f<6000)]
out['peaks_above_894Hz']=[(float(fh[i]),float(Yd[(f>894)&(f<6000)][i])) for i in sorted(pk,key=lambda i:-Yd[(f>894)&(f<6000)][i])[:8]]
# compare with mp3 decode
import subprocess
dec=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/workspace/vbench-repo/companion/music/PUBLIC-TRACK-MOON-SONG.mp3','-f','f32le','-ac','1','-'],capture_output=True).stdout,dtype='<f4').astype(float)
n=min(len(dec),len(y)); 
from scipy.signal import correlate
c=correlate(dec[:n],y[:n],'full',method='fft'); lag=int(np.argmax(c)-(n-1)); 
if lag>=0: A_,B_=dec[lag:n],y[:n-lag]
else: A_,B_=dec[:n+lag],y[-lag:n]
k=min(len(A_),len(B_)); out['mp3_vs_regenerated_corr']=float(np.corrcoef(A_[:k],B_[:k])[0,1]); out['mp3_lag_samples']=lag
D2=np.abs(np.fft.rfft(dec*np.hanning(len(dec))))**2; f2=np.fft.rfftfreq(len(dec),1/sr)
for lo,hi in [(0,54),(54,894),(894,3000),(3000,11025)]: out[f'mp3_power_pct_{lo}-{hi}']=float(100*D2[(f2>=lo)&(f2<hi)].sum()/D2.sum())
# clipped samples in mp3 of the tails
print(json.dumps(out,indent=1))
json.dump(out,open('moon_deep.json','w'),indent=1)
