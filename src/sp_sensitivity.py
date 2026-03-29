"""
sp_sensitivity.py

Inversion sensitivity analysis for the buried sphere SP model.

Runs the SP inversion N times, each from a different randomly sampled
set of initial parameters within physical bounds.

Purpose:
    Nonlinear inversion can converge to different solutions depending on
    the starting point (local minima problem). This analysis reveals:
        - Whether recovered parameters are stable across starting points
        - How tightly the inversion constrains each parameter
        - Whether the problem is well-determined or ill-posed

A tight cluster of recovered values -> well-constrained, stable inversion.
A scattered distribution -> multiple local minima or parameter trade-offs.

Outputs:
    Figure 7 — Scatter plots of recovered parameters across N trials
    Console:  mean and standard deviation of each recovered parameter

Author: Mustafa Abdalrazig
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import least_squares
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from sp_forward import sp_forward


def main():
    # -----------------------------------------------------------------------
    # TRUE PARAMETERS AND OBSERVED DATA
    # -----------------------------------------------------------------------
    M_dipole_true = 80.0
    alpha_true    = np.radians(35.0)
    h_true        = 30.0
    noise_level   = 0.02

    x       = np.arange(-100, 102, 2, dtype=float)
    sp_true = sp_forward(x, M_dipole_true, alpha_true, h_true)

    rng    = np.random.default_rng(seed=42)
    sp_obs = sp_true + noise_level * np.abs(sp_true).max() * rng.standard_normal(x.size)

    # -----------------------------------------------------------------------
    # INVERSION SETTINGS
    # -----------------------------------------------------------------------
    N = 100   # Number of random starting points

    # Sampling bounds for random initial parameters
    M_lo, M_hi         = 0.1,       500.0
    alpha_lo, alpha_hi = -np.pi/2,  np.pi/2
    h_lo, h_hi         = 1.0,       150.0

    rng2 = np.random.default_rng(seed=99)   # Separate RNG for starting points

    recovered  = []
    fit_values = []

    print(f'Running {N} inversion trials...')

    for k in range(N):
        # Random starting point within bounds
        M_init     = rng2.uniform(M_lo,     M_hi)
        alpha_init = rng2.uniform(alpha_lo, alpha_hi)
        h_init     = rng2.uniform(h_lo,     h_hi)
        p0 = [M_init, alpha_init, h_init]

        try:
            result = least_squares(
                lambda p: sp_forward(x, p[0], p[1], p[2]) - sp_obs,
                x0      = p0,
                method  = 'lm',
                ftol    = 1e-10,
                xtol    = 1e-10,
                max_nfev= 500
            )

            if result.success or result.cost < 1e3:
                p_opt   = result.x
                sp_calc = sp_forward(x, *p_opt)
                ss_res  = np.sum((sp_obs - sp_calc)**2)
                ss_tot  = np.sum((sp_obs - sp_obs.mean())**2)
                fit_pct = 100 * (1 - ss_res / ss_tot)
                recovered.append(p_opt)
                fit_values.append(fit_pct)

        except Exception:
            pass

    recovered  = np.array(recovered)
    fit_values = np.array(fit_values)

    # Keep only trials with fit > 50%
    valid      = fit_values > 50
    rec_valid  = recovered[valid]
    fit_valid  = fit_values[valid]

    print(f'Successful trials (fit > 50%): {valid.sum()} / {N}')

    # -----------------------------------------------------------------------
    # SUMMARY STATISTICS
    # -----------------------------------------------------------------------
    print('\n=== Recovered Parameter Statistics ===')
    print(f'  {"Parameter":<14} {"True":>8} {"Mean":>10} {"Std":>10}')
    print(f'  {"M_dipole":<14} {M_dipole_true:>8.2f} '
          f'{rec_valid[:,0].mean():>10.2f} {rec_valid[:,0].std():>10.2f}')
    print(f'  {"alpha (deg)":<14} {np.degrees(alpha_true):>8.2f} '
          f'{np.degrees(rec_valid[:,1]).mean():>10.2f} '
          f'{np.degrees(rec_valid[:,1]).std():>10.2f}')
    print(f'  {"h (m)":<14} {h_true:>8.2f} '
          f'{rec_valid[:,2].mean():>10.2f} {rec_valid[:,2].std():>10.2f}')

    # -----------------------------------------------------------------------
    # FIGURE 7 — Scatter of Recovered Parameters
    # -----------------------------------------------------------------------
    param_names = ['$M_{dipole}$', '$\\alpha$  (degrees)', '$h$  (m)']
    true_vals   = [M_dipole_true, np.degrees(alpha_true), h_true]
    plot_data   = [rec_valid[:,0],
                   np.degrees(rec_valid[:,1]),
                   rec_valid[:,2]]

    fig, axes = plt.subplots(1, 3, figsize=(13, 4))

    for j, ax in enumerate(axes):
        sc = ax.scatter(fit_valid, plot_data[j], c=fit_valid,
                        cmap='viridis', s=30, alpha=0.8)
        ax.axhline(true_vals[j], color='red', linewidth=2,
                   linestyle='--', label='True value')
        ax.set_xlabel('Fit percentage  (%)', fontsize=11)
        ax.set_ylabel(param_names[j], fontsize=11)
        ax.set_title(f'Recovered {param_names[j]}', fontsize=12)
        ax.legend(fontsize=9)
        ax.grid(True)
        plt.colorbar(sc, ax=ax, label='Fit (%)')

    fig.suptitle(
        f'SP Inversion Sensitivity: {N} Trials, {valid.sum()} Successful',
        fontsize=13)
    fig.tight_layout()

    figures_dir = os.path.join(os.path.dirname(__file__), '..', 'figures')
    os.makedirs(figures_dir, exist_ok=True)
    out = os.path.join(figures_dir, 'sp_sensitivity.png')
    fig.savefig(out, dpi=150)
    print(f'Saved: {out}')
    plt.close(fig)


if __name__ == '__main__':
    main()
