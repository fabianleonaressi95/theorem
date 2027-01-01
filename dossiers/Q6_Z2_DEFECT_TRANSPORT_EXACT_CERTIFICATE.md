# Exact Z2 defect transport on cubical Q6

## Construction
Take the cubical complex [0,1]^6. Its 1-skeleton has 64 vertices and 192 edges; it has 240 square 2-faces. The graph cycle rank is 192-64+1=129. The full square-boundary matrix has rank 129 over F2, hence the full 2-skeleton has H1(F2)=0. A flat sign connection on every square therefore has trivial Wilson sign on every cycle.

Orient each edge from its coordinatewise lower endpoint to its upper endpoint. Put a(e*)=1 on the axis-0 edge from 000000 to 100000 and a(e)=0 on every other edge. Multiplicatively this is one edge with sign -1 and all other edges +1.

For a square q define curvature delta(a)(q) as the sum mod 2 of its four edge values. Exactly five squares have curvature 1: the five coordinate squares containing e*. Remove those five non-flat squares and retain the other 235, defining K_flat.

## Exact homology certificate
The retained square-boundary matrix has rank 128 over F2. Since the graph cycle rank is 129,
dim H1(K_flat;F2)=129-128=1.

An explicit generator is the six-edge loop
000000 -> 100000 -> 110000 -> 111000 -> 011000 -> 001000 -> 000000.
It traverses e* exactly once, so its Wilson holonomy is -1. Adding this loop to the retained square-boundary columns raises the rank from 128 to 129, independently proving that it is not a boundary in K_flat.

## Gauge and double cover
Under a vertex gauge g:V->F2, a transforms to a+delta(g). The script checks exactly that square curvature and the closed-loop holonomy are unchanged. The associated lifted graph has vertices (v,t), t in F2, and an edge e=(u,v) lifts from (u,t) to (v,t+a(e)). Its 128 vertices form one connected component, as expected from the nontrivial holonomy character.

## Epistemic status
- EXACT_CERTIFICATE: Q6 counts; five non-flat squares; rank 128 of retained square boundaries; H1 dimension 1; explicit generator with Wilson sign -1; gauge invariance; connected double cover.
- PROVED: for a finite cubical complex, flat Z2 edge connections are 1-cocycles; gauge classes are H1(K;F2). The associated double cover is connected exactly when the holonomy character has nontrivial image.
- OPEN: identifying this one-edge defect with the physical nematic Möbiuson core; selecting a canonical defect orbit compatible with Fano/Q6 symmetries; deriving the physical Pin lift; intertwining this local system with the previously constructed Q6 logical qubit and Majorana bilinears.

This is an existence certificate on the actual 64-state Q6, but the chosen edge singles out a direction and breaks most Q6 symmetries. It is not yet the canonical BBGN/Fano geometry or a microscopic model of the liquid-crystal experiment. Higher-dimensional cells can be retained only when all their square faces are retained; they do not change H1.

## Reproduction
Run: python tests/q6_z2_defect_transport.py
The script uses only the Python standard library and exact arithmetic over F2.
