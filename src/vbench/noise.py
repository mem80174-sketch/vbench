"""Shared noise models (standard forms; parameters must come from sourced specs or be tagged CHOSEN)."""
import numpy as np
KB = 1.380649e-23; HBAR = 1.054571817e-34
def thermal_force_psd(m, f0, Q, T): return 4 * KB * T * m * 2 * np.pi * f0 / Q        # N^2/Hz (single-sided)
def shot_noise_counts(rate, t): return np.sqrt(rate * t)
def flicker_plus_white(f, white, corner): return white * (1 + corner / np.maximum(f, 1e-12))
def phonon_occupation(f0, T): x = HBAR * 2 * np.pi * f0 / (KB * T); return 1 / np.expm1(x)
