import numpy as np
from vbench import lsw
def test_floor_matches_digitised_fig5():
    c = lsw.calibration(); assert abs(c["ratio"] - 1) < 0.02                 # twin floor 2.905e-7 vs digitised Fig. 5 floor 2.911e-7
def test_four_numbers_ordered():
    f = lsw.calibration()["four_number"]; assert f["PAPER"] < f["NORMAL"] < f["WORST"] and f["BEST"] is None
def test_oscillation_formula_scaling():
    # chi limit scales as P^(1/4) and diverges where a sine factor -> 0
    assert np.isclose(lsw.chi_floor(16 * 2.08e-25) / lsw.chi_floor(2.08e-25), 16 ** 0.25)
def test_curve_never_below_floor():
    m = np.logspace(-5, -2, 2000); assert lsw.chi_limit(1.14e-25, m).min() >= lsw.chi_floor(1.14e-25) * (1 - 1e-9)
def test_curve_shape_matches_digitised_fig5():
    r = lsw.shape_ratio(); assert len(r) >= 25 and r.min() > 0.95 and r.max() < 1.07   # unfitted shape agreement over 0.105-0.66 meV
