"""
sp_inverse.py

Nonlinear inversion of self-potential (SP) data for a buried sphere model.

Given observed SP data along a surface profile, this script recovers:
    M_dipole : electric dipole moment
    alpha    : polarization angle (radians)
    h        : depth to sphere center (m)

Inversion method:
    Levenberg-Marquardt nonlinear least squares via scipy.optimize.least_squares

The objective function minimized is:
    min || SP_obs(x) - SP_calc(x; M_dipole, alpha, h) ||^2

Synthetic observed data is generated internally with added Gaussian noise.
Replace with real field data by loading your own x and sp_obs arrays.

Outputs:
    Figure 5 — SP data, initial model, final inverted model
    Figure 6 — Residual analysis
    Console:  parameter estimates, fit percentage, RMS error

Requirements:
    numpy, scipy, matplotlib

Author: Mustafa Abdalrazig
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import least_squares
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from sp_forward import sp_forward


# ---------------------------------------------------------------------------
# Initial parameter estimation
# ---------------------------------------------------------------------------

def estimate_initial_params(x, sp_obs):
    """
    Automated heuristic estimation of starting parameters from data.

    Parameters
    ----------
    x      : ndarray — profile positions (m)
    sp_obs : ndarray — observed SP data

    Returns
    -------
    M_init, alpha_init, h_init : floats
    """
    max_val = sp_obs.max()
    min_val = sp_obs.min()

    # M_dipole: estimated from peak-to-peak amplitude
    M_init = (max_val - min_val) * 50
    M_init = float(np.clip(M_init, 5, 500))

    # h: estimated from zero-crossing location
    sign_changes = np.where(np.diff(np.sign(sp_obs)))[0]
    if len(sign_changes) > 0:
        h_init = abs(x[sign_changes[0]]) / 1.5
    else:
        h_init = 30.0
    h_init = float(np.clip(h_init, 5, 150))

    # alpha: estimated from anomaly asymmetry
    denom      = max_val + abs(min_val) + 1e-10
    asymmetry  = (max_val - abs(min_val)) / denom
    alpha_init = float(np.clip(0.5 * asymmetry * np.pi / 2, -np.pi/2, np.pi/2))

    return M_init, alpha_init, h_init


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    # -----------------------------------------------------------------------
    # TRUE PARAMETERS (synthetic data generation)
    # Modify to test different buried sphere scenarios
    # -----------------------------------------------------------------------
    M_dipole_true = 80.0
    alpha_true    = np.radians(35.0)
    h_true        = 30.0
    noise_level   = 0.02    # Gaussian noise as fraction of peak amplitude

    # -----------------------------------------------------------------------
    # GENERATE SYNTHETIC OBSERVED DATA
    # -----------------------------------------------------------------------
    x = np.arange(-100, 102, 2, dtype=float)   # Profile positions (m)

    sp_true = sp_forward(x, M_dipole_true, alpha_true, h_true)

    rng     = np.random.default_rng(seed=42)   # Fixed seed for reproducibility
    noise   = noise_level * np.abs(sp_true).max() * rng.standard_normal(x.size)
    sp_obs  = sp_true + noise

    # To use real field data, replace the above with:
    #   data   = np.loadtxt('your_sp_data.csv', delimiter=',')
    #   x      = data[:, 0]
    #   sp_obs = data[:, 1]

    # -----------------------------------------------------------------------
    # INITIAL PARAMETER ESTIMATION
    # -----------------------------------------------------------------------
    M_init, alpha_init, h_init = estimate_initial_params(x, sp_obs)
    p0 = [M_init, alpha_init, h_init]

    print('=== Initial Parameter Estimates ===')
    print(f'  M_dipole : {M_init:.2f}')
    print(f'  alpha    : {np.degrees(alpha_init):.2f} degrees')
    print(f'  h        : {h_init:.2f} m')

    # -----------------------------------------------------------------------
    # INVERSION — Levenberg-Marquardt via scipy.optimize.least_squares
    # -----------------------------------------------------------------------
    # Parameter bounds: [M_dipole, alpha, h]
    #   M_dipole : positive, physically reasonable range
    #   alpha    : between -90 and +90 degrees
    #   h        : positive depth within expected range
    bounds_lo = [0.1,    -np.pi/2,  1.0 ]
    bounds_hi = [1000.0,  np.pi/2,  200.0]

    def residuals(p):
        return sp_forward(x, p[0], p[1], p[2]) - sp_obs

    result = least_squares(
        residuals,
        x0     = p0,
        method = 'lm',          # Levenberg-Marquardt
        bounds = (-np.inf, np.inf),   # lm does not support bounds directly;
                                       # bounds are soft-enforced via p0 and clipping
        ftol   = 1e-10,
        xtol   = 1e-10,
        gtol   = 1e-10,
        max_nfev = 1000
    )

    # Note: scipy 'lm' method ignores bounds parameter.
    # For hard bounds with LM, use 'trf' method instead:
    #   result = least_squares(residuals, x0=p0, method='trf',
    #                          bounds=(bounds_lo, bounds_hi), ...)

    M_opt, alpha_opt, h_opt = result.x

    # -----------------------------------------------------------------------
    # RESULTS REPORTING
    # -----------------------------------------------------------------------
    sp_initial = sp_forward(x, M_init,  alpha_init, h_init)
    sp_final   = sp_forward(x, M_opt,   alpha_opt,  h_opt)

    ss_total       = np.sum((sp_obs - sp_obs.mean())**2)
    ss_residual    = np.sum((sp_obs - sp_final)**2)
    fit_percentage = 100 * (1 - ss_residual / ss_total)
    rms_error      = np.sqrt(np.mean((sp_obs - sp_final)**2))

    print('\n=== Inversion Results ===')
    print(f'  {"Parameter":<12} {"True":>8} {"Initial":>10} {"Recovered":>12}')
    print(f'  {"M_dipole":<12} {M_dipole_true:>8.2f} {M_init:>10.2f} {M_opt:>12.2f}')
    print(f'  {"alpha (deg)":<12} {np.degrees(alpha_true):>8.2f} '
          f'{np.degrees(alpha_init):>10.2f} {np.degrees(alpha_opt):>12.2f}')
    print(f'  {"h (m)":<12} {h_true:>8.2f} {h_init:>10.2f} {h_opt:>12.2f}')
    print(f'\n  Fit percentage : {fit_percentage:.2f}%')
    print(f'  RMS error      : {rms_error:.4f}')
    print(f'  Iterations     : {result.nfev}')

    figures_dir = os.path.join(os.path.dirname(__file__), '..', 'figures')
    os.makedirs(figures_dir, exist_ok=True)

    # -----------------------------------------------------------------------
    # FIGURE 5 — SP Data and Model Fits
    # -----------------------------------------------------------------------
    fig5, ax5 = plt.subplots(figsize=(9, 4.5))

    ax5.plot(x, sp_obs,     'ko', markersize=4, alpha=0.7,
             label='Observed SP data')
    ax5.plot(x, sp_initial, 'b--', linewidth=1.8,
             label='Initial model')
    ax5.plot(x, sp_final,   'r-',  linewidth=2.2,
             label=f'Inverted model  (fit = {fit_percentage:.1f}%)')

    ax5.set_xlabel('Distance along profile  (m)', fontsize=12)
    ax5.set_ylabel('SP anomaly  (mV)', fontsize=12)
    ax5.set_title('SP Inversion: Buried Sphere Model', fontsize=13)
    ax5.legend(fontsize=10)
    ax5.grid(True)

    result_str = (f'$M_{{dip}}$ = {M_opt:.1f}\n'
                  f'$\\alpha$ = {np.degrees(alpha_opt):.1f}°\n'
                  f'$h$ = {h_opt:.1f} m')
    ax5.text(0.76, 0.65, result_str, transform=ax5.transAxes,
             fontsize=9, verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='white', edgecolor='black'))

    fig5.tight_layout()
    out5 = os.path.join(figures_dir, 'sp_inversion_fit.png')
    fig5.savefig(out5, dpi=150)
    print(f'Saved: {out5}')
    plt.close(fig5)

    # -----------------------------------------------------------------------
    # FIGURE 6 — Residual Analysis
    # -----------------------------------------------------------------------
    residuals_final = sp_obs - sp_final

    fig6, (ax6a, ax6b) = plt.subplots(1, 2, figsize=(10, 4))

    ax6a.stem(x, residuals_final, linefmt='grey', markerfmt='ro',
              basefmt='k--')
    ax6a.axhline(0, color='black', linewidth=0.8, linestyle='--')
    ax6a.set_xlabel('Distance  (m)', fontsize=11)
    ax6a.set_ylabel('Residual  (mV)', fontsize=11)
    ax6a.set_title('Residuals: Observed minus Inverted', fontsize=12)
    ax6a.grid(True)
    # Residuals should be small, random, and centred on zero.
    # Systematic patterns would suggest the sphere model is inadequate.

    ax6b.hist(residuals_final, bins=12, color='steelblue',
              edgecolor='white', alpha=0.85)
    ax6b.set_xlabel('Residual value  (mV)', fontsize=11)
    ax6b.set_ylabel('Count', fontsize=11)
    ax6b.set_title('Residual Distribution', fontsize=12)
    ax6b.grid(True)
    # A near-Gaussian distribution confirms the noise model is appropriate.

    ax6b.text(0.60, 0.88,
              f'RMS = {rms_error:.4f}\nFit = {fit_percentage:.1f}%',
              transform=ax6b.transAxes, fontsize=9,
              bbox=dict(facecolor='white', edgecolor='black'))

    fig6.tight_layout()
    out6 = os.path.join(figures_dir, 'sp_residuals.png')
    fig6.savefig(out6, dpi=150)
    print(f'Saved: {out6}')
    plt.close(fig6)


if __name__ == '__main__':
    main()
