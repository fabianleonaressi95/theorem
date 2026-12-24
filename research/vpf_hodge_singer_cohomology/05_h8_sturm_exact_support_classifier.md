# H8: classificatore esatto dei supporti di cardinalità tre

**Collegamento:** PR #1928, criterio di rango per supporto esattamente (T).

**Stato:** IMPLEMENTED, NOT RUN. Il programma usa esclusivamente la libreria standard Python e aritmetica razionale. Non vengono riportati output sperimentali perché in questa sessione non è stata eseguita l'implementazione.

## 1. Programma

`scripts/audits/vpf_h8_exact_support_three.py`

Esempio:
```bash
python3 scripts/audits/vpf_h8_exact_support_three.py --lambda 1 --mu 1 --nu 1
```
Sono accettati pesi razionali, per esempio `--lambda 1/2 --mu 3/2 --nu 0`.

## 2. Procedura esatta

Per ogni terna (Tsubset{1,ldots,7}), il programma costruisce
[
A_T(r)=egin{pmatrix}H_8[T^c,T]\H_8[T,T]-rI_3end{pmatrix}.
]
Il polinomio (det(H_8[T,T]-rI_3)) contiene tutti i possibili autovalori di un autovettore supportato in (T). È cubico e ha soltanto radici reali perché (H_8[T,T]) è simmetrica.

Il programma:
1. calcola il polinomio caratteristico con coefficienti (mathbb Q);
2. ne costruisce la parte square-free;
3. isola tutte le radici reali in intervalli razionali disgiunti mediante sequenze di Sturm;
4. decide se un polinomio (f(r)) si annulla nella radice isolata (ho) usando
   [
   gcd(f,p)(ho)=0
   ]
   e il conteggio di Sturm nell'intervallo isolante;
5. determina i ranghi di (A_T(ho)) e delle tre matrici ottenute aggiungendo, una alla volta, le righe (e_1,e_2,e_3), usando i rispettivi minori;
6. accetta il candidato come supporto esattamente (T) se per un (q<3)
   [
   operatorname{rank}A_T(ho)=q,qquad
   operatorname{rank}egin{pmatrix}A_T(ho)\e_jend{pmatrix}=q+1
   quad(j=1,2,3).
   ]

L'ultimo criterio è quello dimostrato nel documento `04_exact_support_three_criterion.md). L'algoritmo non approssima gli autovalori e non decide l'annullamento con soglie floating-point.

## 3. Output

Per ogni candidato accettato vengono stampati:
- la terna (T), con indici zero-based dei sette punti non nulli;
- un intervallo razionale aperto che contiene esattamente l'autovalore;
- la nullità (3-q) del nucleo della matrice impilata.

I candidati con supporto contenuto ma senza un vettore a supporto esattamente (T) sono riportati separatamente.

## 4. Limiti

- La classificazione riguarda soltanto la restrizione (H_8) alle funzioni costanti sulle otto fibre.
- Non include i 56 modi ortogonali al sottospazio fibre-costanti.
- Non determina lo spettro completo dell'operatore (64\times64).
- Ogni esecuzione tratta un singolo punto razionale ((\lambda,\mu,\nu)); non è una classificazione simbolica per tutto lo spazio dei parametri.
- Non costruisce le coordinate algebriche degli autovettori: certifica esistenza e supporto tramite ranghi esatti.

## 5. Stato epistemico

| Affermazione | Stato |
|---|---|
| Criterio di rango per supporto esattamente (T) | PROVED |
| Isolamento delle radici e test di annullamento mediante Sturm/gcd | IMPLEMENTED |
| Classificazione esatta per pesi razionali dati | IMPLEMENTED, NOT RUN |
| Output per ((1,1,1)) o altri pesi | OPEN |
| Classificazione simultanea per tutti i pesi | OPEN |
| Modi complementari e spettro 64D | OPEN |
