# Industrial hysteresis: public experimental datasets and validation protocol

Status: **dataset candidates identified; no experimental fit or validation claim is made yet**.

This registry separates (i) measured actuator data, (ii) measured magnetic material data, and (iii) synthetic model checks. Raw data are not copied into the repository until the file schema, licence, attribution and preprocessing are checked.

## Priority A — actuator experiments

### Soft pneumatic actuators (Zenodo)

- Record: https://doi.org/10.5281/zenodo.15584329
- Landing page: https://zenodo.org/records/15584329
- Dataset file: `data.csv` (10.4 MB; MD5 listed by Zenodo: `654c05be81fa60391e4b481787c320d3`)
- Licence: CC BY 4.0.
- Description: dataset accompanying an experimental review of hysteresis models for soft pneumatic actuators.
- Intended use: identify input/output channels, group experiments by actuator and loading protocol, reconstruct pressure–displacement and, where present, force loops. Compare Preisach, Prandtl–Ishlinskii and Bouc–Wen only on identical train/test splits.
- Gate before fitting: inspect CSV header, units, missing values, sample ordering, cycle boundaries and whether repeated trials are independent. Do not treat review-derived or simulated columns as measurements without checking the data dictionary.

## Priority B — piezoelectric actuator benchmark

### Piezoelectric micromanipulator dataset (Data in Brief, 2020)

- Article / data description: https://doi.org/10.1016/j.dib.2020.105175
- Open article: https://pmc.ncbi.nlm.nih.gov/articles/PMC6997478/
- Licence of article: CC BY 4.0; confirm the supplementary-data terms before redistributing the archive.
- Two input/output experiments are described: 150 V, 1 Hz and 5 V, 300 Hz. The CSV files contain time, displacement and voltage; the 150 V / 1 Hz record has 50,001 samples and the 5 V / 300 Hz record has 200,001 samples. The article notes drift in the high-rate record and an initial transient in the other record.
- Intended use: rate/amplitude generalization test for PI/Preisach/Bouc–Wen and dynamic residual analysis. Preserve the authors' stated preprocessing and compare both raw and corrected data.

### Piezoelectric actuator Preisach identification dataset (Mendeley Data)

- Record: https://doi.org/10.17632/kzf668wggx.9
- Landing page: https://data.mendeley.com/datasets/kzf668wggx/9
- Description: measured voltage/displacement experiments over 0–5 V, including sinusoidal and triangular excitation files and identified Preisach density data.
- Licence shown by the repository: CC BY-NC 3.0. This is suitable for research comparison subject to attribution and non-commercial restrictions; it is not automatically suitable for commercial product training or redistribution.
- Intended use: independent Preisach baseline and frequency/amplitude comparisons.

## Magnetic material datasets for Jiles–Atherton

### INRIM first magnetization curves

- Record: https://zenodo.org/records/10725890
- Dataset describes measured H, B and J curves for multiple ferromagnetic materials.
- Intended use: first-magnetization / anhysteretic-curve checks and material-unit consistency. It is not, by itself, a closed-loop validation set for hysteresis loss.

### EMPIR HEFMAG Hysteresis Loops Dataset (main record)

- **Correct primary dataset DOI:** https://doi.org/10.5281/zenodo.5910892
- HEFMAG's official project site explicitly lists `Hysteresis Loops Dataset: DOI: 10.5281/zenodo.5910892`.
- The official HEFMAG project page lists this DOI as its `Hysteresis Loops Dataset` (page section WP1). This verifies the project-to-DOI association, but **does not verify the Zenodo record's current metadata or contents**.
- Retrieval checkpoint (2026-11-09): the official project page is readable and explicitly names DOI `10.5281/zenodo.5910892`; however, the Zenodo record/API and DOI landing page could not be retrieved in this execution environment. Consequently the version, files, checksums, licence, units, frequency, temperature, specimen geometry and loop segmentation remain **unverified**. No fitting or experimental-validation claim is made. Do not treat the separate 5910893 sample archive as a substitute for the primary record.

### EMPIR HEFMAG NO/GO steel-sheet sample loops (separate record)

- Record: https://doi.org/10.5281/zenodo.5910893
- Landing page: https://zenodo.org/records/5910893
- File: `EMPIR 19ENG06 HEFMAG dataset loops NO and GO.zip` (318.9 kB; Zenodo MD5 `2ae32cfbcf0841e4a320d0adaf4e6355`).
- Description: a sample archive of measured hysteresis loops for non-oriented and grain-oriented FeSi steel; it is **not** the primary HEFMAG Hysteresis Loops Dataset DOI.
- Rights: Zenodo's record leaves the Rights/License field blank. Do not redistribute or commit the archive until the rights are clarified with the depositor; access for analysis is distinct from redistribution permission.
- Intended use: supplementary sample-loop inspection after checking units, waveform, frequency, sample metadata and loop segmentation.

### Magnetic powders / magnetorheological elastomers

- Record: https://doi.org/10.5281/zenodo.17053338
- Landing page: https://zenodo.org/records/17053338
- File: `Hysteresis_datasets.xlsx` (721.3 kB; Zenodo MD5 `f2284f438b4d54282ae893dec4697a29`).
- Description: measured JH/BH hysteresis data for 50 wt% magnetorheological elastomers filled with carbonyl iron (SQ/HS), Fe85Si15, NdFeB, strontium ferrite, Fe3O4 or Fe2O3.
- Rights: Zenodo's record leaves the Rights/License field blank. A third-party catalog reports CC BY 4.0, but that is not treated here as a substitute for the depositor's licence metadata. Clarify rights before redistribution.
- Intended use: exploratory material comparison; inspect worksheet schema, units, sample geometry and measurement conditions before fitting.

## Required validation protocol

