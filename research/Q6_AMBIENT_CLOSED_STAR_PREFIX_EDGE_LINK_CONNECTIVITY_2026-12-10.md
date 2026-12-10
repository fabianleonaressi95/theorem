# Q6 Track B — ambient edge-link connectivity screen

**Status: COMPUTATIONAL SCREEN ADDED; CI PENDING.** This is a necessary-condition audit, not a PL recognition theorem.

For the ambient candidate
\[
A_r=\bigcup_{v\in W_r}\operatorname{st}_M(v),
\]
and an ambient edge \(e\), the facets of its link are
\[
\operatorname{lk}_{A_r}(e)^{(4)}=
\{F\setminus e: F\text{ an ambient 6-facet},\ e\subset F,F\cap W_r\ne\varnothing\}.
\]
Each such link, when nonempty and when \(A_r\) is a PL 6-manifold with boundary, must be a PL 4-ball or PL 4-sphere. In particular its facet dual graph must be connected.

The audit buckets each link facet by the first rank of a \(\Gamma\)-vertex in its ambient facet and activates it incrementally as \(r\) runs from 1 through 304. It joins two 4-facets whenever they share a 3-face. It reports the first disconnected edge link, if any, and the maximum number of dual components.

This is strictly a necessary-condition screen. Passing it does **not** show that any link is a PL ball or sphere; it does not yet test all lower-dimensional links; and it does not prove that the naive ambient candidate equals the required relative regular neighbourhood \(U\) or satisfies the literal star identity, boundary-trace, terminal-link, or homology gates.
