#!/usr/bin/env python
# encoding: utf-8

name = "Surface_Dissociation_to_Bidentate/rules"
shortDesc = u""
longDesc = u"""
"""

entry(
    index = 1,
    label = "Combined;VacantSite1;VacantSite2", 
    kinetics = SurfaceArrheniusBEP(
        A = (2.68E30, 'cm^4/(mol^2*s)'),
        n = 0.0,
        alpha = 0.636,
        E0 = (85.5, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Default""",
    longDesc = u"""
This BEP is created from a mixture of data in literature taken from the following papers: 

Gomez-Díaz and Lopez
https://pubs.acs.org/doi/10.1021/jp1093349

Deng et al.
https://pubs.rsc.org/en/content/articlelanding/2014/ra/c3ra46544f

kreitz et. al
https://doi.org/10.1021/acscatal.2c03378

and the current manuscript in progress by Badger et al. looking at the effects
of NO on the light out curves for hydrocarbons.
"""
)

entry(
    index = 2,
    label = "C-H;VacantSite1;VacantSite2",
    kinetics = SurfaceArrheniusBEP(
        A = (1.062e+30, 'cm^4/(mol^2*s)'),
        n = 0.0,
        alpha = 0.803,
        E0 = (54.83, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, dissociation_to_bidentate""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3 slab. E0 (and alpha / w0) fitted to the DFT barriers of the 'dissociation_to_bidentate' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 7, R2 = 0.797, MAE = 6.9 kJ/mol, max error = 14.3 kJ/mol.
Generated 2026-12-16 by fts/kinetics/bep/write_family_rules.py from bep_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 3,
    label = "O-H;VacantSite1;VacantSite2",
    kinetics = SurfaceArrheniusBM(
        A = (1.062e+30, 'cm^4/(mol^2*s)'),
        n = 0.0,
        w0 = (1000.0, 'kJ/mol'),
        E0 = (82.97, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, oh_dissociation""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3 slab. E0 (and alpha / w0) fitted to the DFT barriers of the 'oh_dissociation' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), Blowers-Masel fit, w0 fixed: n = 2, MAE = 2.7 kJ/mol, max error = 2.7 kJ/mol.
Generated 2026-12-16 by fts/kinetics/bep/write_family_rules.py from bep_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)
