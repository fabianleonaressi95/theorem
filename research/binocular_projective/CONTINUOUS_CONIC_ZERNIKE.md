# Continuous conic and field-dependent Zernike PSFs

This audit advances beyond isolated point markers. A dense ellipse is sampled as a continuous contour. Each contour sample is imaged with a monochromatic scalar Fraunhofer PSF. Three regimes are compared:
- ideal pupil;
- isoplanatic (same PSF throughout the field);
- synthetic non-isoplanatic field (defocus, astigmatism and coma vary with field position).

Six fixed contour landmarks are recovered with local intensity centroids. We report RMS landmark error, a normalized Pascal collinearity residual, and an algebraic conic-fit residual.

The purpose is not to claim that blur generically destroys Pascal. Instead, it tests how a specified finite-resolution detector and a deliberately spatially varying PSF affect recovered landmarks. Exact Pascal applies to exact points on an exact conic; measured residuals are operational and depend on sampling and detector.

Run:
- python scripts/audits/binocular_zernike_continuous_conic_audit.py
- python -m unittest tests.test_binocular_zernike_continuous_conic_audit -v

Limitations: synthetic ellipse, synthetic field variation, scalar monochromatic optics, centroid detector, no calibrated eye data, no Panum fit and no cortical model.
