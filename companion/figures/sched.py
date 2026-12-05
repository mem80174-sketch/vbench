import numpy as np, math, json
SR=44100; DUR=60.0; PING=0.00309*2**9; PHI=(1+5**.5)/2
def schedule():
    out={}
    # percussion (EYE-centred click, 2000 Hz) at PING Hz; accent set
    magic={2,8,20,28,50,82,126}; per=1/PING; hits=[]
    for i in range(int(DUR/per)+1):
        t0=i*per
        if t0>=DUR: break
        hits.append(dict(t=t0,i=i,sign=-1 if i%2 else 1,accent=(i in magic or (i+1) in magic)))
    out['perc2000']=hits
    # mist/muon clicks 3500 Hz at 100/60 Hz, offset 0.01 s
    mp=1/(100/60); t_end=(int(SR*DUR)-1)/SR
    out['mist3500']=[dict(t=i*mp+0.01,i=i) for i in range(int(t_end/mp)+1) if i*mp+0.01<t_end]
    # tempo-scaled decay clicks 1200 Hz, rng(SEED=4460)
    rng=np.random.default_rng(4460)
    halves={"U238":4.468e9,"U235":7.04e8,"Th232":1.40e10,"K40":1.248e9}; tmin=min(halves.values())
    dec={}
    for name,Th in halves.items():
        lam=(tmin/Th)*6.0/DUR; times=[]; acc=0.0
        while acc<DUR:
            acc+=rng.exponential(1.0/max(lam,1e-6))
            if acc<DUR: times.append(acc)
        dec[name]=times
    out['decay1200']=dec
    # bubbles
    rng=np.random.default_rng(4460+11); notes=[55.0,89.0,144.0,220.0,233.0,377.0,528.0,610.0]; b={}
    for f in notes: b[f]=sorted(rng.uniform(0.3,t_end-0.3,size=8).tolist())
    out['bubbles']=b
    return out
if __name__=='__main__':
    s=schedule(); print(len(s['perc2000']),len(s['mist3500']),{k:len(v) for k,v in s['decay1200'].items()}); print(s['bubbles'][55.0][:4])
