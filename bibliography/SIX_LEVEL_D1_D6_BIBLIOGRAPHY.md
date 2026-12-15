# Bibliografia tematica — architettura D1–D6

Questa bibliografia sostiene i passaggi del dossier [D1–D6](../docs/research/SIX_LEVEL_GEOMETRIC_INFORMATIONAL_FRAMEWORK.md). La presenza di una fonte non dimostra la proposta interna che associa D5 alla luce e D6 alla proiezione.

## D1–D3 — Fondazioni geometriche
- Hilbert, D. (1899). *Grundlagen der Geometrie*. Riferimento per sistemi assiomatici geometrici.
- Tarski, A. (1959). “What is Elementary Geometry?” In *The Axiomatic Method*. Riferimento per geometria elementare in linguaggio relazionale.

## D4 — Spazio-tempo
- Einstein, A. (1905). “Zur Elektrodynamik bewegter Körper.” *Annalen der Physik*, 17, 891–921. https://doi.org/10.1002/andp.19053221004
- Minkowski, H. (1908/1909). “Raum und Zeit.” *Physikalische Zeitschrift*, 10, 104–111.

## D5 — Campo elettromagnetico e ottica
- Maxwell, J. C. (1865). “A Dynamical Theory of the Electromagnetic Field.” *Philosophical Transactions of the Royal Society of London*, 155, 459–512. https://doi.org/10.1098/rstl.1865.0008
- Jackson, J. D. (1998). *Classical Electrodynamics*, 3rd ed. Wiley.
- Born, M. & Wolf, E. (1999). *Principles of Optics: Electromagnetic Theory of Propagation, Interference and Diffraction of Light*, 7th expanded ed. Cambridge University Press. https://doi.org/10.1017/CBO9781139644181
- Zernike, F. (1934). “Beugungstheorie des Schneidenverfahrens und seiner verbesserten Form, der Phasenkontrastmethode.” *Physica*, 1, 689–704.

## D6 — Informazione, proiezione e problemi inversi
- Shannon, C. E. (1948). “A Mathematical Theory of Communication.” *Bell System Technical Journal*, 27, 379–423, 623–656. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x
- Kirsch, A. (2021). *An Introduction to the Mathematical Theory of Inverse Problems*, 3rd ed. Springer. https://doi.org/10.1007/978-3-030-63343-1
- Natterer, F. (1986). *The Mathematics of Computerized Tomography*. Wiley; ristampa SIAM, 2001.
- Tarantola, A. (2005). *Inverse Problem Theory and Methods for Model Parameter Estimation*. SIAM.

## Visione binoculare e Panum
- Julesz, B. (1971). *Foundations of Cyclopean Perception*. University of Chicago Press.
- Burt, P. & Julesz, B. (1980). “Modifications of the classical notion of Panum's fusional area.” *Perception*, 9(6), 671–682. https://doi.org/10.1068/p090671
- Howard, I. P. & Rogers, B. J. (1995). *Binocular Vision and Stereopsis*. Oxford University Press.
- Marr, D. (1982). *Vision: A Computational Investigation into the Human Representation and Processing of Visual Information*. W. H. Freeman.

## FEEC, Maxwell discreto e trasporto
- Arnold, D. N., Falk, R. S. & Winther, R. (2006). “Finite Element Exterior Calculus, Homological Techniques, and Applications.” *Acta Numerica*, 15, 1–155. https://doi.org/10.1017/S0962492906210018
- Hiptmair, R. (2002). “Finite Elements in Computational Electromagnetism.” *Acta Numerica*, 11, 237–339. https://doi.org/10.1017/S0962492902000041
- Arnold, D. N. & Guzmán, J. (2021). “Local L2-bounded commuting projections in FEEC.” *ESAIM: Mathematical Modelling and Numerical Analysis*, 55, 2169–2184. https://doi.org/10.1051/m2an/2021054

## Filosofia della conoscenza
- Aristotele, *Metafisica*, A 1, 980a 21 ss.
- Platone, *Repubblica*, VI, 507b–509c.
- Descartes, R. (1637), *La Géométrie*.
- Kant, I. (1781/1787), *Critica della ragion pura*.
- Cassirer, E. (1923–1929), *Philosophie der symbolischen Formen*.

## Note di verifica
- Le edizioni di Jackson, Born–Wolf, Kirsch e Natterer sono indicate esplicitamente; non sostituire i dati editoriali con edizioni non controllate.
- Burt–Julesz (1980) è un riferimento specifico per la revisione della nozione classica di area fusiva di Panum.
- La letteratura FEEC sostiene complessi discreti e proiezioni commutanti. Non fornisce automaticamente il teorema di trasporto anisotropo per la geometria Q6: mappe, tensori, norme e costanti devono essere specificati e dimostrati nel progetto.
- Il dossier interno BINOCULAR_SPECTRAL_COMBINATORIAL_CONES_FEEC.md contiene ulteriori riferimenti e ipotesi; il ramo 6+7/42 resta distinto da 1+7+7+49 finché non è certificato un ponte.


### Integrazione dalla revisione delle PR ottiche
- Marr, D. & Poggio, T. (1976). “Cooperative Computation of Stereo Disparity.” *Science*, 194(4262), 283–287. DOI: https://doi.org/10.1126/science.968482. Riferimento primario per il problema di corrispondenza stereoscopica e un algoritmo cooperativo.
- Marr, D. & Poggio, T. (1979). “A Computational Theory of Human Stereo Vision.” *Proceedings of the Royal Society of London B*, 204(1156), 301–328. DOI: https://doi.org/10.1098/rspb.1979.0029.
- Georgeson, M. A. & Wallis, S. A. (2014). “Binocular fusion, suppression and diplopia for blurred edges.” *Ophthalmic and Physiological Optics*, 34(2), 163–185. DOI: https://doi.org/10.1111/opo.12108. Utile per qualificare fusione, soppressione e diplopia in funzione della disparità e della sfocatura.
- Wallis, S. & Georgeson, M. (2012). “What is Binocular Fusion?” *i-Perception*, 3, 220. DOI: https://doi.org/10.1068/id220. Breve discussione sperimentale dei limiti del modello di semplice somma dei segnali binoculari.

**Riferimento ancora da completare:** la nota di PR #1366 cita un “JOV 2020 ideal observer” ma non fornisce metadati sufficienti per identificare univocamente l'articolo. Non inserirlo come fonte verificata finché titolo, autori, volume/pagine e DOI non sono recuperati.


### Osservatore computazionale — citazione identificata ma non pertinente alla fusione
- Cottaris, N. P., Wandell, B. A., Rieke, F. & Brainard, D. H. (2020). “A computational observer model of spatial contrast sensitivity: Effects of photocurrent encoding, fixational eye movements, and inference engine.” *Journal of Vision*, 20(7):17, 1–25. DOI: https://doi.org/10.1167/jov.20.7.17. È pertinente alla catena di codifica retinica e all'osservatore computazionale per sensibilità al contrasto; non è una dimostrazione di fusione binoculare lineare.
