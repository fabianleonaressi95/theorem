# Issue #402 — theorem-graph expansion: status and defect fix

**Baseline:** `main` @ `1d8c185a` (post PR #742)
**Scope:** audit of `docs/UNIFIED_THEOREM_DEPENDENCY_GRAPH.md` +
`docs/UNIFIED_THEOREM_EDGES.json` against issue #402 requirements.

## 1. Defect found and fixed (this change)

`docs/UNIFIED_THEOREM_EDGES.json` was **invalid JSON on main** since
commit `97623998` (PR #579, post-reorg consistency merge). The merge
inserted `"topic_hub": "H-OTHER"` and a partial duplicate edge block for
`THM:MQ-T005-rgs-tetrahedron-classical-flux-closure` without commas,
producing two corruption sites (node entry ~line 2437, edge entry ~line
5029) plus a duplicated `coverage.note` key.

Fix applied: removed the stale `H-OTHER` fragments, keeping the
post-merge intent (`MQ-T005` indexed under `H-RGS`, per the PR #579
commit message) and the current `coverage.note`.

Post-fix validation (python `json.load`):

- **334 nodes, 370 edges** — matches the counts stated in
  `UNIFIED_THEOREM_DEPENDENCY_GRAPH.md` and `coverage.total_*`.
- **0 edges with missing endpoints** (every `from`/`to` resolves to a
  node id).
- Relation census: 280 `thematic-index-classification` (provisional,
  filename-only), 30 `cross-repository-topic-bridge`, 60 typed direct
  edges — consistent with `coverage` fields.

This was a merge artifact, not a content error; no theorem record or
edge semantics were altered.

## 2. Requirement-by-requirement status

| #402 requirement | status | evidence |
|---|---|---|
| Inventory prior results → canonical records | PARTIAL | 280 theorem records indexed; provenance fields (conversation date, user-supplied vs verified) not yet per-node |
| Provenance per record | PARTIAL | `kind`/`repository`/`path`/`topic_hub` present; conversation-level provenance absent |
| Directed edges only for genuine dependencies | DONE (as designed) | 60 typed direct edges all carry `relation` + `caveat`; 280 filename-only index edges explicitly provisional |
| Bibliography registry with DOI/URL | PARTIAL | `research/PELLIS_UNIFIED_BIBLIOGRAPHY_AUDIT.md` (~70 entries, Sprint 1 PR #713) + `bibliography/` tree; not yet linked per-edge in the JSON registry |
| Link issues #398–#401 to source records | PARTIAL | dependency audit `research/THEOREM_15_ISSUES_DEPENDENCY_AUDIT.md` maps the chain; graph edges to issue nodes not added |
| Vesica–gradient–barycentre lineage (T068/T079/T098/T099), Frank–Burgers T091/T092, Jitterbug, 64-TG, coil/RL, Q6 Clifford, 2I, Pellis/Morandotti | MOSTLY PRESENT | all named records are nodes; typed edges exist for the cross-repository bridges; T092 coil/RL sub-record needs confirmation |
| Warning register (severity/claim/source/test/closure) | PARTIAL | warnings live inside theorem cards and audit docs; no consolidated register file |
| Reconcile counts; validate endpoints; reproducible from committed registry | NOW VERIFIED | JSON valid post-fix; counts consistent; endpoint check passes |

## 3. Bibliography seed check (issue #402 seed list)

All seven seed references are already registered in
`research/PELLIS_UNIFIED_BIBLIOGRAPHY_AUDIT.md` / `bibliography/` with
verification status; none required new metadata in this pass.

## 4. Remaining work to fully close #402

1. Add per-node provenance fields (or a sidecar registry) for the
   conversation-derived records — the largest remaining item.
2. Consolidated warning register file.
3. Issue-node edges for #398–#401 (or an explicit decision that issues
   stay outside the theorem graph).
4. Regenerate `UNIFIED_THEOREM_DEPENDENCY_GRAPH.md` counts if the node
   set changes.

## 5. Commands

```
python3 -c "import json; d=json.load(open('docs/UNIFIED_THEOREM_EDGES.json')); print(len(d['nodes']), len(d['edges']))"
# -> 334 370
```
