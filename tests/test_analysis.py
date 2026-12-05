import numpy as np
from vbench import analysis as A, scoring
def test_global_5sigma_local_threshold_grows_with_trials():
    z1, _ = A.z_local_for_global5(10); z2, _ = A.z_local_for_global5(10000); assert z2 > z1 > 5
def test_mdc_scaling_and_counter_integration():
    assert np.isclose(A.counter_integration(1.0, 4.0), 0.5)
def test_four_number_not_scored_when_no_spec():
    r = scoring.four_number(lambda s: 2 * s, dict(PAPER=1.0, WORST=3.0, NORMAL=2.0, BEST=None)); assert r == dict(PAPER=2.0, WORST=6.0, NORMAL=4.0, BEST=None)
