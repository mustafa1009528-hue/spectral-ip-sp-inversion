"""
cole_cole_spectral.py

Computes and plots the frequency-domain spectral response of the
Cole-Cole relaxation model for polarizable earth materials.

The Cole-Cole complex impedance is:

    Z(w) = rho0 * [1 - M * (1 - 1 / (1 + (i*w*tau)^c))]

where:
    rho0 : DC resistivity (ohm.m), normalized to 1 here
    M    : chargeability (dimensionless, 0 to 1)
              controls the strength of polarization
    tau  : relaxation time constant (seconds)
              controls the frequency at which the peak IP effect occurs
    c    : Cole-Cole exponent (dimensionless, 0 < c <= 1)
              c = 1 gives the Debye model (single relaxation time)
              c < 1 gives distributed relaxation (more physical for real rocks)
    w    : angular frequency = 2*pi*f (rad/s)

Outputs:
    Figure 1 - Impedance magnitude |Z| vs log2(frequency)
    Figure 2 - Phase angle phi (degrees) vs log2(frequency)
    Figures saved to ../figures/

References:
    Cole & Cole (1941), J. Chem. Phys.
    Pelton et al. (1978), Geophysics

Author: Mustafa Abdalrazig
"""

import numpy as np
import matplotlib.pyplot as plt
import os

# ---------------------------------------------------------------------------
# Cole-Cole impedance function
# ---------------------------------------------------------------------------

def cole_cole_impedance(rho0, M, tau, c, omega):
    """
    Compute Cole-Cole complex impedance.

    Parameters
    ----------
    rho0  : float  — DC resistivity (ohm.m or normalized)
    M     : float  — chargeability (0 to 1)
    tau   : float  — time constant (s)
    c     : float  — Cole-Cole exponent (0 < c <= 1)
    omega : ndarray — angular frequency vector (rad/s)

    Returns
    -------
    Z : ndarray of complex — impedance at each frequency
    """
    return rho0 * (1 - M * (1 - 1.0 / (1 + (1j * omega * tau) ** c)))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    # -----------------------------------------------------------------------
    # PARAMETERS — modify here to explore different Cole-Cole responses
    # -----------------------------------------------------------------------
    rho0 = 1.0          # DC resistivity (normalized)
    M    = 0.5          # Chargeability (0 = no IP effect, 1 = maximum)
    tau  = 1 / (2*np.pi)  # Time constant (s) — peak response at f = 1 Hz
    c    = 0.5          # Cole-Cole exponent (0 < c <= 1)

    # -----------------------------------------------------------------------
    # FREQUENCY AXIS
    # -----------------------------------------------------------------------
    f     = np.logspace(-6, 6, 1000)   # Hz
    omega = 2 * np.pi * f               # rad/s
    log2f = np.log2(f)                  # log base-2 axis (conventional in IP)

    # -----------------------------------------------------------------------
    # IMPEDANCE
    # -----------------------------------------------------------------------
    Z       = cole_cole_impedance(rho0, M, tau, c, omega)
    Z_mag   = np.abs(Z)
    phi_deg = np.degrees(np.angle(Z))   # Phase in degrees (negative = capacitive)

    figures_dir = os.path.join(os.path.dirname(__file__), '..', 'figures')
    os.makedirs(figures_dir, exist_ok=True)

    # -----------------------------------------------------------------------
    # FIGURE 1 — Impedance Magnitude
    # -----------------------------------------------------------------------
    fig1, ax1 = plt.subplots(figsize=(9, 4))
    ax1.plot(log2f, Z_mag, 'k', linewidth=2)
    ax1.set_xlabel('$\\log_2$ (frequency)  [Hz]', fontsize=12)
    ax1.set_ylabel('$|Z|$  (normalized)', fontsize=12)
    ax1.set_title('Cole–Cole Spectral IP Response: Impedance Magnitude', fontsize=13)
    ax1.set_xlim([-20, 20])
    ax1.set_ylim([Z_mag.min() - 0.05, Z_mag.max() + 0.05])
    ax1.grid(True)
    ax1.text(8, Z_mag.max() - 0.02,
             f'M = {M},  τ = 1/2π,  c = {c}',
             fontsize=10, bbox=dict(facecolor='white', edgecolor='none'))
    # At low f: Z -> rho0 (no polarization)
    # At high f: Z -> rho0*(1-M) (full polarization)
    fig1.tight_layout()
    out1 = os.path.join(figures_dir, 'cole_cole_magnitude.png')
    fig1.savefig(out1, dpi=150)
    print(f'Saved: {out1}')
    plt.close(fig1)

    # -----------------------------------------------------------------------
    # FIGURE 2 — Phase Angle
    # -----------------------------------------------------------------------
    fig2, ax2 = plt.subplots(figsize=(9, 4))
    ax2.plot(log2f, phi_deg, 'b', linewidth=2)
    ax2.set_xlabel('$\\log_2$ (frequency)  [Hz]', fontsize=12)
    ax2.set_ylabel('$\\phi$  (degrees)', fontsize=12)
    ax2.set_title('Cole–Cole Spectral IP Response: Phase Angle', fontsize=13)
    ax2.set_xlim([-20, 20])
    ax2.grid(True)
    ax2.text(8, phi_deg.min() + 0.3,
             f'M = {M},  τ = 1/2π,  c = {c}',
             fontsize=10, bbox=dict(facecolor='white', edgecolor='none'))
    fig2.tight_layout()
    out2 = os.path.join(figures_dir, 'cole_cole_phase.png')
    fig2.savefig(out2, dpi=150)
    print(f'Saved: {out2}')
    plt.close(fig2)


if __name__ == '__main__':
    main()
