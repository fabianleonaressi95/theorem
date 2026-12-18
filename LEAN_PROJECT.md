# Lean formalization project

This repository branch contains a Lake project for the synthetic projective-geometry formalization.

## Requirements

- Lean `v4.38.0-rc1` (pinned in `lean-toolchain`)
- Lake

## Build locally

From the repository root:

```sh
lake update
lake exe cache get
lake build Geometry.HessenbergReduction
```

`lake build Geometry.HessenbergReduction` also builds its imported dependency
`Geometry.PappusSynthetic`.

## Source layout

- `formalization/Geometry/PappusSynthetic.lean` — incidence foundations and Pappus/Desargues configurations.
- `formalization/Geometry/HessenbergReduction.lean` — the conditional reduction and the remaining Hessenberg proof obligation.

The Lake library root is `Geometry`, with source directory `formalization/`.
Therefore imports use `Geometry.ModuleName`, not the filesystem directory name.

## Status

The project configuration and CI workflow are committed. The Hessenberg reduction structure is still an explicit proof obligation; this repository does not claim that Hessenberg's theorem has been proved.
The GitHub Actions workflow builds `Geometry.HessenbergReduction` on relevant pushes and pull requests.

