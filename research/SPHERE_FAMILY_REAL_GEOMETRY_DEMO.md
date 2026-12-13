# Sphere-family demonstrator: exact intersections and real-octant witnesses

## Purpose
This is the first end-to-end demonstrator for the sphere-family software: take rationally specified spheres, compute every pairwise intersection exactly, classify circle/tangent/empty/concentric cases, and attach a reproducible real-octant witness search to each nondegenerate circle.

## Exact algebraic layer
For spheres with centers c_1,c_2 in Q^3 and radii r_1,r_2 in Q, put d=c_2-c_1 and D=d.d. If D>0, the radical-plane circle center is

C = c_1 + ((r_1^2-r_2^2+D)/(2D)) d,

and its squared radius is

rho^2 = r_1^2 - (r_1^2-r_2^2+D)^2/(4D).

Both C and rho^2 are rational. Their signs classify the real intersection exactly:
- rho^2>0: circle;
- rho^2=0: tangent point;
- rho^2<0: empty.
If D=0, equal radii mean coincident spheres; unequal radii mean concentric disjoint spheres.

## Demonstration fixture
For unit spheres centered at (0,0,0) and (1,0,0):

C=(1/2,0,0), rho^2=3/4.

The intersection circle lies in x=1/2 and y^2+z^2=3/4. It has real points in precisely the four strict Cartesian octants with positive x and independent signs of y,z:
(+++) , (++-) , (+-+) , (+--).

The code's sampled circle audit returns witnesses for these four octants. The algebraic circle data are **EXACT**; the current octant witnesses are **NUMERIC**, because the circle frame and angular samples use floating-point trigonometry. They are not yet a formal proof of octant occupancy.

## API
- `Sphere3(center, radius, name)`
- `sphere_intersection(a, b)`: exact pairwise classification and section data.
- `sample_circle_octants(section, samples=4096)`: numerical strict-octant witnesses for a nondegenerate real circle.
- `analyze_sphere_family(spheres, samples=4096)`: analyzes all unordered sphere pairs.

## Status and limitations
- **EXACT:** rational sphere inputs; radical-plane center; squared section radius; pairwise classification.
- **NUMERIC:** sampled real-octant witnesses.
- **OPEN:** certified real-octant existence predicates; exact real algebraic number coordinates; CAD/real-root isolation; triple and higher common intersections; full circle/ellipse projection and interactive rendering; non-Euclidean coefficient backends.
- This module is a demonstrator, not yet a complete CAD or a production computer algebra system.

## Reproducibility
Run `python -m pytest -q tests/test_sphere_family_real_demo.py`.
