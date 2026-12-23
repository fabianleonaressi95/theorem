# T330 audit output guide

The executable report records three groups:

- `M_O_labelled_package_stabilizer_order`: automorphisms preserving the frozen M_O body-wise scalar blocks;
- `M_T_labelled_package_stabilizer_order`: automorphisms preserving the relabelled M_T blocks at r=1/4;
- `common_labelled_stabilizer_order`: automorphisms present in both stabilizers under the shared panel labels.

The orbit lists are computed using the induced action on panels and on DAP edges. A panel permutation is not itself a DAP permutation: each DAP is carried to the unique edge joining the images of its two incident panels.

All group enumeration is finite and exhaustive. The geometric block entries are floating-point quantities inherited from the T323/T324/T329 constructions, so the stabilizer comparison is numerical at the stated tolerance. It is not a certificate for a continuous path in the full linkage configuration variety.
