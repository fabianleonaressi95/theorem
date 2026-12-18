import Lake
open Lake DSL

package «theorem» where

require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "v4.38.0-rc1"

lean_lib Formalization where
  srcDir := "formalization"
