#!/usr/bin/env python
# encoding: utf-8

name = "Surface_Bidentate_Dissociation/rules"
shortDesc = u""
longDesc = u"""
"""
entry(
    index = 1,
    label = "Combined",
    kinetics = SurfaceArrheniusBEP(
        A = (4.55E13, '1/s'),
        n = 0.0, 
        alpha = 1.17,
        E0 = (167, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Default""",
    longDesc = u"""
This BEP is created from a mixture of data in literature taken from: 

Gomez-Díaz and Lopez
https://pubs.acs.org/doi/10.1021/jp1093349

and the current manuscript in progress by Badger et al. looking at the effects
of NO on the light out curves for hydrocarbons.
"""
)

entry(
    index = 2,
    label = "C-N",
    kinetics = SurfaceArrheniusBEP(
        A = (1e13, '1/s'),
        n = 0,
        alpha = 0.967,
        E0 = (194, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Default""",
    longDesc = u"""
This BEP is created from data in literature taken from: 
Gomez-Díaz and Lopez
https://pubs.acs.org/doi/10.1021/jp1093349
"""
)
entry(
    index = 3,
    label = "N-C",
    kinetics = SurfaceArrheniusBEP(
        A = (1e13, '1/s'),
        n = 0,
        alpha = 0.967,
        E0 = (194, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Default""",
    longDesc = u"""
This BEP is created from data in literature taken from: 
Gomez-Díaz and Lopez
https://pubs.acs.org/doi/10.1021/jp1093349
"""
)
entry(
    index = 4,
    label = "N-R",
    kinetics = SurfaceArrheniusBEP(
        A = (4.55E13, '1/s'),
        n = 0.0, 
        alpha = 1.17,
        E0 = (167, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Default""",
    longDesc = u"""
This BEP is created from a mixture of data in literature taken from: 

Gomez-Díaz and Lopez
https://pubs.acs.org/doi/10.1021/jp1093349

and the current manuscript in progress by Badger et al. looking at the effects
of NO on the light out curves for hydrocarbons.
"""
)
entry(
    index = 5,
    label = "R-N",
    kinetics = SurfaceArrheniusBEP(
        A = (4.55E13, '1/s'),
        n = 0.0, 
        alpha = 1.17,
        E0 = (167, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Default""",
    
    longDesc = u"""
This BEP is created from a mixture of data in literature taken from: 

Gomez-Díaz and Lopez
https://pubs.acs.org/doi/10.1021/jp1093349

and the current manuscript in progress by Badger et al. looking at the effects
of NO on the light out curves for hydrocarbons.
"""
)

entry(
    index = 6,
    label = "C-C",
    kinetics = SurfaceArrheniusBEP(
        A = (1.000e+13, '1/s'),
        n = 0.0,
        alpha = 0.913,
        E0 = (70.65, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, cc_bidentate_dissociation""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3 slab. E0 (and alpha / w0) fitted to the DFT barriers of the 'cc_bidentate_dissociation' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 13, R2 = 0.808, MAE = 11.1 kJ/mol, max error = 32.9 kJ/mol.
Generated 2026-12-16 by fts/kinetics/bep/write_family_rules.py from bep_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 7,
    label = "C-C_multiple",
    kinetics = SurfaceArrheniusBM(
        A = (1.000e+13, '1/s'),
        n = 0.0,
        w0 = (1000.0, 'kJ/mol'),
        E0 = (108.66, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, cc_double_dissociation""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3 slab. E0 (and alpha / w0) fitted to the DFT barriers of the 'cc_double_dissociation' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), Blowers-Masel fit, w0 fixed: n = 5, MAE = 7.9 kJ/mol, max error = 19.9 kJ/mol.
Generated 2026-12-16 by fts/kinetics/bep/write_family_rules.py from bep_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 8,
    label = "C-O",
    kinetics = SurfaceArrheniusBEP(
        A = (1.000e+13, '1/s'),
        n = 0.0,
        alpha = 1.230,
        E0 = (150.05, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, co_double_dissociation""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3 slab. E0 (and alpha / w0) fitted to the DFT barriers of the 'co_double_dissociation' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 7, R2 = 0.939, MAE = 13.1 kJ/mol, max error = 28.6 kJ/mol.
Generated 2026-12-16 by fts/kinetics/bep/write_family_rules.py from bep_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 9,
    label = "O-C",
    kinetics = SurfaceArrheniusBEP(
        A = (1.000e+13, '1/s'),
        n = 0.0,
        alpha = 1.230,
        E0 = (150.05, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, co_double_dissociation""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3 slab. E0 (and alpha / w0) fitted to the DFT barriers of the 'co_double_dissociation' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 7, R2 = 0.939, MAE = 13.1 kJ/mol, max error = 28.6 kJ/mol.
Generated 2026-12-16 by fts/kinetics/bep/write_family_rules.py from bep_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)
