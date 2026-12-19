set -Eeuo pipefail

# Dependency order: every child receives the fully synchronized parent.
branches=(
  "q6-z2-constrained-ising-20261207"
  "q6-triangulated-plaquettes-20261207"
  "psu-dynamic-two-sheet-q6-surface-20261208"
  "psu-normal-bundle-teleparallel-bridge-20261208"
  "psu-lorentzian-q6-normal-frames-20261208"
  "psu-q6-two-sheet-dirac-operator-20261208"
  "psu-q6-dirac-gauge-holonomy-audit-20261208"
  "psu-q6-spinor-720-lift-20261208"
  "psu-er-epr-q6-entanglement-20261208"
  "psu-er-epr-relative-frame-pin-lift-20261208"
  "psu-er-epr-q6-zero-point-energy-20261208"
  "psu-q6-zpe-geometry-derived-coupling-20261208"
)

parents=(
  "main"
  "q6-z2-constrained-ising-20261207"
  "q6-triangulated-plaquettes-20261207"
  "psu-dynamic-two-sheet-q6-surface-20261208"
  "psu-normal-bundle-teleparallel-bridge-20261208"
  "psu-lorentzian-q6-normal-frames-20261208"
  "psu-q6-two-sheet-dirac-operator-20261208"
  "psu-q6-dirac-gauge-holonomy-audit-20261208"
  "psu-q6-spinor-720-lift-20261208"
  "psu-er-epr-q6-entanglement-20261208"
  "psu-er-epr-relative-frame-pin-lift-20261208"
  "psu-er-epr-q6-zero-point-energy-20261208"
)

if [[ "${#branches[@]}" -ne "${#parents[@]}" ]]; then
  echo "::error::Internal stack map is inconsistent."
  exit 1
fi

git fetch origin main
main_sha="$(git rev-parse refs/remotes/origin/main)"
echo "Target main: $main_sha"

# Freeze every original remote tip before creating any local merge.
for branch in "${branches[@]}"; do
  git fetch origin "refs/heads/$branch:refs/remotes/origin/$branch" || {
    echo "::error::Missing remote branch: $branch"
    exit 1
  }
  git update-ref "refs/stack-original/$branch" "refs/remotes/origin/$branch"
done

new_parent="$main_sha"
for i in "${!branches[@]}"; do
  branch="${branches[$i]}"
  parent="${parents[$i]}"
  old_head="$(git rev-parse "refs/stack-original/$branch")"

  echo "::group::Synchronize $branch with $parent"
  git checkout --force -B "$branch" "$old_head"

  # These branches have genuinely diverged. Merge the synchronized
  # parent instead of replaying historical commits from an old
  # merge-base. This preserves all branch commits and merge topology.
  if git merge-base --is-ancestor "$new_parent" HEAD; then
    echo "Parent already contained: $new_parent"
  else
    if ! git merge --no-ff --no-edit "$new_parent"; then
      # A frequent stacked-branch collision is an identical workflow
      # added independently on both sides. Resolve ONLY when every
      # unmerged path has byte-identical stage-2 and stage-3 blobs.
      # Any semantic/content difference still aborts the whole dry-run.
      conflicted_paths="$(git diff --name-only --diff-filter=U)"
      if [[ -z "$conflicted_paths" ]]; then
        echo "::error::Merge failed without an identifiable unmerged path."
        git merge --abort || true
        exit 1
      fi

      identical_only=true
      while IFS= read -r conflict_path; do
        [[ -z "$conflict_path" ]] && continue

        # This workflow was independently introduced on the two
        # stacked branches. The synchronized parent version carries
        # the broader Dirac/ZPE test matrix; the child version adds
        # the dynamic two-sheet surface tests. Merge those trigger
        # paths and test targets explicitly rather than choosing a side.
        if [[ "$conflict_path" == ".github/workflows/psu-lorentzian-q6-normal-frames.yml" ]]; then
          cat > "$conflict_path" <<'WORKFLOW'
