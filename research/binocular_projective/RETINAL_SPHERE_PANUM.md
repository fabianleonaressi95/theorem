# Sfera retinica, coordinate binoculari e tolleranza di Panum

Questo audit estende il primo audit Zernike/Pascal senza confondere il disco pupillare con la sfera delle direzioni visive.

## Geometria

Per ogni occhio con centro C e punto di scena X si costruisce la direzione unitaria
\[
d(X)=\frac{X-C}{\|X-C\|}\in S^2.
\]
Sono implementate due carte:
- stereografica dal polo sud, conforme ma singolare al polo sud;
- gnomonica sul piano tangente alla direzione di fissazione, cioè una proiezione centrale.

Le carte sono coordinate di rappresentazione; non sono una descrizione anatomica della retina.

## Disparità e Vieth–Müller

Nel modello simmetrico orizzontale, la disparità firmata è definita come differenza degli angoli retinici orizzontali, espressi con un asse tangente comune orientato verso +x. Con questa convenzione, il cerchio ideale di Vieth–Müller ha disparità nulla. Il test numerico controlla il residuo sull'arco visibile (354 campioni nel set predefinito).

## Panum

È introdotto un kernel illustrativo
\[
F(\delta)=\exp\left(-\frac{\delta^2}{2\sigma_P^2}\right).
\]
Il parametro \(\sigma_P\) non è universale né dedotto dalla geometria: va stimato da dati psicofisici, e la forma gaussiana è una scelta modellistica da confrontare con alternative.

## Limiti

Non è ancora presente il trasferimento della PSF Zernike in immagini retiniche campionate, né il matching neurale. Il modello considera solo la sezione orizzontale simmetrica; non tratta rotazioni oculari, horopter verticale, anisotropia della fusione o variazione della soglia con eccentricità e contrasto.

Esecuzione:
- python scripts/audits/binocular_retinal_sphere_panum_audit.py
- python -m unittest tests.test_binocular_retinal_sphere_panum_audit -v
