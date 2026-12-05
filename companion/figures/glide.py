import numpy as np, json
from scipy import signal
from scipy.ndimage import gaussian_filter
from common import *
res={}
for n in TRACKS:
    sr,x=load(n); m=x.mean(1)
    f,t,S=signal.stft(m,sr,nperseg=4096,noverlap=4096-1024)[:3]
    sel=(f>=40)&(f<=min(4000,sr/2-100)); f=f[sel]; P=np.log10(np.abs(S[sel])**2+1e-12)*10
    # resample onto log2 freq grid
    lf=np.linspace(np.log2(f[0]),np.log2(f[-1]),256); Z=np.array([np.interp(lf,np.log2(f),P[:,j]) for j in range(P.shape[1])]).T
    Z=gaussian_filter(Z,1.0)
    dt=t[1]-t[0]; dl=lf[1]-lf[0]
    gy,gx=np.gradient(Z,dl,dt)   # dB/octave, dB/s
    # structure tensor
    Jxx=gaussian_filter(gx*gx,3);Jyy=gaussian_filter(gy*gy,3);Jxy=gaussian_filter(gx*gy,3)
    # ridge direction: slope in octaves/s = -gx/gy (iso-level line), orientation
    tr=Jxx+Jyy+1e-9; coh=np.sqrt((Jxx-Jyy)**2+4*Jxy**2)/tr
    slope=np.where(np.abs(Jxy)>0, 0.5*np.arctan2(2*Jxy,Jxx-Jyy),0)  # dominant gradient angle
    # line direction slope octave/s: perpendicular to gradient: d(oct)/dt = -gx/gy ~ use ratio of tensor
    gl=np.abs(0.5*np.arctan2(2*Jxy,Jxx-Jyy))  # 0 -> gradient along time axis (vertical ridge); pi/2 -> along freq (horizontal ridge)
    strength=np.sqrt(Jxx+Jyy)
    mask=(strength>np.percentile(strength,75))&(coh>0.6)
    ang=np.degrees(gl)
    # oblique: gradient angle between 15 and 75 deg
    obl=mask&(ang>15)&(ang<75)
    res[n]=dict(oblique_share_of_strong_ridge_pixels=float(obl.sum()/max(mask.sum(),1)),strong_ridge_pixels=int(mask.sum()))
    # per-time share
    tshare=obl.sum(0)/np.maximum(mask.sum(0),1)
    res[n]['times_high_oblique_s']=[float(t[i]) for i in np.where(tshare>0.5)[0][::max(1,int(len(t)/400))]][:5]
    print(n[:32],'%.3f'%res[n]['oblique_share_of_strong_ridge_pixels'],res[n]['strong_ridge_pixels'])
json.dump(res,open('glide.json','w'),indent=1)