name: PSU Lorentzian Q6 normal frames
on:
  pull_request:
    paths:
      - "src/q6_dynamic_two_sheet_surface.py"
      - "src/q6_lorentzian_q6_surface_geometry.py"
      - "src/q6_normal_bundle_teleparallel.py"
      - "src/q6_two_sheet_dirac.py"
      - "src/q6_oriented_two_face_surface.py"
      - "src/psu_er_epr_q6_entanglement.py"
      - "src/psu_q6_zero_point_energy.py"
      - "src/psu_q6_geometry_zpe_coupling.py"
      - "tests/test_q6_dynamic_two_sheet_surface.py"
      - "tests/test_q6_lorentzian_q6_surface_geometry.py"
      - "tests/test_q6_normal_bundle_teleparallel.py"
      - "tests/test_q6_two_sheet_dirac.py"
      - "tests/test_q6_oriented_two_face_surface.py"
      - "tests/test_psu_er_epr_q6_entanglement.py"
      - "tests/test_psu_q6_zero_point_energy.py"
      - "tests/test_psu_q6_geometry_zpe_coupling.py"
      - "research/PSU_QLG_ASHtekar_BARBERO_Q6_DIRAC_LINKS_2026-12-08.md"
      - "research/PSU_ORIENTED_TWO_FACE_SURFACE_2026-12-08.md"
      - "research/PSU_ER_EPR_Q6_ENTANGLEMENT_HOLOGRAPHIC_DICTIONARY_2026-12-08.md"
      - "research/PSU_Q6_ZERO_POINT_ENERGY_ER_EPR_2026-12-08.md"
      - "research/PSU_QLG_Q6_GEOMETRY_DERIVED_ZPE_COUPLING_2026-12-08.md"
      - ".github/workflows/psu-lorentzian-q6-normal-frames.yml"
  workflow_dispatch:
jobs:
  lorentzian-normal-frames:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
python-version: "3.11"
      - run: python -m pip install numpy pytest
      - run: python -m pytest -q tests/test_q6_dynamic_two_sheet_surface.py tests/test_q6_lorentzian_q6_surface_geometry.py tests/test_q6_normal_bundle_teleparallel.py tests/test_q6_two_sheet_dirac.py tests/test_q6_oriented_two_face_surface.py tests/test_psu_er_epr_q6_entanglement.py tests/test_psu_q6_zero_point_energy.py tests/test_psu_q6_geometry_zpe_coupling.py
