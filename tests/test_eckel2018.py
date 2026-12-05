import numpy as np
from vbench import ringbec as rb
def test_max_rim_speed_is_1p3_c():                   # Eckel et al. 2018: ~1.3 c (c0 is derived from it: consistency check)
    assert abs(rb.rim_speed_over_c() - 1.3) < 0.01
def test_frequency_ratio_follows_a_pow_9_over_7():   # exponent set from the published expectation (CALIBRATED-SCALING)
    a = rb.R1 / rb.R0; assert np.isclose(rb.frequency_ratio(), a ** (9 / 7), rtol=1e-9)
def test_expansion_creates_phonon_quanta():
    assert rb.quanta_after_expansion(2) > 0
