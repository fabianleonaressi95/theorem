# Q6 S6: hereditary octavian métro existence

**Status:** PROVED — Adiprasito's Proposition 7.1 applies to the explicit Q6 S6 and its 2-dimensional republic; the octavian acyclicity conditions imply the §9.3 ambient injections.

**Date:** 2026-12-10

**Scope:** this is an abstract existence theorem. It does not construct a particular finite triangulation of the métro (U), export its chain maps, or compute the Artinian Lefschetz maps.

## 1. Data and dimensions

Let (Sigma=Delta_6) be the combinatorial 6-sphere constructed as the suspension of the recursively face-centred boundary triangulation of the 6-cube. Let (GammasubsetSigma) be the 304-vertex face-centre republic. The repository's exact republic audit establishes that (Gamma) is a 2-dimensional subcomplex of (Sigma).

Set
[
d=7,qquad k=3.
]
Then
[
dimGamma=2=k-1,qquad k=3le rac{7}{2}=rac d2.
]
The ambient sphere is a combinatorial rational homology sphere realized in (mathbb R^7), so the hypotheses of Adiprasito's Proposition 7.1 hold.

## 2. Application of Proposition 7.1

Adiprasito, Proposition 7.1, states that if (Sigma) is a combinatorial rational homology sphere of dimension (d-1), and (Gamma) is a subcomplex of dimension (k-1) with (kle d/2), then there exists, up to subdivision of (Sigma), a hereditary octavian railway (U) with tabula (DeltasupsetGamma). The proposition also gives the degree-(k) envelope property for (Gamma).

All numerical hypotheses have just been checked for the Q6 pair ((Sigma,Gamma)). Therefore such a hereditary octavian railway exists for the Q6 S6 target.

## 3. Why the octavian conditions imply the §9.3 injections

For (k=3), the octavian conditions (5) and (6) require, for every relevant initial segment, that the neighbourhood piece (N_{W'}U) and its complementary manifold piece in (U) are ((k-2)=1)-acyclic rational manifolds. In reduced-homology terms, each is connected and has
[
H_1(-;mathbb Q)=0.
]

The ambient manifold is (Sigmacong S^6), hence
[
H_0(Sigma;mathbb Q)congmathbb Q,qquad H_1(Sigma;mathbb Q)=0.
]
For either 1-acyclic piece (X), the inclusion (XhookrightarrowSigma) induces:
- an injection on (H_0), because (X) and (Sigma) are connected;
- an injection on (H_1), because (H_1(X;mathbb Q)=H_1(Sigma;mathbb Q)=0).

Thus the two ambient homology-injectivity conditions (5′) and (6′) of §9.3 hold through degree (k-2=1). Conditions (1)–(3) and the hereditary property are already part of the railway supplied by Proposition 7.1. Consequently, its codimension-zero neighbourhood is a §9.3 métro for the Q6 S6 target.

The full railway also supplies Condition (4), the degree-(k) envelope identity. This is stronger than the list of conditions explicitly used in the §9.3 métro definition, which names (1)–(3), (5′), and (6′).

## 4. Exact logical boundary

This proposition-level argument proves **existence**, not an explicit finite witness. It does not provide:
1. a concrete subdivision and facet list for (U);
2. the actual star-union identities and strong deformation retractions for every prefix;
3. explicit boundary and terminal-link neighbourhood triangulations;
4. exported chain maps for the inclusions in (5′)–(6′);
5. quotient bases, multiplication matrices, biased pairings, or the S6 Lefschetz determinants.

The repository's prefix/suffix and local-link audits remain useful as a route to an explicit witness, but they are not needed to establish the abstract existence implication above. They must not be described as if they were the explicit (U).

## 5. Primary source

Karim Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, Proposition 7.1 and §7.1 (railways and octavian conditions), together with §9.3 (manifold métros and conditions (5′)–(6′)):
- [arXiv:1812.10454](https://arxiv.org/abs/1812.10454)
- [Author's PDF](https://webusers.imj-prg.fr/~karim.adiprasito/bpa.pdf)
