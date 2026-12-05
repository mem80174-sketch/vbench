from vbench import ng15
def test_power_law_fit_inside_published_90pct_intervals():
    c = ng15.calibration(); assert c["inside_published_intervals"], c
def test_fixed_gamma_amplitude_close_to_published():
    c = ng15.calibration(); assert 1.8e-15 < c["A_fixed_13_3"] < 3.1e-15      # published 2.4 +0.7/-0.6 e-15
