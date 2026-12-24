# Automated Einstein-tensor and NEC action

**Status before CI:** implementation and regression gates committed; scientific verdict remains conditional on the Action result.

The dedicated workflow `.github/workflows/psu-antitwin-einstein-nec.yml` runs on relevant pushes to `main` and by manual dispatch. It installs SymPy, evaluates the throat Einstein tensor for (J_0=0,0.1,0.25,0.5), writes a JSON artifact, and runs regression tests.

The regression suite checks:
- symmetry of the coordinate Einstein tensor;
- the (J_0=0) Ellis limit (G_{\hat a\hat b}k_r^{\hat a}k_r^{\hat b}=-2/r_0^2);
- vanishing azimuthal null contraction in the static limit;
- finiteness of the throat-frame tensor for nonzero rotation.

The workflow artifact is named `psu-antitwin-einstein-nec`. These checks validate the implemented geometry and selected null directions only. They do not prove the NEC for all null vectors, solve a matter model, or establish the Frolov–Zelnikov nonlocal field equations.
