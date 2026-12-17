#!/usr/bin/env python
# encoding: utf-8

name = "Surface_Abstraction_Beta_to_Bidentate/rules"
shortDesc = u""
longDesc = u"""

"""

entry(
    index = 1,
    label = "Abstracting;Donating;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (1.062e+30, 'cm^4/(mol^2*s)'),
        n = 0.0,
        alpha = 0.312,
        E0 = (111.26, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, beta_all""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'beta_all' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 6, R2 = 0.394, MAE = 9.379 kJ/mol, max error = 23.463 kJ/mol.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 2,
    label = "C;Donating;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (1.062e+30, 'cm^4/(mol^2*s)'),
        n = 0.0,
        alpha = 1.206,
        E0 = (149.17, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, beta_c""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'beta_c' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 3, R2 = 0.993, MAE = 1.554 kJ/mol, max error = 2.332 kJ/mol.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 3,
    label = "O;Donating;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (1.062e+30, 'cm^4/(mol^2*s)'),
        n = 0.0,
        alpha = 0.407,
        E0 = (104.60, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, beta_o""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'beta_o' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 3, R2 = 0.545, MAE = 5.742 kJ/mol, max error = 8.613 kJ/mol.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)
