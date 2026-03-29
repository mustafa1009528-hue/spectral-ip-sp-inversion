"""
run_all.py

Master driver for: Spectral IP Modelling and SP Inversion

Runs all modules in sequence and saves all figures to figures/

Modules executed:
    1. cole_cole_spectral  — Impedance magnitude and phase spectrum
    2. debye_vs_cole_cole  — Argand diagram: Debye vs Cole-Cole comparison
    3. phase_angle_sweep   — Phase-angle curves for varying chargeability M
    4. sp_inverse          — SP inversion for buried sphere parameters
    5. sp_sensitivity      — Inversion stability from random starting points

Requirements:
    Python >= 3.8
    numpy, scipy, matplotlib
    Install with: pip install -r requirements.txt

Usage:
    python run_all.py

Author: Mustafa Abdalrazig
"""

import sys
import os

# Ensure src/ is on the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Create figures directory if it doesn't exist
os.makedirs(os.path.join(os.path.dirname(__file__), 'figures'), exist_ok=True)

import cole_cole_spectral
import debye_vs_cole_cole
import phase_angle_sweep
import sp_inverse
import sp_sensitivity

print('\n' + '='*55)
print(' Spectral IP Modelling and SP Inversion')
print('='*55)

print('\n[1/5] Cole-Cole spectral response (magnitude and phase)...')
cole_cole_spectral.main()

print('\n[2/5] Debye vs Cole-Cole Argand diagram...')
debye_vs_cole_cole.main()

print('\n[3/5] Phase-angle sweep (varying chargeability M)...')
phase_angle_sweep.main()

print('\n[4/5] SP inversion for buried sphere...')
sp_inverse.main()

print('\n[5/5] SP inversion sensitivity analysis...')
sp_sensitivity.main()

print('\n' + '='*55)
print(' All modules complete.')
print(' Figures saved to figures/')
print('='*55 + '\n')
