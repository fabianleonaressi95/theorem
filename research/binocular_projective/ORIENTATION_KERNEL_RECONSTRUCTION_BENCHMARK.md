# Binocular reconstruction benchmark: four-angle geometry and orientation-kernel regularization

## Purpose

This is the first controlled numerical benchmark after the common/differential rank audit. It compares:

A. disparity-only information at fixation;
B. calibrated triangulation from the four angular measurements (left/right azimuth and elevation);
C. the same four measurements followed by an orientation-dependent graph regularizer inspired by cortical association fields.

All models share the same synthetic scene and noisy angular observations. Model C receives no additional geometric measurements.

## Synthetic scene and camera model

The eye centers are C_L=(-a,0,0), C_R=(a,0,0). A tilted planar ellipse is sampled as

X(t) = (A cos t, B cos(tilt) sin t, z0 + B sin(tilt) sin t).

Its depth varies with t, so a single fronto-parallel plane homography is not silently assumed. Each point is projected into the two angular charts and independent zero-mean Gaussian angular noise is added.

The four angular observations are triangulated by finding the closest points on the two measured rays and taking their midpoint. Model A is not assigned an artificial 3-D reconstruction: at fixation its disparity Jacobian has rank one, so a three-coordinate local reconstruction is not identifiable from disparity alone.

## Orientation-kernel surrogate

Model C smooths the triangulated 3-D points over the known cyclic predecessor/successor graph of the sampled conic. Edge weights combine:
- proximity in the left and right angular images;
- compatibility of tangent orientations, treated as unoriented line fields (modulo pi).

This is explicitly a Citti-Sarti-inspired graph surrogate. It is not the original Citti-Sarti functional, Fokker-Planck operator, or a learned cortical kernel. The cyclic adjacency is supplied to the benchmark, so the experiment tests denoising/regularization, not blind correspondence discovery.

## Metrics

For models B and C, report the 3-D root-mean-square reconstruction error against the synthetic ground truth, averaged over deterministic noise seeds. The relative change is (RMSE_C - RMSE_B)/RMSE_B; negative values mean the regularizer improves this particular synthetic reconstruction, positive values mean it worsens it.

The result is parameter-dependent. Smoothing may reduce noise but bias curvature or depth transitions; a single favorable setting is not evidence of universal benefit. The benchmark reports per-seed errors as well as their mean.

## Reproducibility

Run:
```bash
python -m scripts.audits.binocular_orientation_kernel_benchmark --seeds 20 --points 64 --baseline 0.12 --fixation 4.0 --noise 0.0005
pytest -q tests/test_binocular_orientation_kernel_benchmark.py
```

## Epistemic status

- PROVED_ANALYTICALLY: disparity-only rank 1 and four-angle rank 3 at the fixation point, under the symmetric calibrated model.
- NUMERIC_SYNTHETIC: stereo reconstruction and kernel-regularized reconstruction errors for the specified scene/noise/seed configuration.
- OPEN: blind correspondence matching with unknown point order; comparison against the full original Citti-Sarti model; robustness to occlusion, outliers, eye asymmetry, calibration error and non-conic scenes; physiological calibration.
