import json,numpy as np
h=0.6736; ob=0.02237/h**2; oc=0.1200/h**2; ol=0.6847
print('Ob %.4f Oc %.4f Om(b+c) %.4f OL %.4f sum %.4f'%(ob,oc,ob+oc,ol,ob+oc+ol), 'Oc/Ob %.3f'%(oc/ob))
print('Ob/Om planck %.4f ; Mantz h^1.5 Ob/Om=0.089+-0.012 -> Ob/Om = %.3f +- %.3f'%(ob/(ob+oc),0.089/h**1.5,0.012/h**1.5))
# fractions of total for the "dark family" (Ob+Oc+OL; radiation/neutrinos ignored)
tot=ob+oc+ol; print('percent b,c,L (of 1):',round(ob*100,1),round(oc*100,1),round(ol*100,1),' dark family',round((oc+ol)*100,1))
# dN_eff from mirror sector as function of x=T'/T
g_nu1=0.2271; Neff0=3.044
def dN_bbn(x): return 6.14*x**4
def dN_cmb(x): # mirror photons + 3 mirror neutrinos (T'nu=(4/11)^(1/3) T'), after mirror e+- annihilation; rho_mirror_rad = x^4 * rho_rad(ours)
    return x**4*(1+g_nu1*Neff0)/g_nu1
for x in [1.0,0.7,0.5,0.45,0.3,0.2,0.1]: print('x=%.2f dN_bbn %.3f dN_cmb %.3f'%(x,dN_bbn(x),dN_cmb(x)))
up95=2.99+0.34-Neff0; print('Planck Neff 95%% upper %.2f => dN< %.3f -> x< %.3f (CMB form)'%(2.99+0.34,up95,(up95/ (1+g_nu1*Neff0)*g_nu1)**0.25))
# Bullet cluster: atomic geometric cross-section per mass
a0=5.29177e-9; mH=1.6735e-24; print('pi a0^2 / m_H = %.2e cm2/g'%(np.pi*a0**2/mH),' vs limit 1.25 / 0.7 -> ratio %.1e'%(np.pi*a0**2/mH/1.25))
# residual numbers
d=json.load(open('analysis_data.json')); c=np.array([x['cents'] for x in d['et_residuals']])
print('ET n',len(c),'neg',(c<0).sum(),'pos',(c>0).sum(),'sum neg %.2f sum pos %.2f net %.2f mean|r| %.2f rms %.2f max|r| %.2f'%(c[c<0].sum(),c[c>0].sum(),c.sum(),abs(c).mean(),np.sqrt((c**2).mean()),abs(c).max()))
print('fractions of a semitone: mean|r|/100=%.3f'%(abs(c).mean()/100))
p=d['polarity']; print({k:p[k] for k in p if k!='voices'})
