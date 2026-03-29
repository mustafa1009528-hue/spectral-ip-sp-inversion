# Spectral IP Modelling and SP Inversion

**Cole–Cole frequency-domain impedance modelling and self-potential inversion for a buried sphere — implemented in Python.**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## Overview

This repository demonstrates two interconnected topics in applied geophysics:

**Part 1 — Spectral Induced Polarization (IP) Modelling**
Simulates the frequency-dependent complex impedance of polarizable earth materials using the Cole–Cole relaxation model. Covers impedance magnitude and phase spectra, Debye vs Cole–Cole comparison in the complex impedance plane, and phase-angle behaviour across a range of chargeability values.

**Part 2 — Self-Potential (SP) Inversion for a Buried Sphere**
Models the natural electric potential anomaly produced by a buried polarized sphere and recovers the source parameters (dipole moment, polarization angle, depth) from surface measurements using nonlinear least-squares inversion. Includes a sensitivity analysis to assess solution stability.

Together, these topics cover the core workflow in applied EM and IP geophysics:
**forward modelling → inversion → uncertainty assessment.**

The Cole–Cole model is directly relevant to time-domain EM, drone-based transient EM, and marine CSEM interpretation — all of which rely on frequency-dependent impedance description of earth materials.

---

## Scientific Background

### Cole–Cole Spectral IP

$$Z(\omega) = \rho_0 \left[1 - M\left(1 - \frac{1}{1 + (i\omega\tau)^c}\right)\right]$$

| Symbol | Parameter | Physical meaning |
|--------|-----------|-----------------|
| ρ₀ | DC resistivity | Impedance at zero frequency |
| M | Chargeability | Polarization strength (0 to 1) |
| τ | Time constant | Characteristic relaxation timescale (s) |
| c | Cole–Cole exponent | Relaxation distribution (c=1: Debye; c<1: distributed) |

When c = 1, the model reduces to the **Debye model** (single relaxation time).
When c < 1, the arc is compressed — reflecting distributed grain-scale polarization in real rocks.

### SP Forward Model — Buried Sphere

$$SP(x) = M_{dip} \cdot \frac{x\cos\alpha - h\sin\alpha}{(x^2 + h^2)^{3/2}}$$

| Symbol | Parameter | Physical meaning |
|--------|-----------|-----------------|
| M_dip | Dipole moment | SP source amplitude |
| α | Polarization angle | Tilt of dipole from vertical (radians) |
| h | Depth | Distance from surface to sphere center (m) |

### SP Inversion

$$\min_{M_{dip},\, \alpha,\, h} \|SP_{obs}(x) - SP_{calc}(x;\, M_{dip}, \alpha, h)\|^2$$

Solved using **Levenberg–Marquardt** (`scipy.optimize.least_squares`).

For full scientific background: [`docs/background.md`](docs/background.md)

---

## Repository Structure

```
spectral-ip-sp-inversion/
│
├── run_all.py                     # Run all modules and save all figures
├── requirements.txt               # Python dependencies
│
├── src/
│   ├── cole_cole_spectral.py      # Impedance magnitude and phase spectrum
│   ├── debye_vs_cole_cole.py      # Argand diagram: Debye vs Cole-Cole
│   ├── phase_angle_sweep.py       # Phase curves for varying chargeability M
│   ├── sp_forward.py              # SP forward model function (buried sphere)
│   ├── sp_inverse.py              # Nonlinear SP inversion
│   └── sp_sensitivity.py          # Inversion stability: N random starts
│
├── notebooks/
│   └── demo.ipynb                 # Interactive walkthrough (all modules inline)
│
├── figures/                       # Pre-generated output figures
│
├── docs/
│   └── background.md              # Extended scientific background
│
├── LICENSE
└── .gitignore
```

---

## Quickstart

**Install dependencies:**
```bash
pip install -r requirements.txt
```

**Run all scripts:**
```bash
python run_all.py
```

**Interactive notebook:**
```bash
jupyter notebook notebooks/demo.ipynb
```

**Import the forward model in your own code:**
```python
from src.sp_forward import sp_forward
import numpy as np

x  = np.linspace(-100, 100, 200)
sp = sp_forward(x, M_dipole=80, alpha=np.radians(35), h=30)
```

---

## Results

### Cole–Cole Spectral Response
Impedance magnitude drops from ρ₀ at DC to ρ₀(1−M) at high frequency. The phase anomaly peaks near f = 1/(2πτ).

![Magnitude](figures/cole_cole_magnitude.png)
![Phase](figures/cole_cole_phase.png)

---

### Debye vs Cole–Cole — Argand Diagram
Debye (c=1) traces a perfect semicircle. Cole–Cole (c<1) produces a depressed arc — physically more realistic for heterogeneous earth materials.

![Argand](figures/argand_debye_vs_colecole.png)

---

### Phase-Angle Sweep
All curves peak at the same frequency (τ and c fixed). Higher M → larger phase amplitude.

![Phase sweep](figures/phase_angle_chargeability_sweep.png)

---

### SP Inversion
Levenberg–Marquardt recovers source parameters from noisy synthetic SP data. Residuals are small and randomly distributed.

![SP fit](figures/sp_inversion_fit.png)
![Residuals](figures/sp_residuals.png)

---

### Inversion Sensitivity
100 trials from random starting points. Tight clustering confirms well-constrained recovery.

![Sensitivity](figures/sp_sensitivity.png)

---

## Key Parameters

| Parameter | Symbol | Default | Physical Meaning |
|-----------|--------|---------|-----------------|
| DC resistivity | ρ₀ | 1 (normalized) | Baseline impedance |
| Chargeability | M | 0.5 | Polarization strength |
| Time constant | τ | 1/(2π) s | Relaxation timescale |
| Cole–Cole exponent | c | 0.5 | Relaxation distribution |
| SP dipole moment | M_dip | 80 | SP source amplitude |
| Polarization angle | α | 35° | Source tilt from vertical |
| Sphere depth | h | 30 m | Depth to sphere center |
| Noise level | — | 2% | Gaussian noise on SP data |

---

## References

- Cole, K.S. and Cole, R.H. (1941). Dispersion and absorption in dielectrics. *J. Chem. Phys.*, 9, 341–351.
- Pelton, W.H. et al. (1978). Mineral discrimination and removal of inductive coupling with multifrequency IP. *Geophysics*, 43(3), 588–609.
- Telford, W.M., Geldart, L.P., and Sheriff, R.E. (1990). *Applied Geophysics* (2nd ed.). Cambridge University Press.
- Reynolds, J.M. (2011). *An Introduction to Applied and Environmental Geophysics* (2nd ed.). Wiley-Blackwell.

---

## Author

Mustafa Abdalrazig — Geophysical Engineering

Developed as an educational demonstration of spectral IP modelling and SP inversion in applied geophysics. Intended as a reproducible, publicly reusable reference for students and researchers.

---

*Licensed under the MIT License. See [LICENSE](LICENSE) for details.*
