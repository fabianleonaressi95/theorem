# T332 — Reduced quadratic obstruction locus at the M_T endpoint

**Epistemic status: EXACT_PROJECTIVE_SECOND_ORDER_LOCUS**, conditional on the T329–T331 ideal endpoint hinge model.

## Objective

T331 found a rank-three polarized quadratic obstruction on the full nine-dimensional endpoint kernel. Six kernel dimensions are global rigid motions. T332 removes those six directions by choosing three exact representatives that complete the global \(SE(3)\) mode space to \(\ker J\).

It then restricts the left-kernel-projected acceleration forcing to this three-dimensional internal tangent quotient. The resulting homogeneous quadratic equations are computed exactly over \(\mathbb Q\).

## Algebraic method

For internal coordinates \((x,y,z)\), write the projected obstruction as
\[
\mathcal O(x,y,z)=L\,Q(xv_1+yv_2+zv_3),
\]
where the rows of \(L\) span \(\ker J^\mathsf T\), and \(v_1,v_2,v_3\) complete the six global rigid modes to the nine-dimensional right kernel.

T332 computes the common zero locus using an exact Gröbner basis over \(\mathbb Q\). Since the equations are homogeneous quadratics, a zero-dimensional affine cone is necessarily just its vertex; equivalently, there are no nonzero projective internal directions satisfying the second-order conditions.

## Interpretation and limits

An empty projective zero locus would show that every nonzero internal infinitesimal direction fails the second-order acceleration compatibility test in this endpoint model. It would be a strong local obstruction to a twice-differentiable non-rigid mechanism curve through this particular endpoint configuration.

This remains a second-order statement. It does not classify higher-order singular curves with vanishing first derivative, establish a nonlinear configuration-space theorem, or connect \(M_T\) to \(M_O\) by a finite path.