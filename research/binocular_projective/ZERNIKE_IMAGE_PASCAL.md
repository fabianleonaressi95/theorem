# Zernike PSF -> image localization -> Pascal residual

This audit adds the missing image-formation bridge to the ideal binocular conic construction.

For each eye, six ordered points on a 3D circle are centrally projected. A monochromatic scalar Fraunhofer PSF is computed from a circular pupil with Zernike phase coefficients (in waves). The PSF is normalized, used as a compact convolution kernel on six isolated point markers, and each marker is localized by a fixed-window intensity centroid.

Reported quantities:
- ideal projected Pascal collinearity residual;
- RMS displacement of local image centroids from ideal point locations;
- Pascal residual computed from those centroids.

Interpretation limits:
- The six markers are samples on a conic, not a recovered continuous contour.
- The centroid detector is an operational proxy and depends on sampling and window size.
- This is not a retinal anatomy model, a psychophysical Panum model, or a cortical correspondence model.
- Blur alone need not violate Pascal: projective incidence concerns point correspondences, while PSFs describe image intensities. The experiment measures one specified localization procedure.

Run:
- python scripts/audits/binocular_zernike_image_pascal_audit.py
- python -m unittest tests.test_binocular_zernike_image_pascal_audit -v
