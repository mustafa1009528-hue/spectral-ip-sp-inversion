"""
phase_angle_sweep.py

Plots Cole-Cole phase-angle spectra for a range of chargeability values M.

This demonstrates how the strength of the IP effect (chargeability M)
controls the amplitude of the phase anomaly across the frequency spectrum.

Higher M -> stronger phase response -> more polarizable material.
The shape of the curve (peak frequency, width) is controlled by tau and c,
which are held fixed here to isolate the effect of M.

The phase angle is plotted on a log10 scale (y-axis) vs log2 frequency (x-axis),
following the convention used in spectral IP literature (Pelton et al. 1978).

Outputs:
    Figure 4 — Phase-angle sweep saved to ../figures/

Reference:
    Pelton et al. (1978), Geophysics, 43(3), 588-609.

Author: Mustafa Abdalrazig
"""

import numpy as np
import matplotlib.pyplot as plt
import os
from cole_cole_spectral import cole_cole_impedance


def main():
    # -----------------------------------------------------------------------
    # FIXED PARAMETERS
    # -----------------------------------------------------------------------
    rho0 = 1.0
    tau  = 1 / (2 * np.pi)   # Time constant (s)
    c    = 0.25               # Cole-Cole exponent
                              # Lower c -> broader phase peak -> more distributed

    # -----------------------------------------------------------------------
    # CHARGEABILITY VALUES TO SWEEP
    # -----------------------------------------------------------------------
    M_values = [0.1, 0.3, 0.5, 0.7, 0.9, 1.0]
    # From weakly to strongly polarizable

    # -----------------------------------------------------------------------
    # FREQUENCY AXIS
    # -----------------------------------------------------------------------
    f     = np.logspace(-6, 6, 1000)
    omega = 2 * np.pi * f
    log2f = np.log2(f)

    # -----------------------------------------------------------------------
    # FIGURE 4 — Phase-Angle Sweep
    # -----------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(9, 5.5))

    colors = plt.cm.viridis(np.linspace(0.1, 0.9, len(M_values)))

    for M, col in zip(M_values, colors):
        Z   = cole_cole_impedance(rho0, M, tau, c, omega)
        phi = np.angle(Z)   # radians; negative (capacitive)

        # log10 of absolute phase — standard spectral IP presentation
        ax.plot(log2f, np.log10(np.abs(phi)),
                linewidth=1.8, color=col, label=f'M = {M}')

    ax.set_xlabel('$\\log_2$ (frequency)  [Hz]', fontsize=12)
    ax.set_ylabel('$\\log_{10}|\\phi|$  (rad)', fontsize=12)
    ax.set_title('Cole–Cole Phase-Angle Spectra: Effect of Chargeability $M$', fontsize=13)
    ax.legend(loc='lower right', fontsize=10)
    ax.set_xlim([-20, 16])
    ax.set_ylim([-4, 0])
    ax.set_yticks(range(-4, 1))
    ax.grid(True)

    # Annotate fixed model parameters
    ax.text(-19, -0.3, f'c = {c}\nτ = 1/2π',
            fontsize=10, bbox=dict(facecolor='white', edgecolor='black'))

    # Key observation:
    # All curves peak at the same frequency (set by tau).
    # Higher M -> larger phase amplitude.
    # Curves converge at very low and very high frequencies.

    fig.tight_layout()

    figures_dir = os.path.join(os.path.dirname(__file__), '..', 'figures')
    os.makedirs(figures_dir, exist_ok=True)
    out = os.path.join(figures_dir, 'phase_angle_chargeability_sweep.png')
    fig.savefig(out, dpi=150)
    print(f'Saved: {out}')
    plt.close(fig)


if __name__ == '__main__':
    main()
