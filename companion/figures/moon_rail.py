import numpy as np, obspy, json
D='/workspace/legal/09-new-ideas/full-run-t4255u/step4/crystal-hyperlink-t4460u/PUBLIC-SONG/digital-twins/data-apollo/'
st=obspy.read(D+'xa.s12.00.mhz.1969.324.0.mseed')[0]; fs=st.stats.sampling_rate; t0=st.stats.starttime; x=st.data.astype(float); tt=np.arange(len(x))/fs
imp=obspy.UTCDateTime(1969,11,20,22,17,17.7)-t0; K=270.0; a=imp-900; b=imp+4500; m=(tt>=a)&(tt<b)
idx=np.where(m&(x<=0))[0]; ts=(tt[idx]-a)/K
# cluster
cl=[]; 
for t in ts:
    if cl and t-cl[-1][-1]<0.1: cl[-1].append(t)
    else: cl.append([t])
print(len(idx),[ (round(c[0],3),round(c[-1],3),len(c)) for c in cl])
# values around the biggest negative excursion
i=np.argmin(np.where(m,x,1e9)); print('min raw at track s',(tt[i]-a)/K,'value',x[i],'impact real s from window start',900)
out=dict(n_rail=int(len(idx)),clusters=[dict(t0=float(c[0]),t1=float(c[-1]),n=len(c)) for c in cl],min_raw_track_s=float((tt[i]-a)/K))
json.dump(out,open('moon_rail.json','w'))
