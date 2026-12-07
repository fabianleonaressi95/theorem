# T171 — Covariance-Mediated Barycentric Response Law

**Status:** PROVED — exact finite-dimensional identities under the hypotheses stated below. The application to the 42-landmark Jitterbug continuation is a separate numerical task and is not certified by this theorem.

**Scope:** This theorem formalizes the response of a weighted landmark barycentre to an exponential tilt. It is independent of any particular polyhedron or mechanism. T170 supplies one geometric application; T171 records the general mathematical statement.

## 1. Finite landmark ensemble

Let \(v_1,\ldots,v_N\in\mathbb R^d\), let baseline weights \(a_i>0\), and let scalar potentials \(\phi_i\in\mathbb R\). For \(\tau\in\mathbb R\), define
\[
Z(\tau)=\sum_{i=1}^N a_i e^{\tau\phi_i},\qquad
p_i(\tau)=\frac{a_i e^{\tau\phi_i}}{Z(\tau)}.
\]
Then \(p_i>0\) and \(\sum_i p_i=1\). Define the weighted barycentre and covariance tensor by
\[
c(\tau)=\sum_i p_i(\tau)v_i,
\qquad
\Sigma(\tau)=\sum_i p_i(\tau)(v_i-c)(v_i-c)^T.
\]
For a vector-valued random variable \(v\) and scalar random variable \(\phi\), use
\[
\operatorname{Cov}_p(v,\phi)
=\mathbb E_p[(v-\mathbb E_pv)(\phi-\mathbb E_p\phi)].
\]

## 2. Theorem: covariance-mediated response

For every \(\tau\in\mathbb R\),
\[
\boxed{\frac{dc}{d\tau}=\operatorname{Cov}_{p(\tau)}(v,\phi).}
\]
If the potential is affine on the landmark set,
\[
\phi_i=g^Tv_i+\phi_0,\qquad g\in\mathbb R^d,
\]
then
\[
\boxed{\frac{dc}{d\tau}=\Sigma(\tau)g.}
\]

### Proof

Differentiating the normalized weights yields
\[
p_i'=p_i\left(\phi_i-\sum_jp_j\phi_j\right).
\]
Consequently,
\[
\begin{aligned}
c'
&=\sum_i p_i'v_i\\
&=\sum_i p_iv_i\phi_i
 -\left(\sum_i p_iv_i\right)\left(\sum_jp_j\phi_j\right)\\
&=\mathbb E_p[v\phi]-\mathbb E_p[v]\mathbb E_p[\phi]
=\operatorname{Cov}_p(v,\phi).
\end{aligned}
\]
For affine \(\phi_i=g^Tv_i+\phi_0\), the constant cancels and
\[
c'=\sum_i p_i(v_i-c)\,g^T(v_i-c)
=\left[\sum_i p_i(v_i-c)(v_i-c)^T\right]g
=\Sigma g.
\]
This proves both identities. \(\square\)

## 3. Equivalent log-partition formulation

For \(\theta\in\mathbb R^d\), define
\[
\Psi(\theta)=\log\sum_i a_i e^{\theta^Tv_i},
\qquad
p_i(\theta)=\frac{a_i e^{\theta^Tv_i}}{\sum_j a_j e^{\theta^Tv_j}}.
\]
Then direct differentiation gives
\[
\boxed{\nabla_\theta\Psi(\theta)=c(\theta),\qquad
\nabla_\theta^2\Psi(\theta)=\Sigma(\theta).}
\]
Thus \(\Psi\) is convex because \(\Sigma\) is positive semidefinite. The barycentre is the gradient of the log-partition function, and its differential susceptibility is the covariance tensor.

## 4. Consequences

**(i) Positive directional response.** For affine tilt,
\[
g^Tc'=g^T\Sigma g
=\operatorname{Var}_p(g^Tv)\geq0.
\]
Equality holds exactly when \(g^Tv_i\) is constant on the support of \(p\) (here every landmark is in the support because \(a_i>0\)).

**(ii) Anisotropy.** In general \(\Sigma g\) is not parallel to \(g\). The eigendirections of \(\Sigma\) are the principal response directions; eigenvalues quantify the response along them. If \(\Sigma\) is singular, directions in its kernel produce no first-order barycentric displacement.

