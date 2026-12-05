import json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d=json.load(open('stems.json'))
# fix wording to what is verifiable
d['MIST']['kind']='clock with a data-scaled rate: sea-level muon flux (about 1 per cm2 per minute) x a stated 100 cm2 area = 100 per minute = 1.6667 Hz, used as a rhythm only. Click times are a fixed grid (0.01 s + k x 0.6 s), not random and not measured events'
d['MIST']['noise_source']='mist bed of the equation (MUSICAL-EQUATION.md, FLOW/mist section); generator script not in the repo, so its filter is not quoted. Measured: broadband, strongest 29-500 Hz, falling to about -14 dB by 8-16 kHz'
d['BUBBLES']['kind']='production: Minnaert bubble notes (f = 3.26/R Hz, R in m) at pool pitches; onset times are seeded random numbers (numpy default_rng(4460+11), uniform over the render), not data. The pitches come from the pool tones (Fibonacci 55/89/144/233/377 Hz, plus 220 and 528 Hz)'
d['BIG-SMALL']['kind']='production clock on data pitches: each voice is multiplied by the 1 s gate (open 0.5 s of each 1.0 s, exponential tail, MUSICAL-EQUATION.md eq. G_k), so every line re-attacks once per second. Pitches are data lines (HI 21 cm 5418 Hz, Cs-133 4383 Hz, H-alpha 251 Hz, H-beta 339 Hz)'
d['MIST']['noise']={'band_Hz':[29,1000],'description':'broadband bed, 29-500 Hz within about 6 dB of the peak, -14 dB at 8-16 kHz'}
json.dump(d,open('stems.json','w'),indent=1)
fig,ax=plt.subplots(figsize=(9,8.2)); ax.set_xlim(-0.2,14.6)
rows=['MIST','BUBBLES','BIG-SMALL','ELEMENT-CHORD','HARMONICA']; ypos={r:1.5*(len(rows)-i) for i,r in enumerate(rows)}
col={'MIST':'tab:cyan','BUBBLES':'tab:green','BIG-SMALL':'tab:red','HARMONICA':'tab:purple','ELEMENT-CHORD':'0.5'}
for r in rows: ax.axhline(ypos[r],color='0.88',lw=0.8)
y=ypos['MIST']
for i,t in enumerate(d['MIST']['detected']):
    ax.vlines(t,y-0.25,y+0.25,color=col['MIST'],lw=1.6)
ax.vlines(0.01,y-0.25,y+0.25,color='tab:cyan',lw=1.6,alpha=0.45)
ax.text(0.0,y+0.38,'click grid 3,500 Hz | 20 per 12 s |\n first click at 0.01 s is at the file edge; detected %d, interval mean %.4f s, sd %.5f s, CV %.5f'%(d['MIST']['detected_stats']['n'],d['MIST']['detected_stats']['mean_s'],d['MIST']['detected_stats']['sd_s'],d['MIST']['detected_stats']['cv']),fontsize=7.2)
y=ypos['BUBBLES']; sc=d['BUBBLES']['scheduled']; fs=sorted(set(x['f_Hz'] for x in sc)); 
for k,x in enumerate(sc):
    ax.vlines(x['t'],y-0.25,y+0.25,color=col['BUBBLES'],lw=1.6)
    ax.text(x['t'],y-0.28-0.16*(k%3),'%d Hz'%x['f_Hz'],fontsize=6.3,rotation=0,ha='center',va='top',color='darkgreen')
s=d['BUBBLES']['scheduled_stats']; ax.text(0.0,y+0.33,'seeded random bubble onsets | %d in 12 s | interval mean %.2f s, sd %.2f s, CV %.2f (irregular)'%(s['n'],s['mean_s'],s['sd_s'],s['cv']),fontsize=7.2)
y=ypos['BIG-SMALL']; lc={'HI 21 cm':('5,418 Hz HI',0.18),'Cs-133':('4,383 Hz Cs-133',0.06),'H-alpha vis':('251 Hz H-alpha',-0.06),'H-beta vis':('339 Hz H-beta',-0.18)}
for k,(n,v) in enumerate(d['BIG-SMALL']['per_line'].items()):
    for t in v['detected']: ax.plot(t,y+lc[n][1],'|',color=['darkred','red','tab:orange','gold'][k],ms=7,mew=2)
    ax.text(14.5,y+lc[n][1],lc[n][0],fontsize=6.3,va='center',ha='right',color=['darkred','red','tab:orange','darkgoldenrod'][k])
ax.text(0.0,y+0.33,'1 s gate re-attack on every voice | 11 per line | interval mean 1.000 s, sd 0.000 s, CV 0.00 (steady clock)',fontsize=7.2)
y=ypos['ELEMENT-CHORD']; ax.text(6,y,'no pings detected: six steady sine lines (251.4, 339.4, 280.8, 422.5, 2246.0, 406.6 Hz)',ha='center',va='center',fontsize=7.6,color='0.35')
y=ypos['HARMONICA']
for t in d['HARMONICA']['detected']:
    ax.vlines(t,y-0.25,y+0.25,color=col['HARMONICA'],lw=2.2); ax.text(t,y-0.3,'blow/draw switch\n%.2f s'%t,fontsize=6.3,ha='center',va='top',color='indigo')
s=d['HARMONICA']['detected_stats']; ax.text(0.0,y+0.33,'blow/draw alternation 0.25 Hz | %d switches | interval mean %.3f s, sd %.3f s, CV %.3f (steady)'%(s['n'],s['mean_s'],s['sd_s'],s['cv']),fontsize=7.2)
ax.set_yticks([ypos[r] for r in rows]); ax.set_yticklabels(['MIST','BUBBLES','BIG-SMALL','ELEMENT-\nCHORD','HARMONICA'],fontsize=9)
ax.set_ylim(0.5,8.3); ax.set_xlabel('time in the 12 s stem (s)'); ax.set_xticks(range(13))
ax.set_title('Pings in the five 12-second stems: detected from audio; each ping labeled with its source\n(MIST/BIG-SMALL/HARMONICA = production clocks; BUBBLES = seeded random; ELEMENT-CHORD = none)',fontsize=9)
plt.tight_layout(); plt.savefig('/workspace/vbench-repo/companion/figures/ping-raster-12s-stems.png',dpi=150)
