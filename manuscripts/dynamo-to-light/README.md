# Dynamo to Light manuscript package

This directory contains a theorem-led working manuscript connecting:

- electromagnetic induction and dynamos;
- Poynting energy balance and Joule heating;
- blackbody radiation and the ultraviolet catastrophe;
- spectral colourimetry;
- the gold-leaf electroscope and photoelectric effect;
- soap-bubble thin-film interference and Young–Laplace pressure;
- a carefully delimited DEC/FEEC/Q6 research programme.

## Main text

- [MAIN.md](MAIN.md)
- [FIGURES.md](FIGURES.md) — four original SVG schematics with captions.

## Scientific status

This is a research draft, not a peer-reviewed paper. Established physical laws are separated from model assumptions and proposed research tasks. The manuscript does not claim that Q6 has already produced new experimental predictions.

## Important distinctions preserved

1. Planck's blackbody derivation and Einstein's light-quantum hypothesis are related but historically distinct.
2. The ultraviolet catastrophe concerns the classical thermal-radiation spectrum; the photoelectric effect concerns light–matter energy transfer.
3. An electroscope detects net charge change; a vacuum photocell measures photocurrent and stopping potential.
4. Incandescent, LED, and soap-film colours arise from different physical mechanisms.
5. The soap-bubble pressure jump contains a factor of two relative to a single liquid interface because the bubble has two interfaces.
6. Q6 cochain nilpotency is a topological identity, not by itself a complete electromagnetic discretization or a physical prediction.

## Next validation steps

See the editorial checklist at the end of [MAIN.md](MAIN.md). In particular, verify primary-source bibliographic details, add reproducible numerical plots, and validate any proposed DEC/FEEC implementation before making claims about convergence or predictive performance.

## Reproducible reference calculations

The standard-library implementation is in `scripts/reproduce_models.py`. From the repository root:

```bash
python manuscripts/dynamo-to-light/scripts/reproduce_models.py
```

This writes three CSV tables to `data/dynamo_to_light/`:

- `blackbody_spectra.csv`: Planck and Rayleigh–Jeans spectral energy densities at the selected temperature;
- `photoelectric_stopping.csv`: photon energy and ideal stopping voltage versus wavelength;
- `soap_film_reflectance.csv`: normal-incidence single-layer Fresnel reflectance for several film thicknesses.

The default illustrative parameters are 3000 K for the radiation curves, a 2.2 eV work function for the photoelectric table, and a lossless film with refractive index 1.33 between air media. They are explicitly modelling choices, not universal material constants.

Run the unit tests from the repository root with:

```bash
python -m unittest discover -s manuscripts/dynamo-to-light/tests -v
```

The tests cover the Rayleigh–Jeans low-frequency limit, finite Planck values in the Wien tail, the one-photon threshold/stopping-voltage relation, and basic physical bounds of the thin-film reflectance. They do not validate experimental accuracy, dispersion, absorption, oblique incidence, polarization, finite detector bandwidth, or a full electrodynamic device model.