**(iii) Diameter bound.** With \(D=\max_{i,j}\|v_i-v_j\|\), the covariance operator satisfies
\[
\|\Sigma\|_{\mathrm{op}}\leq D^2/4,
\qquad
\|c'\|\leq (D^2/4)\|g\|.
\]
Indeed, for every unit vector \(u\), \(u^T\Sigma u=\operatorname{Var}_p(u^Tv)\); the scalar values \(u^Tv_i\) lie in an interval of length at most \(D\), and the variance of a variable in an interval of length \(D\) is at most \(D^2/4\).

## 5. Moving landmarks and configuration dependence

Let \(q=(q^1,\ldots,q^m)\) be a configuration parameter and let \(v_i=v_i(q)\), \(a_i=a_i(q)>0\), and \(\phi_i=\phi_i(q)\). For fixed \(\tau\), set
\[
p_i(q,\tau)=
\frac{a_i(q)e^{\tau\phi_i(q)}}{\sum_j a_j(q)e^{\tau\phi_j(q)}},
\qquad c(q,\tau)=\sum_i p_i(q,\tau)v_i(q).
\]
Then
\[
\boxed{
\frac{\partial c}{\partial q^\alpha}
=\mathbb E_p\!\left[\frac{\partial v}{\partial q^\alpha}\right]
+\operatorname{Cov}_p\!\left(
v,\frac{\partial\log a}{\partial q^\alpha}
+\tau\frac{\partial\phi}{\partial q^\alpha}
\right).
}
\]
This follows by differentiating the normalized weights:
\[
\partial_\alpha p_i
=p_i\left[
\partial_\alpha\log a_i+\tau\partial_\alpha\phi_i
-\mathbb E_p(\partial_\alpha\log a+\tau\partial_\alpha\phi)
\right].
\]
If the baseline weights are independent of \(q\), the \(\partial_\alpha\log a_i\) term vanishes. If, in addition, \(\phi_i\) is independent of \(q\), the barycentre derivative is simply the weighted mean of the landmark velocities.

The partial derivative with respect to the tilt parameter at fixed geometry remains
\[
\left.\partial_\tau c\right|_q
=\operatorname{Cov}_{p(q,\tau)}(v,\phi);
\]
for an affine potential \(\phi_i=g^Tv_i(q)+\phi_0\), it is \(\Sigma(q,\tau)g\).

## 6. Geometric interpretation and Jitterbug protocol

For a landmark family sampled along a kinematic branch \(q\mapsto v_i(q)\), the covariance tensor is the instantaneous statistical-geometric susceptibility of the weighted barycentre to an affine potential. Its principal axes and eigenvalues can be tracked alongside the face metric and strain. For the extended Jitterbug, one may evaluate this separately on the 6 support vertices, 12 edge midpoints, 24 Cardan points, or on each face-specific landmark subset; these are distinct ensembles and must not be silently mixed.

A reproducible branch audit should record, at each continuation step:
1. the landmark subset and its baseline weights;
2. the potential and gradient convention;
3. the barycentre \(c(q,\tau)\);
4. the covariance eigenvalues/eigenvectors;
5. the direct finite-difference derivative of \(c\) in \(\tau\) and its discrepancy from \(\Sigma g\);
6. the kinematic configuration parameter separately from physical time.

The pseudo-arclength continuation parameter is not physical time. This static response identity alone does not define a Green–Kubo transport coefficient or a Liouvillian generator.

## 7. Epistemic status and open extensions

- **PROVED:** finite-ensemble covariance identity, affine-gradient specialization, log-partition Hessian identity, convexity, directional positivity, diameter bound, and moving-landmark/configuration derivative.
- **NUMERICALLY VERIFIABLE:** evaluation on the 42-landmark branch and facewise subsets, including covariance spectra and finite-difference checks.
- **OPEN:** any claimed constitutive law relating this covariance to mechanical stress, viscosity, Green–Kubo transport, or a continuum limit. Such claims require an independently specified dynamics, observable, invariant/stationary measure, and limiting procedure.

## 8. References and relation to existing results

The exponential-family identities are standard consequences of differentiating a log-partition function. The contribution recorded here is their explicit formulation as a landmark-barycentre response law, together with the moving-configuration derivative and a protocol for the extended Jitterbug landmark classes. T170 records the octahedral support geometry and its particular applications; T171 states the general finite-dimensional theorem and does not claim priority for exponential-family covariance identities.


## 9. Reproducibility

The analytic identities above are proved directly; the following files provide numerical regression checks for the finite-dimensional formulas and their moving-configuration implementation:

- Audit: `scripts/audit_t171_covariance_barycentric_response.py`
- Tests: `tests/test_t171_covariance_barycentric_response.py`
