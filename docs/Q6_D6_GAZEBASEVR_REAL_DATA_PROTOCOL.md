# Q6 D6 — GazeBaseVR real-data ingestion protocol

## Dataset selected

**GazeBaseVR** (Lohr, Aziz, Friedman & Komogortsev, *Scientific Data* 10, 177, 2023), DOI [10.1038/s41597-023-02075-5](https://doi.org/10.1038/s41597-023-02075-5). The data repository is [Figshare 10.6084/m9.figshare.21308391](https://doi.org/10.6084/m9.figshare.21308391), released under CC BY 4.0. It contains binocular gaze recordings at 250 Hz from 407 participants, including a dedicated vergence (VRG) task.

The VRG task alternates a fixation target between approximately 0.4433 m and 0.3543 m. The data descriptor reports ideal vergence of approximately 8 and 10 degrees under an assumed 62 mm interocular distance. This makes VRG a more direct first external test than free-viewing fixation datasets.

## Ingestion

The reader src/q6_gazebasevr.py reads only documented VRG CSV fields:

- n: timestamp in ms;
- lx, ly, rx, ry: left/right gaze angles in degrees of visual angle;
- zT: stimulus depth in metres;
- clx, cly, clz, crx, cry, crz: left/right eye-ball centre coordinates in metres.

The reader converts degrees to radians, computes the measured angular disparity vector (right minus left), encodes each sample in Q6 using the existing canonical zone convention, and computes a geometric stimulus-vergence reference from the measured interocular distance and target depth. Invalid/nonfinite rows are counted and excluded. No automatic download is performed; data remain in the user's local environment.

Run:

    python scripts/audit_q6_d6_gazebasevr_ingestion.py --data-dir /path/to/GazeBaseVR/data

## Analysis plan after ingestion

1. Use only VRG recordings for the primary vergence analysis; keep participant and recording groups intact in every split.
2. Keep the 1+7+7+49 partition unchanged. Do not assign a physiological meaning to the 49 mixed states.
3. Derive time-window features from the two eye channels and retain the continuous angular measurements; Q6 labels are not a substitute for the signal.
4. Predict the experimental target depth / geometric stimulus reference, not subjective perceived depth. The dataset does not provide a psychophysical report of fusion or perceived depth.
5. Compare nested models: geometry-only, geometry + sheaf residual, and geometry + sheaf residual + Forman. Fit all preprocessing and operators on training participants only; tune on validation participants; report held-out participant-level results and clustered bootstrap intervals.
6. Include left-only, right-only, binocular, and shuffled-eye controls. Report missingness, calibration quality limits, and performance by recording/session before any pooled estimate.
7. Only claim incremental Forman information if the participant-level held-out contrast is robust and its interval excludes zero. Otherwise report no resolved increment.

## Epistemic status

The current code is a **real-data ingestion and quality audit**, not a completed real-data benchmark. It does not download the dataset, fit a model, establish clinical fusion classes, estimate Panum's area, or validate a biological mechanism. GazeBaseVR is a VR eye-tracking cohort of college-aged participants; its apparatus and task do not represent all natural binocular viewing conditions.

## References

- Lohr et al. (2023), *GazeBaseVR, a large-scale, longitudinal, binocular eye-tracking dataset collected in virtual reality*, Scientific Data 10, 177. [Article](https://doi.org/10.1038/s41597-023-02075-5).
- [GazeBaseVR data repository](https://doi.org/10.6084/m9.figshare.21308391).
