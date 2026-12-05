import numpy as np
from sorbentfig import ergun, square_channel, parallel_plates, qvol_from_qgrav, mmol_from_cm3stp


def test_ergun_laminar_limit():
    # at very low velocity the viscous term dominates
    u, dp, eps, mu = 1e-5, 2e-3, 0.37, 1.85e-5
    expected = 150 * mu * (1 - eps) ** 2 / (eps ** 3 * dp ** 2) * u
    assert np.isclose(ergun(u, dp, eps), expected, rtol=1e-3)


def test_square_channel_linear_in_u():
    a, b = square_channel(0.1, 1.27e-3, 0.152e-3), square_channel(0.2, 1.27e-3, 0.152e-3)
    assert np.isclose(b / a, 2.0)


def test_plates_matches_fRe24():
    mu, gap, u = 1.85e-5, 0.5e-3, 0.1
    d_h = 2 * gap
    expected = 2 * 24 * mu * (u / 0.5) / d_h ** 2
    assert np.isclose(parallel_plates(u, gap, gap), expected)


def test_ccst_xerogel_envelope_basis():
    # CCST xerogel 7: 1.30 mmol/g x 1.196 g/cm3 (geometric envelope) = 1.555 ~ 1.56 reported
    assert np.isclose(qvol_from_qgrav(1.30, 1.196), 1.56, atol=0.01)


def test_cm3stp_conversion():
    assert np.isclose(mmol_from_cm3stp(99.7), 4.448, atol=1e-3)
