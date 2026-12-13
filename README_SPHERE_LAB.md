# Sphere Lab — prototipo web

Applicazione Streamlit per esplorare:
- intersezioni esatte a coppie di sfere con centri e raggi razionali;
- classificazione circle / tangent / empty / coincident / concentric_disjoint;
- testimoni numerici di ottanti stretti e rendering 3D;
- gusci radiali razionali e spettro di area LQG simbolico;
- fuzzy sphere spin-j, audit numerici e spettri.

## Avvio locale

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Pubblicazione gratuita

1. Aprire https://share.streamlit.io/ e collegare GitHub.
2. Selezionare il repository `fabianleonaressi95/theorem` e il branch `sphere-streamlit-prototype`.
3. Impostare il file principale su `app.py`.
4. Premere Deploy.

## Contratto scientifico

- **EXACT**: input razionali, classificazione delle sezioni di due sfere, centro/normale/raggio al quadrato, gusci radiali e coefficienti simbolici.
- **NUMERIC**: superfici 3D, testimoni di ottanti campionati, matrici fuzzy e audit floating-point.
- **CONDITIONAL**: interpretazione fisica dello spettro di area LQG.
- **OPEN**: intersezioni simultanee triple e superiori collegate all'interfaccia, CAD/isolamento certificato di radici reali, certificazione esaustiva degli ottanti, backend non archimedei e deployment con calcolo persistente.

I testimoni campionati non sono certificati esaustivi. Il modello fuzzy è una discretizzazione operatoriale finito-dimensionale, non una dimostrazione di gravità quantistica.
