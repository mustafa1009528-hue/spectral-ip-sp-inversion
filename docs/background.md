# Scientific Background

## 1. Induced Polarization and the Cole–Cole Model

### What is Induced Polarization?

When an alternating electrical current is passed through a rock or sediment, some materials temporarily store charge at grain boundaries, clay surfaces, or metallic mineral interfaces. When the current is removed, this stored charge slowly dissipates — producing a measurable voltage that decays over time (time-domain IP) or causes a frequency-dependent impedance (frequency-domain or spectral IP).

The strength and timescale of this polarization effect is controlled by the mineralogy, grain size distribution, pore geometry, and fluid chemistry of the material.

### The Cole–Cole Model

The Cole–Cole model describes the complex electrical impedance of a polarizable material as a function of frequency:

```
Z(ω) = ρ₀ · [1 − M · (1 − 1 / (1 + (iωτ)^c))]
```

**Parameters:**

| Symbol | Name | Physical Meaning |
|--------|------|-----------------|
| ρ₀ | DC resistivity | Impedance at zero frequency (no polarization) |
| M | Chargeability | Strength of polarization (0 = none, 1 = maximum) |
| τ | Time constant | Characteristic relaxation timescale (seconds) |
| c | Cole–Cole exponent | Distribution of relaxation times (0 < c ≤ 1) |

**Key behaviours:**

- At very low frequency (DC limit): `Z → ρ₀` — no IP effect
- At very high frequency: `Z → ρ₀(1 − M)` — full polarization
- The phase angle peaks near `f = 1/(2πτ)` and returns to zero at both extremes
- When `c = 1`: reduces to the Debye model (single relaxation time)
- When `c < 1`: distributed relaxation — more realistic for natural rocks

### The Debye vs Cole–Cole Comparison

The Debye model assumes all polarizable units in the material relax at the same timescale τ. In the Argand diagram (complex impedance plane), this produces a perfect semicircle.

Real earth materials contain grains of varying sizes and geometries, so relaxation occurs over a range of timescales. The Cole–Cole model captures this by introducing the exponent c, which compresses the Argand arc below the real axis. The degree of depression is controlled by c: smaller c → more compressed arc → broader distribution of relaxation times.

### Spectral IP Applications

- **Mineral exploration**: metallic sulphide minerals (pyrite, chalcopyrite) produce strong IP effects
- **Hydrogeophysics**: clay content and grain size affect IP response in aquifer characterization
- **Environmental monitoring**: contaminated sediments often show anomalous IP signatures
- **Electromagnetic geophysics**: the Cole–Cole model appears in TEM, CSEM, and AEM interpretation

---

## 2. Self-Potential (SP) and Buried Sphere Inversion

### What is Self-Potential?

Self-potential refers to naturally occurring electric potentials measurable at the Earth's surface. These arise from electrochemical, electrokinetic, and thermoelectric processes in the subsurface — no active current injection is required.

One important source is a buried polarized body (such as an ore body or conducting sphere) acting as an electric dipole. The potential field it produces can be measured along a surface profile and used to locate and characterize the source.

### Forward Model: SP Anomaly of a Buried Sphere

For a buried sphere behaving as an electric dipole, the SP anomaly at surface position x is:

```
SP(x) = M_dipole · (x·cos(α) − h·sin(α)) / (x² + h²)^(3/2)
```

**Parameters:**

| Symbol | Name | Physical Meaning |
|--------|------|-----------------|
| M_dipole | Dipole moment | Amplitude of the SP source |
| α | Polarization angle | Tilt of the dipole from vertical (radians) |
| h | Depth | Distance from surface to sphere center (m) |
| x | Profile position | Measurement location along surface (m) |

**Key behaviours:**

- A purely vertical dipole (α = 0) produces a symmetric, antisymmetric anomaly centred over the source
- Tilt (α ≠ 0) introduces asymmetry — the positive and negative peaks are unequal
- Greater depth → lower amplitude, broader anomaly
- M_dipole controls the overall amplitude scaling

### SP Inversion

Given observed SP data along a profile, we recover M_dipole, α, and h by minimizing:

```
min ||SP_obs(x) − SP_calc(x; M_dipole, α, h)||²
```

This is a nonlinear least-squares problem solved here using the Levenberg–Marquardt algorithm, which combines the stability of gradient descent with the fast convergence of the Gauss–Newton method near the solution.

**Initial parameter estimation** is performed automatically from data characteristics:
- Peak-to-peak amplitude → initial M_dipole estimate
- Zero-crossing location → initial h estimate
- Anomaly asymmetry index → initial α estimate

**Inversion quality** is assessed through:
- Fit percentage (R² equivalent)
- RMS residual
- Residual distribution (should be random and Gaussian for a good fit)

### Sensitivity Analysis

Because nonlinear inversion can converge to local minima, the repository includes a sensitivity test: the inversion is repeated from N randomly sampled starting points within physical bounds. Tight clustering of recovered parameters indicates a well-constrained problem. Scatter indicates parameter trade-offs or local minima issues.

---

## References

- Cole, K.S. and Cole, R.H. (1941). Dispersion and absorption in dielectrics. *Journal of Chemical Physics*, 9, 341–351.
- Pelton, W.H., Ward, S.H., Hallof, P.G., Sill, W.R., and Nelson, P.H. (1978). Mineral discrimination and removal of inductive coupling with multifrequency IP. *Geophysics*, 43(3), 588–609.
- Telford, W.M., Geldart, L.P., and Sheriff, R.E. (1990). *Applied Geophysics* (2nd ed.). Cambridge University Press.
- Reynolds, J.M. (2011). *An Introduction to Applied and Environmental Geophysics* (2nd ed.). Wiley-Blackwell.
