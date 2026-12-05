import json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from scipy import signal
from common import *
import importlib.util, sys
S=json.load(open('speech.json'))
# synthetic control (copy of speech.py control)
def synth_control(sr=22050,dur=8.0):
    t=np.arange(int(sr*dur))/sr; src=signal.sawtooth(2*np.pi*120*t); vow=[(700,1200),(300,2300),(500,1000),(350,800)]
    y=np.zeros_like(t); seg=int(0.25*sr)
    for k in range(0,len(t),seg):
        f1,f2=vow[(k//seg)%4]; s=src[k:k+seg]; z=np.zeros_like(s)
        for fc,bw in ((f1,90),(f2,110)):
            b,a=signal.iirpeak(fc/(sr/2),fc/bw); z+=signal.lfilter(b,a,s)
        y[k:k+seg]=z
    y*=0.5+0.5*np.sin(2*np.pi*4*t); return sr,y/np.abs(y).max()*0.7
order=['CONTROL-synthetic-vowels','PUBLIC-BAO-REWIND','PUBLIC-STEM-MIST-12s','PUBLIC-STEM-BUBBLES-12s','PUBLIC-COMPOSE-EQUATION','PUBLIC-TRACK-MOON-SONG','PUBLIC-SYMPHONY-FIBNEG']
BG,FG='#0e1117','#e6e6e6'
fig,axs=plt.subplots(len(order),1,figsize=(9,13),facecolor=BG)
for ax,n in zip(axs,order):
    if n.startswith('CONTROL'): sr,m=synth_control()
    else: sr,x=load(n); m=x.mean(1)
    f,t,Sx=signal.spectrogram(m,sr,nperseg=2048,noverlap=1536,mode='magnitude'); sel=(f>=100)&(f<=4000)
    Z=20*np.log10(Sx[sel]+1e-9); ax.pcolormesh(t,f[sel],Z,vmin=Z.max()-70,vmax=Z.max(),cmap='magma',shading='auto'); ax.set_yscale('log'); ax.set_ylim(100,4000)
    ax.axhspan(300,3000,facecolor='none',edgecolor='#4fc3f7',lw=0.8,ls=':')
    w=S[n]['windows']; thr=0.02; best=max(w,key=lambda r:r[4]); dur=len(m)/sr
    for r in w:
        if r[4]>=thr: ax.add_patch(Rectangle((r[0],110),2.0,3500,fill=True,facecolor='#76ff03',alpha=0.22,edgecolor='#76ff03',lw=1))
    if best[4]<thr: ax.add_patch(Rectangle((best[0],110),2.0,3500,fill=False,edgecolor='white',lw=1.2,ls='--'))
    ax.set_title('%s | mean score %.3f, best window %.0f-%.0f s = %.3f%s'%(n.replace('PUBLIC-',''),S[n]['mean_score'],best[0],best[0]+2,best[4],'' if best[4]>=thr else ' (below 0.02, dashed box = best window only)'),fontsize=8.5,color=FG,loc='left')
    ax.set_facecolor(BG); ax.tick_params(colors=FG,labelsize=7); ax.set_xlim(0,dur)
    for sp in ax.spines.values(): sp.set_color('#555b66')
axs[-1].set_xlabel('time (s)',color=FG)
fig.suptitle('Speech-like segments (formants 300-3000 Hz, dotted band; syllable-rate 3-8 Hz modulation). Green = 2 s windows with score >= 0.02.\nControl: synthetic vowels. No real track reaches the control. Measurement only; pareidolia is the likely reason it sounds like talking.',fontsize=8.5,color=FG)
plt.tight_layout(rect=[0,0,1,0.96]); plt.savefig('/workspace/vbench-repo/companion/figures/speech-segments-markers.png',dpi=130,facecolor=BG)
