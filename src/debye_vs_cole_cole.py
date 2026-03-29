"""
debye_vs_cole_cole.py

Compares the Debye and Cole-Cole relaxation models using an Argand diagram
(complex impedance plane: real vs imaginary parts).

The Debye model is a special case of Cole-Cole with c = 1.
It produces a perfect semicircle in the Argand diagram.

The Cole-Cole model (c < 1) produces a depressed arc — the centre of the
circle lies below the real axis. This depression reflects the distributed
nature of relaxation times in real heterogeneous earth materials.

Physical interpretation:
    - Debye:      all polarizable grains relax at the same timescale (unrealistic)
    - Cole-Cole:  grains relax over a range of timescales (more realistic)
    - c controls how compressed the arc is:
        c = 1   -> perfect semicircle (Debye)
        c -> 0  -> increasingly flattened arc

Outputs:
    Figure 3 — Argand diagram saved to ../figures/

References:
    Cole & Cole (1941), J. Chem. Phys.
    Pelton et al. (1978), Geophysics

Author: Mustafa Abdalrazig
"""

import numpy as np
import matplotlib.pyplot as plt
import os
from cole_cole_spectral import cole_cole_impedance


def main():
    # -----------------------------------------------------------------------
    # SHARED PARAMETERS
    # -----------------------------------------------------------------------
    rho0 = 1.0
    M    = 0.5
    tau  = 1 / (2 * np.pi)

    c_debye    = 1.0   # Debye model — single relaxation time
    c_colecole = 0.5   # Cole-Cole — distributed relaxation times

    f     = np.logspace(-6, 6, 2000)
    omega = 2 * np.pi * f

    # -----------------------------------------------------------------------
    # COMPUTE IMPEDANCES
    # -----------------------------------------------------------------------
    Z_debye    = cole_cole_impedance(rho0, M, tau, c_debye,    omega)
    Z_colecole = cole_cole_impedance(rho0, M, tau, c_colecole, omega)

    # -----------------------------------------------------------------------
    # FIGURE 3 — Argand Diagram
    # -----------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7, 5))

    ax.plot(Z_debye.real,    -Z_debye.imag,
            'k-', linewidth=2.0, label=f'Debye  (c = {c_debye})')
    ax.plot(Z_colecole.real, -Z_colecole.imag,
            'b--', linewidth=2.0, label=f'Cole–Cole  (c = {c_colecole})')

    # Convention: imaginary axis plotted as -Im(Z) so arcs open upward
    # This is standard in impedance spectroscopy and IP literature

    ax.set_xlabel('Re($Z$)  (normalized)', fontsize=12)
    ax.set_ylabel('$-$Im($Z$)  (normalized)', fontsize=12)
    ax.set_title('Argand Diagram: Debye vs Cole–Cole Relaxation', fontsize=13)
    ax.legend(fontsize=11)
    ax.grid(True)
    ax.set_aspect('equal')

    ax.text(0.53, 0.22,
            'Debye: perfect semicircle\n(single relaxation time)',
            fontsize=9, color='k')
    ax.text(0.53, 0.14,
            'Cole–Cole: depressed arc\n(distributed relaxation)',
            fontsize=9, color='b')

    fig.tight_layout()

    figures_dir = os.path.join(os.path.dirname(__file__), '..', 'figures')
    os.makedirs(figures_dir, exist_ok=True)
    out = os.path.join(figures_dir, 'argand_debye_vs_colecole.png')
    fig.savefig(out, dpi=150)
    print(f'Saved: {out}')
    plt.close(fig)


if __name__ == '__main__':
    main()
