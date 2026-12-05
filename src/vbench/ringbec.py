"""Ring-BEC twin (ANALOG, not cosmology): expanding ring Bose-Einstein condensate, azimuthal phonon mode m (linear hydrodynamics, Gaussian-state evolution, hbar = 1).
GEOMETRY/TIMING (Eckel et al., Phys. Rev. X 8, 021021 (2018)): R_i = 11.3 um, R_f = 46.4 um, expansion time 23.1 ms, maximum rim speed ~1.3 c.
CALIBRATION: c0 is derived so that the maximum rim speed equals 1.3 c0, and the speed of sound scales as R^(-2/7) so that w_i/w_f = a^(9/7) (the exponent is SET from the published expectation:
CALIBRATED-SCALING, not an independent test; amplitude and Hubble friction are not calibrated)."""
import numpy as np
from scipy.integrate import solve_ivp
R0, R1, TEXP = 11.3e-6, 46.4e-6, 23.1e-3   # Eckel 2018 Fig.1: R_i 11.3(4) um, R_f 46.4(1.4) um (verified)
C0 = 1.5 * (R1 - R0) / TEXP / 1.3   # c0 DERIVED so that max rim speed = 1.3 c (Eckel 2018, verified)
CEXP = 2.0 / 7.0   # c ~ R^(-2/7) so that w_i/w_f = a^(9/7), Eckel 2018 Fig. 2c expectation that "agrees rather well" with experiment (CALIBRATE-FIRST fix; v1 used R^(-1/2) -> a^1.5, 35% off at a=4.1)
def smooth(s): s = np.clip(s, 0, 1); return s * s * (3 - 2 * s)
def R_of(t, tc=TEXP, hold=5e-3):
    if t < TEXP: return R0 + (R1 - R0) * smooth(t / TEXP)
    if t < TEXP + hold: return R1
    return R1 - (R1 - R0) * smooth((t - TEXP - hold) / tc)
def Rdot(t, tc=TEXP, hold=5e-3, e=1e-7): return (R_of(t + e, tc, hold) - R_of(t - e, tc, hold)) / (2 * e)
def omega(m, t, tc, hold): R = R_of(t, tc, hold); return m * C0 * (R0 / R) ** CEXP / R
def evolve(m, t0, t1, S, tc, hold):
    # fundamental matrix for (x, p), p = mu xdot, mu = R/R0
    def f(t, y):
        mu = R_of(t, tc, hold) / R0; w = omega(m, t, tc, hold); M = y.reshape(2, 2)
        A = np.array([[0, 1 / mu], [-mu * w * w, 0]]); return (A @ M).ravel()
    sol = solve_ivp(f, (t0, t1), np.eye(2).ravel(), rtol=1e-8, atol=1e-12, max_step=(t1 - t0) / 400 + 1e-9); F = sol.y[:, -1].reshape(2, 2)
    return F @ S @ F.T
def scale(m, t, tc, hold): mu = R_of(t, tc, hold) / R0; w = omega(m, t, tc, hold); return np.diag([np.sqrt(mu * w), 1 / np.sqrt(mu * w)])
def nquanta(m, t, S, tc, hold): D = scale(m, t, tc, hold); Sc = D @ S @ D; return 0.5 * (Sc[0, 0] + Sc[1, 1]) - 0.5
def dephase(m, t, S, tc, hold):
    D = scale(m, t, tc, hold); Sc = D @ S @ D; tr = 0.5 * (Sc[0, 0] + Sc[1, 1]); Di = np.linalg.inv(D); return Di @ (tr * np.eye(2)) @ Di
def rim_speed_over_c(tc=TEXP, hold=5e-3):
    t = np.linspace(0, TEXP, 4001); return float(np.max(np.abs(np.gradient([R_of(x, tc, hold) for x in t], t))) / C0)
def frequency_ratio(m=1, tc=TEXP, hold=5e-3): return float(omega(m, 0, tc, hold) / omega(m, TEXP, tc, hold))
def quanta_after_expansion(m=2, tc=TEXP, hold=5e-3):
    D0 = scale(m, 0, tc, hold); S = np.linalg.inv(D0) @ (0.5 * np.eye(2)) @ np.linalg.inv(D0); S = evolve(m, 0, TEXP + hold, S, tc, hold); return float(nquanta(m, TEXP + hold, S, tc, hold))
