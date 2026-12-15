# Audit 27 — Validazione train/test del quantizzatore Q6 da residui spettrali

## Domanda

La codifica PCA a tre bit per occhio dell'audit 26 mantiene la propria struttura su semi sintetici non usati per stimare il quantizzatore?

## Protocollo senza leakage

Il dataset contiene 702 condizioni binoculari appaiate (6 semi × 3 aperture × 3 baseline × 13 gusci), con due righe oculari per condizione.

- Training: semi 20261215, 20261216, 20261217 (351 condizioni).
- Test: semi 20261218, 20261219, 20261220 (351 condizioni).
- Per ogni riga si rimuove la tendenza affine in m=1,...,13, con una regressione deterministica per-riga.
- Media e deviazione standard delle 13 componenti residue sono stimate esclusivamente sul training.
- La PCA è stimata esclusivamente sulle righe oculari di training; il segno delle componenti è fissato dal loading di modulo massimo.
- Standardizzazione e base PCA sono congelate. Gli score e i bit del test sono calcolati senza riadattamento.

Per ciascun occhio i segni dei primi tre score danno uno stato 0,...,7; la coppia è codificata come q=8q_L+q_R. Nessuna etichetta Fibonacci/Zeckendorf entra nel fitting.

## Risultati

| Misura | Training | Test |
|---|---:|---:|
| Condizioni appaiate | 351 | 351 |
| Stati oculari occupati | 8/8 | 8/8 |
| Stati Q6 occupati | 16/64 | 16/64 |

La distanza di variazione totale tra le distribuzioni Q6 di training e test è **0.9002849** (0 = identiche; 1 = supporti disgiunti). La differenza è quindi molto elevata.

Nel test, per seme:
- 20261218: 6 stati Q6, 5 stati oculari complessivi;
- 20261219: 5 stati Q6, 4 stati oculari complessivi;
- 20261220: 8 stati Q6, 7 stati oculari complessivi.

Le distanze TV fra le distribuzioni dei tre singoli semi di test sono rispettivamente 0.8889, 0.5726 e 1.0000. Anche la composizione del test varia sensibilmente da seme a seme.

## Interpretazione

Il test conferma che il quantizzatore riesce a produrre tutti gli otto segni oculari nel training e nel test, ma non che la coppia occupi stabilmente lo spazio Q6. La copertura osservata resta 16/64 e la distribuzione fuori campione è molto diversa da quella di training.

Questo è un risultato **NUMERIC** per il modello sintetico e per questa singola partizione dei semi. Non è una prova universale di impossibilità: una diversa famiglia di feature, un'altra quantizzazione o un protocollo di campionamento diverso potrebbero comportarsi diversamente. Ma la specifica costruzione PCA dell'audit 26 non supera la validazione out-of-sample.

## Stato epistemico

| Affermazione | Stato |
|---|---|
| Separazione train/test per seme | **EXACT** rispetto al protocollo |
| Standardizzazione e PCA stimate solo sul training | **EXACT** rispetto al codice |
| Occupazione 16/64 nel test | **NUMERIC** |
| TV train/test = 0.9002849 | **NUMERIC** |
| Quantizzatore Q6 canonico dai residui spettrali | **OPEN** |
| Interpretazione fisiologica | **OPEN** |
| Preferenza Fibonacci/Zeckendorf | **NON TESTATA** |

## Riproduzione

`python3 scripts/audit_q6_spectral_residual_train_test.py`

Richiede NumPy e SciPy; genera `audits/Q6_SPECTRAL_RESIDUAL_Q6_TRAIN_TEST.json`.