1. **Data audit:** preserve source files; record DOI, version, checksum, licence, units, sampling rate, channels, missing values and preprocessing.
2. **Cycle segmentation:** identify full and minor loops from measured input reversals; do not close open trajectories artificially for fitting.
3. **Leakage prevention:** split by complete cycle / trial / specimen, never random individual samples across the same loop.
4. **Baselines:** PI, Preisach and Bouc–Wen for actuator displacement/force; Jiles–Atherton for magnetic M(H) or B(H) loops. Do not compare models across incompatible physical output variables.
5. **Metrics:** held-out RMSE/normalized RMSE, loop-area error, branch-separation error, reversal-point error and rate dependence where the protocol supports it.
6. **Uncertainty:** report parameter identifiability, sensitivity to initialization, confidence intervals across independent trials and convergence under time-step / discretization refinement.
7. **Industrial relevance:** report cycle energy loss, repeatability, drift, temperature/rate dependence and control implications. A successful synthetic test is not experimental validation; a good fit to one public dataset is not industrial qualification.

## Current implementation boundary

The repository contains reference implementations of Preisach, Prandtl–Ishlinskii and Bouc–Wen, plus a scalar quasi-static Jiles–Atherton simulator and fitting routine in `models/constitutive_hysteresis.py` and `scripts/audit_hysteresis_dataset.py`. The committed `data/Hysteresis_datasets.xlsx` workbook (Zenodo 17053338; byte size and MD5 checked against the record) has been audited by GitHub Actions run [42653094685](https://github.com/fabianleonaressi95/theorem/actions/runs/42653094685): seven material sheets, one complete measured loop per material, and seven in-sample JA calibrations. These are calibration results, **not held-out validation**; one loop per material cannot support leave-one-loop-out validation. The repository also contains local identifiability and antipodal-symmetry diagnostics, but full practical identifiability and Anti-Twin symmetry are not established. No dynamic-loss fit, industrial performance, cost reduction or actuator-lifetime claim is made.


## Additional measured-loop sources recovered — 2026-12-03

The following public records were located after the initial registry checkpoint. They are external candidates; no raw archive is copied into this repository and no fit result is claimed until the archive bytes, schema, licence and measurement metadata are inspected.

### Experimental non-standard dynamic hysteresis loops (FeSi)

- Record: https://doi.org/10.5281/zenodo.17579041 (version v1; published 2025-11-11).
- Authors: Clémentine Delaunay, Luigi Solimene, Olivier de la Barrière, Carlo Stefano Ragusa.
- Files listed by Zenodo: DatasetCover.pdf (MD5 6e714ca971baa3d93031003dba06c7f2), Ring20_Dataset_Txt.zip (328.0 MB; MD5 b37ee99b7e4f57e0efc8ba12245cf166), and Ring35_Dataset_Txt.zip (267.5 MB; MD5 026d6bc932667b6522032bad008d4ce0). Total record size 595.9 MB.
- Source description: measured loops on two non-oriented FeSi samples (thick and thin), including sinusoidal conditions, explicitly quasi-static conditions, DC bias and PWM-like excitation.
- Intended use: the explicitly quasi-static subset is a candidate for scalar quasi-static Jiles–Atherton calibration and, only if independent repeated loops/specimens exist, held-out validation. PWM/DC-biased/dynamic records must be treated separately; a quasi-static JA fit cannot be presented as a dynamic-loss model.
- Not yet verified: file-level schema, units, sample/condition map, number of independent loops, temperature, waveform details, full checksum verification and the record's data licence. Do not redistribute or add the 595.9 MB archives to Git until these are checked.

### HEFMAG amorphous / nanocrystalline ribbons — measured loss and complex permeability

- Record: https://doi.org/10.5281/zenodo.8292861 (version 1.0.0; published 2023-08-28).
- Files: PDF (463.4 kB; MD5 af3119dde10beb38c269b0f6b4a575f9) and EMPIR 19ENG06 HEFMAG dataset Co67 & Fmet.zip (120.1 kB; MD5 55c4daeee6e8c25e5cac672f73696c7b).
- Source description: measured magnetic losses and complex permeability on transverse-field-annealed Co-based amorphous alloys and nanocrystalline Finemet-type ribbons, using fluxmetric and transmission-line methods from DC to high frequency.
- Intended use: separate loss/permeability benchmark and possible source for a later dynamic-loss audit. Do not assume it is a directly usable quasi-static major-loop dataset until the ZIP and paper are inspected. Its record-level licence is not established by the retrieved landing-page metadata; verify before redistribution.

### Status of the original HEFMAG loop records

- The official HEFMAG project page continues to identify 10.5281/zenodo.5910892 as the primary “Hysteresis Loops Dataset”; its direct Zenodo record metadata/files were not retrievable in this audit. Preserve this as the primary target and do not substitute another record under that DOI.
- 10.5281/zenodo.5910893 remains a distinct NO/GO sample-loop archive (318.9 kB; MD5 2ae32cfbcf0841e4a320d0adaf4e6355); its Zenodo Rights/License field is blank, so no redistribution is authorised by the evidence currently recorded.

### Execution gate

1. Download candidate archives directly from their record pages and verify the published MD5 values before parsing.
2. Inspect the cover/data dictionary and raw file headers; record per-file units, sample identity, temperature, excitation waveform, frequency and cycle count.
3. Keep data partitions by specimen and excitation condition. A held-out loop is independent only if it is not a segment or resampling of a training loop from the same raw trace.
4. Run scalar quasi-static JA only on explicitly quasi-static loops. Evaluate dynamic records with separately specified dynamic models and physical inputs.
5. Keep the existing 17053338 workbook result classified as one complete loop per material and in-sample calibration only. The new FeSi record is a candidate source, not yet a completed held-out validation.