WORKFLOW
          git add -- "$conflict_path"
          echo "Applied explicit semantic union for $conflict_path"
          continue
        fi

        # README conflicts are documentation-only. Preserve the parent
        # document and append every nonblank child-only line in a labelled
        # section; this retains both sides without silently dropping entries.
        if [[ "$conflict_path" == "README.md" ]]; then
          child_only="$(comm -23 <(git show ":2:$conflict_path" | sed '/^[[:space:]]*$/d' | sort -u) <(git show ":3:$conflict_path" | sed '/^[[:space:]]*$/d' | sort -u))"
          git show ":3:$conflict_path" > "$conflict_path"
          if [[ -n "$child_only" ]]; then
            {
              printf '\\n\\n## Additional entries preserved from the stacked branch\\n\\n'
              printf '%s\\n' "$child_only"
            } >> "$conflict_path"
          fi
          git add -- "$conflict_path"
          echo "Applied line-preserving documentation union for $conflict_path"
          continue
        fi

        # The ER-EPR workflow is also independently extended across the
        # stack. Preserve the parent workflow only when it contains every
        # source, test, and research path declared by the child workflow.
        if [[ "$conflict_path" == ".github/workflows/psu-er-epr-q6.yml" ]]; then
          child_paths="$(git show ":2:$conflict_path" | grep -E '^[[:space:]]+- "(src|tests|research)/' | sed -E 's/^[[:space:]]+- "([^"]+)".*/\\1/' | sort -u)"
          parent_paths="$(git show ":3:$conflict_path" | grep -E '^[[:space:]]+- "(src|tests|research)/' | sed -E 's/^[[:space:]]+- "([^"]+)".*/\\1/' | sort -u)"
          missing_paths="$(comm -23 <(printf '%s\\n' "$child_paths") <(printf '%s\\n' "$parent_paths"))"
          if [[ -n "$missing_paths" ]]; then
            echo "::error::Parent ER-EPR workflow omits child paths: $missing_paths"
            identical_only=false
            break
          fi
          child_tests="$(git show ":2:$conflict_path" | grep -E 'python -m pytest' | grep -oE 'tests/[^[:space:]]+\\.py' | sort -u || true)"
          parent_tests="$(git show ":3:$conflict_path" | grep -E 'python -m pytest' | grep -oE 'tests/[^[:space:]]+\\.py' | sort -u || true)"
          missing_tests="$(comm -23 <(printf '%s\\n' "$child_tests") <(printf '%s\\n' "$parent_tests"))"
          if [[ -n "$missing_tests" ]]; then
            echo "::error::Parent ER-EPR workflow omits child test targets: $missing_tests"
            identical_only=false
            break
          fi
          git checkout --theirs -- "$conflict_path"
          git add -- "$conflict_path"
          echo "Applied verified ER-EPR workflow superset for $conflict_path"
          continue
        fi

        # The two-sheet Dirac test file is intentionally extended on the
        # synchronized parent: keep that version only after verifying that
        # it contains every test/helper declaration from the child. This is
        # a semantic superset check, not a blanket ours/theirs preference.
        if [[ "$conflict_path" == "tests/test_q6_two_sheet_dirac.py" ]]; then
          child_defs="$(git show ":2:$conflict_path" | grep -E '^def (test_|_)' | sort -u || true)"
          parent_defs="$(git show ":3:$conflict_path" | grep -E '^def (test_|_)' | sort -u || true)"
          missing_defs="$(comm -23 <(printf '%s\\n' "$child_defs") <(printf '%s\\n' "$parent_defs"))"
          if [[ -n "$missing_defs" ]]; then
            echo "::error::Parent Dirac test file is not a semantic superset; missing declarations: $missing_defs"
            identical_only=false
            break
          fi
          git checkout --theirs -- "$conflict_path"
          git add -- "$conflict_path"
          echo "Applied verified semantic superset for $conflict_path"
          continue
        fi

        ours_blob="$(git rev-parse ":2:$conflict_path" 2>/dev/null || true)"
        theirs_blob="$(git rev-parse ":3:$conflict_path" 2>/dev/null || true)"
        if [[ -z "$ours_blob" || -z "$theirs_blob" || "$ours_blob" != "$theirs_blob" ]]; then
          echo "::error::Non-identical conflict at $conflict_path while merging $parent into $branch."
          identical_only=false
          break
        fi
        echo "Identical conflict; retaining shared blob: $conflict_path"
        git checkout --ours -- "$conflict_path"
        git add -- "$conflict_path"
      done <<< "$conflicted_paths"

      if [[ "$identical_only" != "true" ]]; then
        git merge --abort || true
        echo "::error::No remote refs have been pushed; resolve semantic conflicts before proceeding."
        exit 1
      fi

      git -c core.editor=true commit --no-edit
    fi
  fi

  git diff --check
  new_parent="$(git rev-parse HEAD)"
  echo "Original head: $old_head"
  echo "Synchronized head: $new_parent"
  echo "::endgroup::"
done

if [[ "$APPLY" != "true" ]]; then
  echo "::notice::Complete dry-run succeeded. No remote branch was modified. Review the merge commits and rerun with apply=true to publish atomically."
  exit 0
fi

if [[ -z "$STACK_REBASE_TOKEN" ]]; then
  echo "::error::Set STACK_REBASE_TOKEN to a token with contents:write before applying. This also allows downstream push-triggered CI."
  exit 1
fi

# All branches are ready before publishing. --atomic prevents a
# partially updated stack; normal fast-forward updates preserve safety.
refspecs=()
for branch in "${branches[@]}"; do
  refspecs+=("refs/heads/$branch:refs/heads/$branch")
done

git push --dry-run --atomic origin "${refspecs[@]}"
git push --atomic origin "${refspecs[@]}"

echo "::notice::All Q6–PSU branches were synchronized and atomically published."
