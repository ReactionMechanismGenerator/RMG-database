#!/usr/bin/env python
# encoding: utf-8

name = "Surface_Abstraction_Beta_to_Bidentate/groups"
shortDesc = u""
longDesc = u"""
Surface abstraction of an atom from the beta position of a monodentate adsorbate by another
adsorbate, with the beta atom binding to a vacant site. The bond between *2 and *3 is broken,
*3 bonds to the abstracting atom *4, whose bond order to the surface (*6) decreases by one,
and *2 bonds to the vacant site *7, so the donor becomes a bidentate.
Example: CH2CH3* + C* + * = CH2*CH2* + CH*.

 *1-*2--*3  *4                    *1---*2        *4-*3
  |         ||             ---->   |    |         |
~*5~ +     ~*6~  + ~*7~          ~*5~ ~*7~   +  ~*6~

The rate, which should be in mol/m2/s,
will be given by k * (mol/m2) * (mol/m2) * (mol/m2)
so k should be in (m4/(mol2*s)).
"""

template(reactants=["Donating", "Abstracting", "VacantSite"], products=["Adsorbate2","Adsorbate3"], ownReverse=False)

reverse = "Surface_Abstraction_to_Monodentate"

reactantNum=3
productNum=2

recipe(actions=[
    ['FORM_BOND', '*3', 1, '*4'],
    ['FORM_BOND', '*2', 1, '*7'],
    ['BREAK_BOND', '*2', 1, '*3'],
    ['CHANGE_BOND', '*4',-1,'*6']
])

entry(
    index = 1,
    label = "Donating",
    group =
"""
1 *1 R!H u0 px c0 {2,S} {4,[S,D,T]}
2 *2 R!H u0 px c0 {1,S} {3,S}
3 *3 R   u0 {2,S}
4 *5 Xo  u0 {1,[S,D,T]}
""",
    kinetics = None,
)

entry(
    index = 2,
    label="Abstracting",
    group =
"""
1 *6 Xo  u0 {2,[D,T,Q]}
2 *4 R!H u0 px c0 {1,[D,T,Q]}
""",
    kinetics = None,
)

entry(
    index = 3,
    label="VacantSite",
    group =
"""
1 *7 Xv  u0
""",
    kinetics = None,
)

entry(
    index = 4,
    label="C",
    group =
"""
1 *6 Xo u0 {2,[D,T,Q]}
2 *4 C  u0 px c0 {1,[D,T,Q]}
""",
    kinetics = None,
)

entry(
    index = 5,
    label="O",
    group =
"""
1 *6 Xo u0 {2,D}
2 *4 O  u0 px c0 {1,D}
""",
    kinetics = None,
)

tree(
"""
L1: Abstracting
    L2: C
    L2: O
L1: Donating
L1: VacantSite
"""
)

forbidden(
    label="XR-R-X",
    group =
"""
1 *1 R!H u0 px c0 {2,S} {4,[S,D,T]}
2 *2 R!H u0 px c0 {1,S} {3,S}
3 *3 R   u0 {2,S} {5,[S,D,T]}
4 *5 Xo  u0 {1,[S,D,T]}
5    Xo  u0 p0 c0 {3,[S,D,T]}
""",
    shortDesc = u"""""",
    longDesc =
u"""
The abstracted group should not be bound to the surface as is the case for bidentates. It might be necessary to revise this at some point.
""",
)
