#!/usr/bin/env python
# encoding: utf-8

name = "Surface_Dissociation/rules"
shortDesc = u""
longDesc = u"""
"""
entry(
    index = 1,
    label = "Combined;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (4.18e17, 'm^2/(mol*s)'),
        n = 0,
        alpha = 0.84,
        E0 = (44.25, 'kcal/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Default""",
    longDesc = u"""
E0 and alpha are taken from:
"Universal Brønsted-Evans-Polanyi Relations for C–C, C–O, C–N, N–O, N–N, and O–O Dissociation Reactions" by Wang, ..., Norskov/ Catal. Lett (2011) 141:370-373, DOI: 10.1007/s10562-010-0477-y
(actual value for E0 was 1.92 eV.)
Pre-exponential coefficient is calculated from 1e13 s^-1 (standard guess from transition state theory) divided by 2.39e-9 mol cm^-2 (surface site density of Pt(111)
    """
)

entry(
    index = 2,
    label = "C-H_Bidentate;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 0.967,
        E0 = (71.34, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, ch_bidentate_dissociation""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3 slab. E0 (and alpha / w0) fitted to the DFT barriers of the 'ch_bidentate_dissociation' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 14, R2 = 0.89, MAE = 10.9 kJ/mol, max error = 21.2 kJ/mol.
Generated 2026-12-16 by fts/kinetics/bep/write_family_rules.py from bep_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 3,
    label = "C-O;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 1.185,
        E0 = (148.03, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, co_dissociation""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3 slab. E0 (and alpha / w0) fitted to the DFT barriers of the 'co_dissociation' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 10, R2 = 0.943, MAE = 12.8 kJ/mol, max error = 29.6 kJ/mol.
Generated 2026-12-16 by fts/kinetics/bep/write_family_rules.py from bep_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 4,
    label = "C-H;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 0.951,
        E0 = (64.70, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, ch_dissociation""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3 slab. E0 (and alpha / w0) fitted to the DFT barriers of the 'ch_dissociation' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 37, R2 = 0.849, MAE = 12.3 kJ/mol, max error = 28.0 kJ/mol.
Generated 2026-12-16 by fts/kinetics/bep/write_family_rules.py from bep_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)


entry(
    index = 5,
    label = "O-H;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (4.18e17, 'm^2/(mol*s)'),
        n = 0,
        alpha = 0.26,
        E0 = (73.3, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Default""",
    longDesc = u"""
E0 and alpha are taken from Table 5 for all metals from Sutton and Vlachos, "Ethanol Activation on closed-packed surfaces", Industrial & Engineering Chemistry Research, 2015, 54, 4213-4225, DOI: 10.1021/ie5043374.
Pre-exponential coefficient is calculated from 1e13 s^-1 (standard guess from transition state theory) divided by 2.39e-9 mol cm^-2 (surface site density of Pt(111)
    """
)

entry(
    index = 6,
    label = "C-OH;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 1.185,
        E0 = (148.03, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, co_dissociation""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3 slab. E0 (and alpha / w0) fitted to the DFT barriers of the 'co_dissociation' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 10, R2 = 0.943, MAE = 12.8 kJ/mol, max error = 29.6 kJ/mol.
Generated 2026-12-16 by fts/kinetics/bep/write_family_rules.py from bep_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 7,
    label = "C-C;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 0.677,
        E0 = (90.64, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, cc_dissociation""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3 slab. E0 (and alpha / w0) fitted to the DFT barriers of the 'cc_dissociation' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 23, R2 = 0.77, MAE = 13.5 kJ/mol, max error = 32.6 kJ/mol.
Generated 2026-12-16 by fts/kinetics/bep/write_family_rules.py from bep_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 8,
    label = "C-N;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (6.72E21, 'cm^2/(mol*s)'),
        n = 0,
        alpha = 0.883,
        E0 = (162, 'kJ/mol'),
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

and the current manuscript in progress by Badger et al. looking at the effects
of NO on the light out curves for hydrocarbons.
"""
)

entry(
    index = 9,
    label = "N-C;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (6.72E21, 'cm^2/(mol*s)'),
        n = 0,
        alpha = 0.883,
        E0 = (162, 'kJ/mol'),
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

and the current manuscript in progress by Badger et al. looking at the effects
of NO on the light out curves for hydrocarbons.
"""
)

entry(
    index = 10,
    label = "N-H;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (1.63e22, 'cm^2/(mol*s)'),
        n = 0,
        alpha = 0.379,
        E0 = (94.7, 'kJ/mol'),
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
    index = 11,
    label = "N-O;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (2.08e21, 'cm^2/(mol*s)'),
        n = 0,
        alpha = 1.09,
        E0 = (162, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Default""",
    longDesc = u"""
This BEP is created from a mixture of data in literature taken from the following papers: 

Ma and Schneider
https://doi.org/10.1021/acscatal.8b04251

Farberow et al.
https://doi.org/10.1021/cs500668k

and the current manuscript in progress by Badger et al. looking at the effects
of NO on the light out curves for hydrocarbons.
"""
)

entry(
    index = 12,
    label = "N;VacantSite",
    kinetics = SurfaceArrheniusBEP(
        A = (9.88e21, 'cm^2/(mol*s)'),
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

