#!/usr/bin/env python
# encoding: utf-8

name = "Surface_Abstraction_vdW/rules"
shortDesc = u""
longDesc = u"""
A vdW double bonded species dissociatively adsorbing to the surface with double
bonds.
"""

entry(
    index = 1,
    label = "AdsorbateVdW;Adsorbate1",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 1.109,
        E0 = (124.55, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, vdw_all""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'vdw_all' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 6, R2 = 0.749, MAE = 26.028 kJ/mol, max error = 53.932 kJ/mol.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 2,
    label = "AdsorbateVdW;*N",
    kinetics = SurfaceArrheniusBEP(
        A = (5.20e21, 'cm^2/(mol*s)'),
        n = 0,
        alpha = 0.52,
        E0 = (126, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Default""",
    longDesc = u"""
This BEP is created from a mixture of data in literature taken from the following papers: 

Ma and Schneider
https://doi.org/10.1021/acscatal.8b04251

Gomez-Díaz and Lopez
https://pubs.acs.org/doi/10.1021/jp1093349

Farberow et al.
https://doi.org/10.1021/cs500668k

Deng et al.
https://pubs.rsc.org/en/content/articlelanding/2014/ra/c3ra46544f

and the current manuscript in progress by Badger et al. looking at the effects
of NO on the light out curves for hydrocarbons.
"""
)

entry(
    index = 3,
    label = "O-R;*N",
    kinetics = SurfaceArrheniusBEP(
        A = (5.09e21, 'cm^2/(mol*s)'),
        n = 0,
        alpha = 0.305,
        E0 = (48.5, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Default""",
    longDesc = u"""
This BEP is created from data from Ma and Schneider:
https://doi.org/10.1021/acscatal.8b04251
"""
)

entry(
    index = 4,
    label = "C-H;Adsorbate1",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 0.760,
        E0 = (150.34, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, vdw_ch""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'vdw_ch' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 2, R2 = nan, MAE = 0.0 kJ/mol, max error = 0.0 kJ/mol.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 5,
    label = "O-H;Adsorbate1",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 0.328,
        E0 = (73.10, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, vdw_oh""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'vdw_oh' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 3, R2 = 0.962, MAE = 1.5 kJ/mol, max error = 2.25 kJ/mol.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 6,
    label = "O-H;*=O",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 0.328,
        E0 = (35.67, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, vdw_oh_o""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'vdw_oh_o' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 1, R2 = nan, MAE = 0.0 kJ/mol, max error = 0.0 kJ/mol, alpha fixed vdw_oh.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)
