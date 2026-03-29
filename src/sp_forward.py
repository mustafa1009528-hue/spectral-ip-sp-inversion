"""
sp_forward.py

Forward model for the self-potential (SP) anomaly produced by a buried
polarized sphere, measured along a surface profile.

The SP anomaly at surface position x is:

    SP(x) = M_dipole * (x*cos(alpha) - h*sin(alpha)) / (x^2 + h^2)^(3/2)

where:
    M_dipole : electric dipole moment of the buried sphere
                controls the amplitude of the SP anomaly
    alpha    : polarization angle (radians)
                angle between the dipole axis and vertical
                alpha = 0  -> purely vertical dipole (symmetric anomaly)
                alpha != 0 -> tilted dipole (asymmetric anomaly)
    h        : depth to the center of the sphere (m), must be > 0
                greater depth -> broader, lower-amplitude anomaly
    x        : surface position along profile (m), relative to sphere center

This module is imported by sp_inverse.py and sp_sensitivity.py.
It contains no plotting — pure forward physics only.

Reference:
    Telford, Geldart & Sheriff (1990), Applied Geophysics, Cambridge Univ. Press.

Author: Mustafa Abdalrazig
"""

import numpy as np


def sp_forward(x, M_dipole, alpha, h):
    """
    Compute SP anomaly from a buried polarized sphere.

    Parameters
    ----------
    x        : array-like — surface profile positions (m)
    M_dipole : float      — electric dipole moment
    alpha    : float      — polarization angle (radians)
    h        : float      — depth to sphere center (m), must be > 0

    Returns
    -------
    sp : ndarray — SP anomaly values along the profile
    """
    x = np.asarray(x, dtype=float)

    if h <= 0:
        raise ValueError('sp_forward: depth h must be greater than zero.')

    numerator   = x * np.cos(alpha) - h * np.sin(alpha)
    denominator = (x**2 + h**2) ** 1.5

    return M_dipole * numerator / denominator
