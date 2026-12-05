import numpy as np, json, math, glob, os
from scipy.io import wavfile
from scipy import signal
MUS='/workspace/vbench-repo/companion/music/'
SR=44100
TRACKS=sorted(os.path.basename(f)[:-4] for f in glob.glob(MUS+'*.mp3'))
def load(n):
    sr,x=wavfile.read(f'/workspace/ping-map-work/wav/{n}.wav'); x=x.astype(float)
    return sr,(x if x.ndim==2 else x[:,None])
def cands():
    C=[]
    V=json.load(open(MUS+'PUBLIC-VOICES.json'))['voices']
    for v in V:
        if v['audible_Hz']: C.append((v['audible_Hz'],v['name'],'voices table'))
    P=json.load(open(MUS+'MUSICAL-EQUATION-PARAMS.json'))
    for v in P['voices']: C.append((v['f'],'eq voice '+v['name'],'equation'))
    fibs=[55,89,144,233,377,610,987,1597]; psi=(5**.5-1)/2
    for f in fibs:
        C.append((f,f'Fibonacci {f} Hz','Fib')); C.append((f*psi,f'{f}x|psi| (conjugate arm)','Fib neg')); 
    C.append((82.5,'55 x 3/2','Fib'))
    tonic=93.12; just={1:1.0,2:9/8,3:5/4,4:4/3,5:3/2,6:5/3,7:15/8}
    blow=[1,3,5,1,3,5,1,3,5,1]; draw=[2,5,7,2,4,6,7,2,4,6]
    for h in range(10):
        for kind,deg in (('blow',blow[h]),('draw',draw[h])):
            fb=tonic*just[deg]*(2 if h>=3 else 1)
            for m in (1,2,3): C.append((fb*m,f'harmonica hole {h+1} {kind} x{m}','harmonica'))
    for n in range(1,8): C.append((320.305*n,f'sound-horizon note partial {n}','BAO note'))
    c=299792458.0
    for nm in [656.28,486.13,777.19,390.55,587.56,242.80,405.78]:
        f=220*750/nm if 380<=nm<=750 else c/(nm*1e-9)
        while f>4000: f/=2
        while f<80: f*=2
        C.append((f,f'element line {nm} nm (visible-octave map or fold)','element chord'))
    # ELF/Schumann folded high in forward-inverse family
    for name,f,k in [('5.82',5.82,10),('7.83',7.83,10),('5.82',5.82,11),('7.83',7.83,11),('14.3',14.3,9),('20.8',20.8,9)]:
        C.append((f*2**k,f'{name} Hz x 2^{k}','octave map'))
    pv2=5959.68*8017.92
    for n,b in {'5.82 Hz x 2^10':5959.68,'7.83 Hz x 2^10':8017.92,'14.3 Hz x 2^9':7321.6,'20.8 Hz x 2^9':10649.6,'528 Hz x 2^4':8448.0}.items():
        for j in (-1,0,1): C.append((pv2/b*2**j,f'interval inversion of {n} about 6912.5 Hz (octave {j:+d})','inverted-interval voice'))
    pivot=math.sqrt(93.12*125.28); 
    for f in [83.2,109.2,114.4,135.2,528.0,93.12,125.28]:
        C.append((pivot**2/f,f'interval inversion of {f} Hz about {pivot:.2f} Hz','inverted-interval voice'))
    for f in [93.12,125.28,114.4,83.2,109.2,135.2,528.0,119.788,716.35556,642.0,89.6,101.5808,131.072,114.688,106.784358,81.081139,120.09599,113.571786,85.458495,124.16,139.68,5418.417937,4383.388409614563]:
        for k in range(0,6):
            C.append((f*2**k,f'{f:g} Hz x 2^{k}','octave of voices-table row'))
    C+= [(3500.0,'mist/muon click carrier 3500 Hz','carrier'),(2000.0,'percussion click carrier 2000 Hz','carrier'),(1200.0,'decay-click carrier 1200 Hz','carrier'),(141.0,'bubble cloud (mean of note pool / 2)','carrier'),(256.0,'1 Hz pulse pitch 256 Hz','carrier')]
    return C
RANK={'equation':0,'voices table':0,'harmonica':1,'BAO note':1,'element chord':1,'carrier':0,'octave map':1,'inverted-interval voice':2,'Fib':2,'octave of voices-table row':3,'Fib neg':3}
def match(f,C,tol=0.003,allow_negarm=False):
    best=None
    for g,name,src in C:
        if src=='Fib neg' and not allow_negarm: continue
        r=abs(math.log2(f/g))*1200 if g>0 else 1e9
        if r<tol*1731:
            sc=r+1.2*RANK.get(src,2)
            if best is None or sc<best[0]: best=(sc,g,name,src,r)
    if best: return (best[4],best[1],best[2],best[3])
    return None
