#!/usr/bin/env python
# encoding: utf-8

name = "Surface_Abstraction/rules"
shortDesc = u""
longDesc = u"""
"""
entry(
    index = 1,
    label = "Abstracting;Donating",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 0.306,
        E0 = (115.68, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, abs_all""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'abs_all' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 33, R2 = 0.09, MAE = 28.304 kJ/mol, max error = 101.318 kJ/mol.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 2,
    label = "Abstracting;*R-H",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 0.499,
        E0 = (112.25, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, abs_r_h""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'abs_r_h' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 28, R2 = 0.353, MAE = 17.295 kJ/mol, max error = 60.929 kJ/mol.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 3,
    label = "O;*C-H",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 0.349,
        E0 = (108.63, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, abs_o_ch""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'abs_o_ch' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 9, R2 = 0.725, MAE = 9.673 kJ/mol, max error = 20.441 kJ/mol, alpha mirror of abs_c_oh.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 4,
    label = "O;*OH",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 0.500,
        E0 = (63.00, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, abs_o_oh""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'abs_o_oh' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 1, R2 = nan, MAE = 0.0 kJ/mol, max error = 0.0 kJ/mol, alpha fixed 0.5.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 5,
    label = "C;*C-H",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 0.645,
        E0 = (125.39, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, abs_c_ch""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'abs_c_ch' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 18, R2 = 0.524, MAE = 18.744 kJ/mol, max error = 53.431 kJ/mol.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 6,
    label = "Abstracting;*N-H",
    kinetics = SurfaceArrheniusBEP(
        A = (3.06e21, 'cm^2/(mol*s)'),
        n = 0,
        alpha = 0.93,
        E0 = (101, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Default""",
    longDesc = u"""
This BEP is created from a mixture of data from Ma and Schneider: 

https://doi.org/10.1021/acscatal.8b04251

and the current manuscript in progress by Badger et al. looking at the effects
of NO on the light out curves for hydrocarbons.
"""
)

entry(
    index = 7,
    label = "N=*;*R-H",
    kinetics = SurfaceArrheniusBEP(
        A = (3.06e21, 'cm^2/(mol*s)'),
        n = 0,
        alpha = 0.0768,
        E0 = (101, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Default""",
    longDesc = u"""
This BEP is created from a mixture of data from Ma and Schneider: 

https://doi.org/10.1021/acscatal.8b04251

and the current manuscript in progress by Badger et al. looking at the effects
of NO on the light out curves for hydrocarbons.
"""
)

entry(
    index = 8,
    label = "C;*OH",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 0.651,
        E0 = (108.63, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, abs_c_oh""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'abs_c_oh' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 9, R2 = 0.725, MAE = 9.673 kJ/mol, max error = 20.441 kJ/mol.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 9,
    label = "C;*C-OH",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 0.743,
        E0 = (210.17, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, abs_c_coh""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'abs_c_coh' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 4, R2 = 0.823, MAE = 13.446 kJ/mol, max error = 26.892 kJ/mol.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)

entry(
    index = 10,
    label = "C;*C-C",
    kinetics = SurfaceArrheniusBEP(
        A = (3.259e+21, 'cm^2/(mol*s)'),
        n = 0.0,
        alpha = 0.743,
        E0 = (213.71, 'kJ/mol'),
        Tmin = (200, 'K'),
        Tmax = (3000, 'K'),
    ),
    rank = 0,
    shortDesc = u"""Co(0001) DFT, abs_c_cc""",
    longDesc = u"""
Co(0001), BEEF-vdW, 3x3x4 slab, CI-NEB (Badger, Kreitz, Goldsmith, abstraction reactions).
E0 (and alpha / w0) fitted to the DFT barriers of the 'abs_c_cc' reaction set
(dHrxn at 298 K from surfaceThermoCo0001), BEP fit: n = 1, R2 = nan, MAE = 0.0 kJ/mol, max error = 0.0 kJ/mol, alpha fixed abs_c_coh.
Generated 2026-12-08 by fts/kinetics/bep/write_family_rules.py from abstraction/abstraction_fits.csv.
Pre-exponential coefficient is 1e13 s^-1 divided by the Co(0001) site density (3.068e-09 mol cm^-2)
to the power (number of surface reactants - 1).
"""
)
