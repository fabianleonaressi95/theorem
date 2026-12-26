# Nota Matematica Autonoma: Definizione del Fascio Cellulare sulla Bipiramide Eptagonale $B_7$

**Script di verifica esatta:** `scripts/audits/b7_intrinsic_sheaf_exact_verify.py`  
**Dati canonici certificati:** `audits/B7_CANONICAL_SHEAF_DATA.json`  
**Perimetro rigoroso:** questa nota riguarda **esclusivamente** la geometria affine razionale di $B_7$ e il fascio cellulare scalare su $B_7$; non introduce la connessione BGTD né la torsione BBGN su $Q_6$.

---

## 1. Complesso Geometrico $B_7$ in Coordinate Razionali

Nel piano affine $\Pi = \{z = 0\} \subset \mathbb{Q}^3$, per $t_i \in \{-3, -2, -1, 0, 1, 2, 3\}$ ($i = 0,\dots,6$) definiamo i vertici equatoriali razionali:
$$v_i = \left(\frac{1 - t_i^2}{1 + t_i^2},\ \frac{2 t_i}{1 + t_i^2},\ 0\right) \in \mathbb{Q}^3, \qquad A = (0,0,1), \qquad B = (0,0,-1).$$
Tutti i $v_i$ soddisfano $x_i^2 + y_i^2 = 1$, $z_i = 0$, e $x_i y_{i+1} - y_i x_{i+1} > 0$ (ordine ciclico antiorario certificato esattamente su $\mathbb{Q}$).

- **Vertici ($V = 9$):** $A, B, v_0, \dots, v_6$.
- **Spigoli orientati ($E = 21$):** equatoriali $e_i = [v_i, v_{i+1}]$, raggi superiori $a_i = [A, v_i]$, raggi inferiori $b_i = [B, v_i]$ ($i \in \mathbb{Z}_7$).
- **Facce triangolari orientate ($F = 14$):** $U_i = [A, v_i, v_{i+1}]$ con bordo $\partial U_i = e_i + a_i - a_{i+1}$ e $L_i = [B, v_{i+1}, v_i]$ con bordo $\partial L_i = -e_i - b_i + b_{i+1}$.
- **Piani di supporto stretti:** per ciascuna delle $14$ facce, la normale esterna ha prodotto scalare strettamente negativo con tutti gli altri $6$ vertici di $B_7$ (certificato esatto su $\mathbb{Q}$). Caratteristica di Eulero $\chi = 9 - 21 + 14 = 2$.

---

## 2. Definizione Autonoma del Fascio Cellulare $\mathcal{F}$

1. **Spazi vettoriali (stalks):** $\mathcal{F}(\sigma) = \mathbb{Q}$ (risp. $\mathbb{R}$) per ogni cella $\sigma \in B_7$ ($9$ vertici, $21$ spigoli, $14$ triangoli).
2. **Dati di peso ai vertici:** fissato un vettore di pesi positivi $q = (q_v)_{v \in V} \in \mathbb{Q}_{>0}^9$, definiamo le mappe lineari di restrizione:
   - per ogni incidenza vertice–spigolo $v \prec e = [u, v]$: $F_{u \le e} = q_v \cdot \mathrm{id}_{\mathbb{Q}}$, $F_{v \le e} = q_u \cdot \mathrm{id}_{\mathbb{Q}}$ (moltiplicazione per il peso dell'altro estremo);
   - per ogni incidenza spigolo–faccia $e \prec t$ con vertice opposto $z \in t \setminus e$: $F_{e \le t} = q_z \cdot \mathrm{id}_{\mathbb{Q}}$.
3. **Condizione di compatibilità di fascio (42 quadrati commutativi):** per ogni coppia $(v, t)$ con $v \prec e_1 \prec t$ e $v \prec e_2 \prec t$, le due composizioni coincidono:
   $$F_{e_1 \le t} \circ F_{v \le e_1} = \prod_{w \in t \setminus \{v\}} q_w = F_{e_2 \le t} \circ F_{v \le e_2}.$$
   Questa identità è verificata esattamente su tutte le $14 \times 3 = 42$ incidenze vertice–faccia.

---

## 3. Rappresentazioni Matriciali Ricostruite dalle Definizioni

Dalle matrici di cobordo simpliciali orientate $\partial_0 \in M_{21\times 9}(\mathbb{Z})$ e $\partial_1 \in M_{14\times 21}(\mathbb{Z})$ e dalle restrizioni $F_{v\le e}, F_{e\le t}$, gli operatori di cobordo del fascio $D_0 : C^0(\mathcal{F}) \to C^1(\mathcal{F})$ e $D_1 : C^1(\mathcal{F}) \to C^2(\mathcal{F})$ sono definiti componente per componente da:
$$(D_0)_{e, v} = (\partial_0)_{e,v}\, F_{v \le e}, \qquad (D_1)_{t, e} = (\partial_1)_{t,e}\, F_{e \le t}.$$
Per i pesi $q^* = (3,3,1,6,11,8,11,6,1)$:
- **$D_1 D_0 = 0$** identicamente su $\mathbb{Q}$ (`EXACT_CERTIFICATE`).
- **Equivalenza di gauge diagonale** (`PROVED` + `EXACT_CERTIFICATE`): per $S_0 = \mathrm{diag}(q_v^{-1})$, $S_1 = \mathrm{diag}((q_u q_v)^{-1})$, $S_2 = \mathrm{diag}((q_u q_v q_w)^{-1})$, vale $S_1 D_0 S_0^{-1} = \partial_0$ e $S_2 D_1 S_1^{-1} = \partial_1$.
- **Ranghi, kernel, immagini e coomologia** (`EXACT_CERTIFICATE`):
  $$\operatorname{rank}(D_0) = 8,\quad \operatorname{rank}(D_1) = 13,\quad \dim \ker D_0 = 1,\quad \dim \ker D_1 = 8,\quad (\dim H^0_{\mathcal{F}}, \dim H^1_{\mathcal{F}}, \dim H^2_{\mathcal{F}}) = (1, 0, 1).$$
  Il nucleo $\ker D_0$ è generato esattamente dal vettore $(q_A, q_B, q_0, \dots, q_6)^T$.
- **Tracce esatte dei Laplaciani di Hodge** $L_0 = D_0^T D_0$, $L_1 = D_0 D_0^T + D_1^T D_1$, $L_2 = D_1 D_1^T$:
  $$\operatorname{Tr}(L_0) = 1646,\qquad \operatorname{Tr}(L_1) = 3292,\qquad \operatorname{Tr}(L_2) = 1646.$$
