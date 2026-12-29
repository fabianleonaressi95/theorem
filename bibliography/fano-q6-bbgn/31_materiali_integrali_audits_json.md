# Certificati JSON pertinenti in `audits/` — trascrizione integrale

Copia integrale dei certificati JSON selezionati per i dossier Fano/B7/BGTD/Cartan/Q6/BBGN, Hodge/Dirac, KT e i test binoculari/neurogeometrici pertinenti. I blocchi preservano il JSON sorgente e indicano URL e SHA originali.

## `audits/B7_BGTD_SHEAF_TORSION.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_BGTD_SHEAF_TORSION.json · Blob SHA: `e73c710b14f10b23cc04372f9aa9095ae8856f27`

`````json
{
  "audit": "B7_BGTD_SHEAF_TORSION",
  "status": "EXACT_CERTIFICATE (flat limit) / NUMERIC (curved BGTD & torsion)",
  "section_spaces": {
    "C0": 18,
    "C1": 42,
    "C2": 28,
    "fiber": "F(sigma) x R^2"
  },
  "gauss_bonnet_defect_sum": 12.56637061435916,
  "cases": [
    {
      "case": "0_flat_limit_alpha_0",
      "dual_torsion_holonomy": {
        "A": 0.0,
        "B": 0.0,
        "v0": 0.0,
        "v1": 0.0,
        "v2": 0.0,
        "v3": 0.0,
        "v4": 0.0,
        "v5": 0.0,
        "v6": 0.0
      },
      "covariant_obstruction_D1D0_frobenius": 0.0,
      "dim_ker_Delta0_tol_1e-9": 2,
      "dim_ker_Delta1_tol_1e-9": 0,
      "Delta0_min_max": [
        3.193377963282011e-14,
        398.0000000000001
      ],
      "Delta1_min_max": [
        17.99999999999994,
        398.0000000000001
      ],
      "block_F1_traces": [
        76.0,
        232.0,
        68.0,
        68.0,
        232.0,
        76.0,
        16.0,
        4.0,
        4.0,
        24.0,
        388.0,
        24.0,
        4.0,
        4.0,
        4.0,
        4.0,
        24.0,
        388.0,
        24.0,
        4.0,
        4.0
      ],
      "block_F1_min_eig_overall": 2.0
    },
    {
      "case": "1_bgtd_levi_civita_tau_0",
      "dual_torsion_holonomy": {
        "A": 0.0,
        "B": 0.0,
        "v0": 0.0,
        "v1": 0.0,
        "v2": 0.0,
        "v3": 0.0,
        "v4": 0.0,
        "v5": 0.0,
        "v6": 0.0
      },
      "covariant_obstruction_D1D0_frobenius": 187.16180230089878,
      "dim_ker_Delta0_tol_1e-9": 0,
      "dim_ker_Delta1_tol_1e-9": 0,
      "Delta0_min_max": [
        10.563988915538726,
        399.22069702587
      ],
      "Delta1_min_max": [
        16.74879270286786,
        434.42093935463015
      ],
      "block_F1_traces": [
        76.0,
        141.977582,
        2.529151,
        -22.022418,
        182.896863,
        67.816144,
        -0.367712,
        4.0,
        4.0,
        24.0,
        214.651736,
        -149.348264,
        4.0,
        4.0,
        -4.183856,
        -86.022418,
        -41.470849,
        297.977582,
        -155.114335,
        -134.195054,
        -4.183856
      ],
      "block_F1_min_eig_overall": -77.55716761417808
    },
    {
      "case": "2_bgtd_plus_equatorial_tau_0.25",
      "dual_torsion_holonomy": {
        "A": 0.0,
        "B": 0.0,
        "v0": 0.0,
        "v1": 0.0,
        "v2": 0.0,
        "v3": 0.0,
        "v4": 0.0,
        "v5": 0.0,
        "v6": 0.0
      },
      "covariant_obstruction_D1D0_frobenius": 187.16180230089876,
      "dim_ker_Delta0_tol_1e-9": 0,
      "dim_ker_Delta1_tol_1e-9": 0,
      "Delta0_min_max": [
        10.563988915538634,
        399.2206970258699
      ],
      "Delta1_min_max": [
        16.748792702867835,
        434.4209393546299
      ],
      "block_F1_traces": [
        76.0,
        141.977582,
        2.529151,
        -22.022418,
        182.896863,
        67.816144,
        -0.367712,
        4.0,
        4.0,
        24.0,
        214.651736,
        -149.348264,
        4.0,
        4.0,
        -4.183856,
        -86.022418,
        -41.470849,
        297.977582,
        -155.114335,
        -134.195054,
        -4.183856
      ],
      "block_F1_min_eig_overall": -77.55716761417808
    },
    {
      "case": "3_bgtd_plus_apex_antisym_tau_0.25",
      "dual_torsion_holonomy": {
        "A": 1.75,
        "B": -1.75,
        "v0": -0.5,
        "v1": -0.5,
        "v2": -0.5,
        "v3": -0.5,
        "v4": -0.5,
        "v5": -0.5,
        "v6": -0.5
      },
      "covariant_obstruction_D1D0_frobenius": 275.3666975302308,
      "dim_ker_Delta0_tol_1e-9": 0,
      "dim_ker_Delta1_tol_1e-9": 0,
      "Delta0_min_max": [
        17.31207798410923,
        403.6405003836081
      ],
      "Delta1_min_max": [
        10.16563206650255,
        506.23605040905284
      ],
      "block_F1_traces": [
        76.0,
        141.977582,
        2.529151,
        -22.022418,
        182.896863,
        67.816144,
        -0.367712,
        4.0,
        4.0,
        24.0,
        41.742273,
        -322.257727,
        4.0,
        4.0,
        -4.183856,
        -86.022418,
        -41.470849,
        297.977582,
        -118.122893,
        -97.203612,
        -4.183856
      ],
      "block_F1_min_eig_overall": -161.12886333858495
    }
  ]
}
`````

## `audits/B7_CANONICAL_SHEAF_DATA.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_CANONICAL_SHEAF_DATA.json · Blob SHA: `10a2402e705e6869776554782598bf2f068f98ea`

`````json
{
  "audit": "B7_CANONICAL_SHEAF_DATA",
  "status": "EXACT_CERTIFICATE over Q (no BGTD, no BBGN torsion, no old matrices)",
  "geometry": {
    "vertices": {
      "A": [
        "0",
        "0",
        "1"
      ],
      "B": [
        "0",
        "0",
        "-1"
      ],
      "v0": [
        "-4/5",
        "-3/5",
        "0"
      ],
      "v1": [
        "-3/5",
        "-4/5",
        "0"
      ],
      "v2": [
        "0",
        "-1",
        "0"
      ],
      "v3": [
        "1",
        "0",
        "0"
      ],
      "v4": [
        "0",
        "1",
        "0"
      ],
      "v5": [
        "-3/5",
        "4/5",
        "0"
      ],
      "v6": [
        "-4/5",
        "3/5",
        "0"
      ]
    },
    "edges": [
      {
        "name": "e0",
        "u": "v0",
        "v": "v1"
      },
      {
        "name": "e1",
        "u": "v1",
        "v": "v2"
      },
      {
        "name": "e2",
        "u": "v2",
        "v": "v3"
      },
      {
        "name": "e3",
        "u": "v3",
        "v": "v4"
      },
      {
        "name": "e4",
        "u": "v4",
        "v": "v5"
      },
      {
        "name": "e5",
        "u": "v5",
        "v": "v6"
      },
      {
        "name": "e6",
        "u": "v6",
        "v": "v0"
      },
      {
        "name": "a0",
        "u": "A",
        "v": "v0"
      },
      {
        "name": "a1",
        "u": "A",
        "v": "v1"
      },
      {
        "name": "a2",
        "u": "A",
        "v": "v2"
      },
      {
        "name": "a3",
        "u": "A",
        "v": "v3"
      },
      {
        "name": "a4",
        "u": "A",
        "v": "v4"
      },
      {
        "name": "a5",
        "u": "A",
        "v": "v5"
      },
      {
        "name": "a6",
        "u": "A",
        "v": "v6"
      },
      {
        "name": "b0",
        "u": "B",
        "v": "v0"
      },
      {
        "name": "b1",
        "u": "B",
        "v": "v1"
      },
      {
        "name": "b2",
        "u": "B",
        "v": "v2"
      },
      {
        "name": "b3",
        "u": "B",
        "v": "v3"
      },
      {
        "name": "b4",
        "u": "B",
        "v": "v4"
      },
      {
        "name": "b5",
        "u": "B",
        "v": "v5"
      },
      {
        "name": "b6",
        "u": "B",
        "v": "v6"
      }
    ],
    "faces": [
      {
        "name": "U0",
        "vertices": [
          "A",
          "v0",
          "v1"
        ],
        "boundary": [
          [
            "e0",
            1
          ],
          [
            "a0",
            1
          ],
          [
            "a1",
            -1
          ]
        ]
      },
      {
        "name": "U1",
        "vertices": [
          "A",
          "v1",
          "v2"
        ],
        "boundary": [
          [
            "e1",
            1
          ],
          [
            "a1",
            1
          ],
          [
            "a2",
            -1
          ]
        ]
      },
      {
        "name": "U2",
        "vertices": [
          "A",
          "v2",
          "v3"
        ],
        "boundary": [
          [
            "e2",
            1
          ],
          [
            "a2",
            1
          ],
          [
            "a3",
            -1
          ]
        ]
      },
      {
        "name": "U3",
        "vertices": [
          "A",
          "v3",
          "v4"
        ],
        "boundary": [
          [
            "e3",
            1
          ],
          [
            "a3",
            1
          ],
          [
            "a4",
            -1
          ]
        ]
      },
      {
        "name": "U4",
        "vertices": [
          "A",
          "v4",
          "v5"
        ],
        "boundary": [
          [
            "e4",
            1
          ],
          [
            "a4",
            1
          ],
          [
            "a5",
            -1
          ]
        ]
      },
      {
        "name": "U5",
        "vertices": [
          "A",
          "v5",
          "v6"
        ],
        "boundary": [
          [
            "e5",
            1
          ],
          [
            "a5",
            1
          ],
          [
            "a6",
            -1
          ]
        ]
      },
      {
        "name": "U6",
        "vertices": [
          "A",
          "v6",
          "v0"
        ],
        "boundary": [
          [
            "e6",
            1
          ],
          [
            "a6",
            1
          ],
          [
            "a0",
            -1
          ]
        ]
      },
      {
        "name": "L0",
        "vertices": [
          "B",
          "v1",
          "v0"
        ],
        "boundary": [
          [
            "e0",
            -1
          ],
          [
            "b0",
            -1
          ],
          [
            "b1",
            1
          ]
        ]
      },
      {
        "name": "L1",
        "vertices": [
          "B",
          "v2",
          "v1"
        ],
        "boundary": [
          [
            "e1",
            -1
          ],
          [
            "b1",
            -1
          ],
          [
            "b2",
            1
          ]
        ]
      },
      {
        "name": "L2",
        "vertices": [
          "B",
          "v3",
          "v2"
        ],
        "boundary": [
          [
            "e2",
            -1
          ],
          [
            "b2",
            -1
          ],
          [
            "b3",
            1
          ]
        ]
      },
      {
        "name": "L3",
        "vertices": [
          "B",
          "v4",
          "v3"
        ],
        "boundary": [
          [
            "e3",
            -1
          ],
          [
            "b3",
            -1
          ],
          [
            "b4",
            1
          ]
        ]
      },
      {
        "name": "L4",
        "vertices": [
          "B",
          "v5",
          "v4"
        ],
        "boundary": [
          [
            "e4",
            -1
          ],
          [
            "b4",
            -1
          ],
          [
            "b5",
            1
          ]
        ]
      },
      {
        "name": "L5",
        "vertices": [
          "B",
          "v6",
          "v5"
        ],
        "boundary": [
          [
            "e5",
            -1
          ],
          [
            "b5",
            -1
          ],
          [
            "b6",
            1
          ]
        ]
      },
      {
        "name": "L6",
        "vertices": [
          "B",
          "v0",
          "v6"
        ],
        "boundary": [
          [
            "e6",
            -1
          ],
          [
            "b6",
            -1
          ],
          [
            "b0",
            1
          ]
        ]
      }
    ]
  },
  "example_5_3_weights": {
    "A": 3,
    "B": 3,
    "v0": 1,
    "v1": 6,
    "v2": 11,
    "v3": 8,
    "v4": 11,
    "v5": 6,
    "v6": 1
  },
  "sheaf_verification": {
    "commuting_squares_verified": 42,
    "D1_D0_zero": true,
    "gauge_equivalence_verified": true,
    "rank_D0": 8,
    "rank_D1": 13,
    "betti": [
      1,
      0,
      1
    ],
    "ker_D0_basis": [
      [
        "3",
        "3",
        "1",
        "6",
        "11",
        "8",
        "11",
        "6",
        "1"
      ]
    ],
    "dim_ker_D1": 8,
    "trace_L0": "1646",
    "trace_L1": "3292",
    "trace_L2": "1646",
    "eigs_L0_numeric": [
      0.0,
      53.924867,
      53.994338,
      63.94551,
      161.916799,
      196.060152,
      338.158334,
      380.0,
      398.0
    ],
    "eigs_L1_numeric": [
      18.0,
      35.924867,
      35.994338,
      45.94551,
      53.924867,
      53.924867,
      53.994338,
      53.994338,
      63.94551,
      63.94551,
      143.916799,
      161.916799,
      161.916799,
      178.060152,
      196.060152,
      196.060152,
      320.158334,
      338.158334,
      338.158334,
      380.0,
      398.0
    ],
    "eigs_L2_numeric": [
      -0.0,
      18.0,
      35.924867,
      35.994338,
      45.94551,
      53.924867,
      53.994338,
      63.94551,
      143.916799,
      161.916799,
      178.060152,
      196.060152,
      320.158334,
      338.158334
    ]
  },
  "parallel_edges_and_ricci_candidate": [
    {
      "edge": "e0",
      "endpoints": [
        "v0",
        "v1"
      ],
      "opposite_vertices": [
        "A",
        "B"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "e1",
        "e6"
      ],
      "parallel_count": 2,
      "ricci_candidate_value": -12
    },
    {
      "edge": "e1",
      "endpoints": [
        "v1",
        "v2"
      ],
      "opposite_vertices": [
        "A",
        "B"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "e0",
        "e2"
      ],
      "parallel_count": 2,
      "ricci_candidate_value": 81
    },
    {
      "edge": "e2",
      "endpoints": [
        "v2",
        "v3"
      ],
      "opposite_vertices": [
        "A",
        "B"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "e1",
        "e3"
      ],
      "parallel_count": 2,
      "ricci_candidate_value": 49
    },
    {
      "edge": "e3",
      "endpoints": [
        "v3",
        "v4"
      ],
      "opposite_vertices": [
        "A",
        "B"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "e2",
        "e4"
      ],
      "parallel_count": 2,
      "ricci_candidate_value": 49
    },
    {
      "edge": "e4",
      "endpoints": [
        "v4",
        "v5"
      ],
      "opposite_vertices": [
        "A",
        "B"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "e3",
        "e5"
      ],
      "parallel_count": 2,
      "ricci_candidate_value": 81
    },
    {
      "edge": "e5",
      "endpoints": [
        "v5",
        "v6"
      ],
      "opposite_vertices": [
        "A",
        "B"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "e4",
        "e6"
      ],
      "parallel_count": 2,
      "ricci_candidate_value": -12
    },
    {
      "edge": "e6",
      "endpoints": [
        "v6",
        "v0"
      ],
      "opposite_vertices": [
        "A",
        "B"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "e0",
        "e5"
      ],
      "parallel_count": 2,
      "ricci_candidate_value": 8
    },
    {
      "edge": "a0",
      "endpoints": [
        "A",
        "v0"
      ],
      "opposite_vertices": [
        "v1",
        "v6"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a2",
        "a3",
        "a4",
        "a5",
        "b0"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": -64
    },
    {
      "edge": "a1",
      "endpoints": [
        "A",
        "v1"
      ],
      "opposite_vertices": [
        "v0",
        "v2"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a3",
        "a4",
        "a5",
        "a6",
        "b1"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 71
    },
    {
      "edge": "a2",
      "endpoints": [
        "A",
        "v2"
      ],
      "opposite_vertices": [
        "v1",
        "v3"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a0",
        "a4",
        "a5",
        "a6",
        "b2"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 140
    },
    {
      "edge": "a3",
      "endpoints": [
        "A",
        "v3"
      ],
      "opposite_vertices": [
        "v2",
        "v4"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a0",
        "a1",
        "a5",
        "a6",
        "b3"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 249
    },
    {
      "edge": "a4",
      "endpoints": [
        "A",
        "v4"
      ],
      "opposite_vertices": [
        "v3",
        "v5"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a0",
        "a1",
        "a2",
        "a6",
        "b4"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 140
    },
    {
      "edge": "a5",
      "endpoints": [
        "A",
        "v5"
      ],
      "opposite_vertices": [
        "v4",
        "v6"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a0",
        "a1",
        "a2",
        "a3",
        "b5"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 71
    },
    {
      "edge": "a6",
      "endpoints": [
        "A",
        "v6"
      ],
      "opposite_vertices": [
        "v5",
        "v0"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a1",
        "a2",
        "a3",
        "a4",
        "b6"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": -64
    },
    {
      "edge": "b0",
      "endpoints": [
        "B",
        "v0"
      ],
      "opposite_vertices": [
        "v1",
        "v6"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a0",
        "b2",
        "b3",
        "b4",
        "b5"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": -64
    },
    {
      "edge": "b1",
      "endpoints": [
        "B",
        "v1"
      ],
      "opposite_vertices": [
        "v0",
        "v2"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a1",
        "b3",
        "b4",
        "b5",
        "b6"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 71
    },
    {
      "edge": "b2",
      "endpoints": [
        "B",
        "v2"
      ],
      "opposite_vertices": [
        "v1",
        "v3"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a2",
        "b0",
        "b4",
        "b5",
        "b6"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 140
    },
    {
      "edge": "b3",
      "endpoints": [
        "B",
        "v3"
      ],
      "opposite_vertices": [
        "v2",
        "v4"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a3",
        "b0",
        "b1",
        "b5",
        "b6"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 249
    },
    {
      "edge": "b4",
      "endpoints": [
        "B",
        "v4"
      ],
      "opposite_vertices": [
        "v3",
        "v5"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a4",
        "b0",
        "b1",
        "b2",
        "b6"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 140
    },
    {
      "edge": "b5",
      "endpoints": [
        "B",
        "v5"
      ],
      "opposite_vertices": [
        "v4",
        "v6"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a5",
        "b0",
        "b1",
        "b2",
        "b3"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 71
    },
    {
      "edge": "b6",
      "endpoints": [
        "B",
        "v6"
      ],
      "opposite_vertices": [
        "v5",
        "v0"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a6",
        "b1",
        "b2",
        "b3",
        "b4"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": -64
    }
  ],
  "intrinsic_characterization_tests": {
    "reflection_v_i_to_v_6_minus_i_invariant": true,
    "apex_swap_A_B_invariant": true,
    "equator_C7_rotation_invariant": false,
    "uniform_q1_betti": [
      1,
      0,
      1
    ],
    "asymmetric_q_betti": [
      1,
      0,
      1
    ],
    "q_alt_v3_9_all_ricci_positive": false,
    "q_alt_v3_9_min_ricci": -67
  }
}
`````

## `audits/B7_CARTAN_COFRAME_EXACT_GAUGE.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_CARTAN_COFRAME_EXACT_GAUGE.json · Blob SHA: `db5d404353e7182e50a36e3524684d3c90f2454b`

`````json
{
  "audit": "B7_CARTAN_COFRAME_EXACT_GAUGE",
  "exact_equatorial_gauge_proof": {
    "exact_rational_verification": true,
    "weierstrass_delta": {
      "t": "1/5",
      "cos_delta": "12/13",
      "sin_delta": "5/13"
    },
    "algebraic_reason": "SO(2) is abelian; G2=R(-delta) on {L_i}, G1=R(-delta) on {b_i}, G0=R(-delta) on B commutes with lower-star transports and shifts e_i right-face maps by R(-delta)."
  },
  "cartan_structure_equation_T_eq_d_alpha_theta": {
    "0_flat_alpha_0": {
      "total_cartan_torsion_frobenius": 3.246888594940618,
      "upper_faces_mean_norm": 0.8677674782351161,
      "lower_faces_mean_norm": 0.8677674782351161,
      "max_face_norm": 0.8677674782351165,
      "min_face_norm": 0.8677674782351161
    },
    "1_pure_hinge_eta": {
      "total_cartan_torsion_frobenius": 6.125121657294927e-16,
      "upper_faces_mean_norm": 9.890608931068427e-17,
      "lower_faces_mean_norm": 1.6775655864257918e-16,
      "max_face_norm": 2.7755575615628914e-16,
      "min_face_norm": 0.0
    },
    "2_bgtd_levi_civita_alpha_LC": {
      "total_cartan_torsion_frobenius": 0.6705914200455556,
      "upper_faces_mean_norm": 0.17922309573719145,
      "lower_faces_mean_norm": 0.1792230957371914,
      "max_face_norm": 0.17922309573719192,
      "min_face_norm": 0.17922309573719114
    },
    "3_bgtd_plus_equatorial_tau_0.25": {
      "total_cartan_torsion_frobenius": 1.0187390314734979,
      "upper_faces_mean_norm": 0.17922309573719145,
      "lower_faces_mean_norm": 0.34079377675576417,
      "max_face_norm": 0.34079377675576494,
      "min_face_norm": 0.1792230957371913
    },
    "4_bgtd_plus_apex_antisym_tau_0.25": {
      "total_cartan_torsion_frobenius": 1.4753363599803389,
      "upper_faces_mean_norm": 0.1741000163570263,
      "lower_faces_mean_norm": 0.5297494913651463,
      "max_face_norm": 0.5297494913651468,
      "min_face_norm": 0.17410001635702604
    }
  }
}
`````

## `audits/B7_COVARIANT_CARTAN_SHEAF_CONNECTION.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_COVARIANT_CARTAN_SHEAF_CONNECTION.json · Blob SHA: `eca33fb0b93519162e49daa6b2fe0770a7ffd12a`

`````json
{
  "audit": "B7_COVARIANT_CARTAN_SHEAF_CONNECTION",
  "status": "EXACT_CERTIFICATE (flat & pure hinge invariance) / NUMERIC (curved coupled spectra)",
  "pure_hinge_kappa_invariance_error": 9.737817349994296e-15,
  "regimes": [
    {
      "regime": "0_flat_alpha0_kappa0",
      "kappa": 0.0,
      "cartan_torsion_norm_F": 3.246888594940618,
      "covariant_obstruction_D1D0_F": 0.0,
      "dim_ker_Delta1": 0,
      "Delta1_min_max": [
        17.99999999999994,
        398.0000000000001
      ],
      "dim_ker_Dirac_88": 4,
      "Dirac_min_abs_nonzero": 4.242640687119275,
      "Dirac_max_abs": 19.949937343260004,
      "F1_min_eig": 2.0
    },
    {
      "regime": "1_pure_hinge_eta_kappa0",
      "kappa": 0.0,
      "cartan_torsion_norm_F": 6.125121657294927e-16,
      "covariant_obstruction_D1D0_F": 270.7778086565605,
      "dim_ker_Delta1": 0,
      "Delta1_min_max": [
        17.022348189924543,
        480.9958783333771
      ],
      "dim_ker_Dirac_88": 4,
      "Dirac_min_abs_nonzero": 4.1258148516292525,
      "Dirac_max_abs": 21.931618233349255,
      "F1_min_eig": -132.05380939079672
    },
    {
      "regime": "2_pure_hinge_eta_kappa1",
      "kappa": 1.0,
      "cartan_torsion_norm_F": 6.125121657294927e-16,
      "covariant_obstruction_D1D0_F": 270.7778086565605,
      "dim_ker_Delta1": 0,
      "Delta1_min_max": [
        17.02234818992452,
        480.9958783333768
      ],
      "dim_ker_Dirac_88": 4,
      "Dirac_min_abs_nonzero": 4.125814851629248,
      "Dirac_max_abs": 21.93161823334927,
      "F1_min_eig": -132.05380939079672
    },
    {
      "regime": "3_bgtd_LC_kappa0",
      "kappa": 0.0,
      "cartan_torsion_norm_F": 0.6705914200455556,
      "covariant_obstruction_D1D0_F": 187.16180230089878,
      "dim_ker_Delta1": 0,
      "Delta1_min_max": [
        16.74879270286786,
        434.42093935463015
      ],
      "dim_ker_Dirac_88": 4,
      "Dirac_min_abs_nonzero": 4.092528888458546,
      "Dirac_max_abs": 20.842767075286098,
      "F1_min_eig": -77.55716761417808
    },
    {
      "regime": "4_bgtd_LC_kappa1",
      "kappa": 1.0,
      "cartan_torsion_norm_F": 0.6705914200455556,
      "covariant_obstruction_D1D0_F": 210.0447684770799,
      "dim_ker_Delta1": 0,
      "Delta1_min_max": [
        21.032582578047705,
        475.69332657390964
      ],
      "dim_ker_Dirac_88": 4,
      "Dirac_min_abs_nonzero": 4.586129367783647,
      "Dirac_max_abs": 21.810394920173035,
      "F1_min_eig": -93.99650456554502
    },
    {
      "regime": "5_bgtd_apex_anti_kappa0",
      "kappa": 0.0,
      "cartan_torsion_norm_F": 1.4753363599803389,
      "covariant_obstruction_D1D0_F": 275.3666975302308,
      "dim_ker_Delta1": 0,
      "Delta1_min_max": [
        10.16563206650255,
        506.23605040905284
      ],
      "dim_ker_Dirac_88": 4,
      "Dirac_min_abs_nonzero": 3.1883588359063872,
      "Dirac_max_abs": 22.4996900069546,
      "F1_min_eig": -161.12886333858495
    },
    {
      "regime": "6_bgtd_apex_anti_kappa1",
      "kappa": 1.0,
      "cartan_torsion_norm_F": 1.4753363599803389,
      "covariant_obstruction_D1D0_F": 288.4191011496745,
      "dim_ker_Delta1": 0,
      "Delta1_min_max": [
        10.490066661398394,
        682.7052872278316
      ],
      "dim_ker_Dirac_88": 4,
      "Dirac_min_abs_nonzero": 3.2388372391027023,
      "Dirac_max_abs": 26.12862964695685,
      "F1_min_eig": -180.00168335212172
    }
  ]
}
`````

## `audits/B7_DIRAC_INDEX_GAP_STABILITY.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_DIRAC_INDEX_GAP_STABILITY.json · Blob SHA: `219aef6a506c6c420ba28b0ed47c7fd16c19e044`

`````json
{
  "audit": "B7_DIRAC_INDEX_GAP_STABILITY",
  "theorem": {
    "domain_dimension_C1": 42,
    "codomain_dimension_C0_plus_C2": 46,
    "index_A_transpose": 4,
    "identity": "dim ker(A^T) - dim ker(A) = 46 - rank(A) - (42 - rank(A)) = 4",
    "protected_cokernel_lower_bound": 4,
    "exact_statement": "For every linear A:R^42->R^46, ind(A^T)=4. If rank(A)=42, then ker(A)=0 and dim ker(A^T)=4.",
    "rank_drop_statement": "If rank(A)=42-s, then dim ker(A)=s and dim ker(A^T)=4+s; the s additional zero modes occur in matched pairs in the 88x88 chiral Dirac operator.",
    "gap_statement": "For a continuous family A(t) on a compact parameter space, if rank(A(t))=42 for every t, then sigma_min(A(t)) has a strictly positive uniform minimum. The Dirac spectrum is 0 (multiplicity 4) and +/- singular values of A(t); Delta_1=A(t)^T A(t) has gap sigma_min(A(t))^2.",
    "status": "PROVED"
  },
  "source_dossier19": {
    "file": "audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json",
    "regimes_rank42": 7,
    "all_seven_regimes_rank42": true,
    "flat_exact_rank_certificate": {
      "scalar_rank": 21,
      "rank_2_flat_rank": 42
    },
    "status": "EXACT_CERTIFICATE_FLAT / NUMERIC_OTHER_REGIMES"
  },
  "kappa_sweeps": {
    "bgtd_LC": {
      "label": "bgtd_LC",
      "sample_count": 10,
      "kappa_samples": [
        -2,
        -1,
        -0.5,
        0,
        0.25,
        0.5,
        0.75,
        1,
        1.5,
        2
      ],
      "rank_A_at_all_samples": 42,
      "lambda_min_Delta1_samples": [
        11.318506675326901,
        13.503925489735972,
        14.99488114316953,
        16.748792702867775,
        17.72349067003183,
        18.762750390032146,
        19.866008197952933,
        21.03258257804758,
        23.552172752820027,
        26.312264673418618
      ],
      "dirac_gap_samples": [
        3.364299,
        3.674769,
        3.872322,
        4.092529,
        4.209928,
        4.331599,
        4.45713,
        4.586129,
        4.853058,
        5.129548
      ],
      "sampled_min_lambda": 11.318506675326901,
      "sampled_min_dirac_gap": 3.364299,
      "sampled_monotone_nondecreasing": true,
      "scope": "NUMERIC_FINITE_SAMPLES_NOT_A_CONTINUOUS_CERTIFICATE"
    },
    "bgtd_apex_anti": {
      "label": "bgtd_apex_anti",
      "sample_count": 10,
      "kappa_samples": [
        -2,
        -1,
        -0.5,
        0,
        0.25,
        0.5,
        0.75,
        1,
        1.5,
        2
      ],
      "rank_A_at_all_samples": 42,
      "lambda_min_Delta1_samples": [
        9.933967745945495,
        9.167336760036916,
        9.706095156874714,
        10.165632066502438,
        10.307813026158442,
        10.401330910072677,
        10.458450780676687,
        10.490066661398492,
        10.509510404952787,
        10.507144296901178
      ],
      "dirac_gap_samples": [
        3.15182,
        3.027761,
        3.115461,
        3.188359,
        3.210578,
        3.225109,
        3.233953,
        3.238837,
        3.241838,
        3.241473
      ],
      "sampled_min_lambda": 9.167336760036916,
      "sampled_min_dirac_gap": 3.027761,
      "sampled_monotone_nondecreasing": false,
      "scope": "NUMERIC_FINITE_SAMPLES_NOT_A_CONTINUOUS_CERTIFICATE"
    }
  },
  "interpretation": {
    "continuous_path_rank": "OPEN_NOT_ESTABLISHED_BY_FINITE_SAMPLING",
    "continuous_gap_lower_bound": "OPEN",
    "monotonicity_on_entire_interval": "OPEN",
    "note": "A finite kappa grid cannot exclude a rank drop or a gap minimum between sample points. In particular, the apex-anti sampled gap is not monotone."
  }
}

`````

## `audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json · Blob SHA: `5adf6dc1b5b4b7019f8a9741d31dbbf4a7e364f4`

`````json
{
  "audit": "B7_DIRAC_INDEX_RANK_GAUGE_AUDIT",
  "flat_exact_rational_rank": {
    "scalar_rank": 21,
    "rank_2_flat_rank": 42
  },
  "regimes": [
    {
      "regime": "0_flat_alpha0_kappa0",
      "rank_A": 42,
      "sigma_min_A": 4.242640687119284,
      "sigma_max_A": 19.949937343259975,
      "accidental_C1_zero_modes": 0,
      "protected_cokernel_dim": 4,
      "kernel_C0_fraction": 0.5,
      "kernel_C2_fraction": 0.5
    },
    {
      "regime": "1_pure_hinge_eta_kappa0",
      "rank_A": 42,
      "sigma_min_A": 4.125814851629258,
      "sigma_max_A": 21.93161823334924,
      "accidental_C1_zero_modes": 0,
      "protected_cokernel_dim": 4,
      "kernel_C0_fraction": 0.368792,
      "kernel_C2_fraction": 0.631208
    },
    {
      "regime": "2_pure_hinge_eta_kappa1",
      "rank_A": 42,
      "sigma_min_A": 4.125814851629262,
      "sigma_max_A": 21.931618233349244,
      "accidental_C1_zero_modes": 0,
      "protected_cokernel_dim": 4,
      "kernel_C0_fraction": 0.368792,
      "kernel_C2_fraction": 0.631208
    },
    {
      "regime": "3_bgtd_LC_kappa0",
      "rank_A": 42,
      "sigma_min_A": 4.092528888458548,
      "sigma_max_A": 20.84276707528608,
      "accidental_C1_zero_modes": 0,
      "protected_cokernel_dim": 4,
      "kernel_C0_fraction": 0.432864,
      "kernel_C2_fraction": 0.567136
    },
    {
      "regime": "4_bgtd_LC_kappa1",
      "rank_A": 42,
      "sigma_min_A": 4.58612936778364,
      "sigma_max_A": 21.810394920173035,
      "accidental_C1_zero_modes": 0,
      "protected_cokernel_dim": 4,
      "kernel_C0_fraction": 0.446358,
      "kernel_C2_fraction": 0.553642
    },
    {
      "regime": "5_bgtd_apex_anti_kappa0",
      "rank_A": 42,
      "sigma_min_A": 3.1883588359064,
      "sigma_max_A": 22.4996900069546,
      "accidental_C1_zero_modes": 0,
      "protected_cokernel_dim": 4,
      "kernel_C0_fraction": 0.23602,
      "kernel_C2_fraction": 0.76398
    },
    {
      "regime": "6_bgtd_apex_anti_kappa1",
      "rank_A": 42,
      "sigma_min_A": 3.238837239102712,
      "sigma_max_A": 26.12862964695684,
      "accidental_C1_zero_modes": 0,
      "protected_cokernel_dim": 4,
      "kernel_C0_fraction": 0.219719,
      "kernel_C2_fraction": 0.780281
    }
  ],
  "kappa_sweep_bgtd_LC": {
    "label": "bgtd_LC",
    "sweep": [
      {
        "kappa": -2.0,
        "rank_A": 42,
        "lambda_min_Delta1": 11.318506675326901,
        "lambda_max_Delta1": 411.9955369683804,
        "obstruction_D1D0_F": 153.62974041451588
      },
      {
        "kappa": -1.0,
        "rank_A": 42,
        "lambda_min_Delta1": 13.503925489735972,
        "lambda_max_Delta1": 418.38854429093374,
        "obstruction_D1D0_F": 167.90067807764962
      },
      {
        "kappa": -0.5,
        "rank_A": 42,
        "lambda_min_Delta1": 14.99488114316953,
        "lambda_max_Delta1": 424.55790744200556,
        "obstruction_D1D0_F": 176.99941729259228
      },
      {
        "kappa": 0.0,
        "rank_A": 42,
        "lambda_min_Delta1": 16.748792702867775,
        "lambda_max_Delta1": 434.42093935463004,
        "obstruction_D1D0_F": 187.16180230089878
      },
      {
        "kappa": 0.25,
        "rank_A": 42,
        "lambda_min_Delta1": 17.72349067003183,
        "lambda_max_Delta1": 441.4539927941023,
        "obstruction_D1D0_F": 192.5899398610433
      },
      {
        "kappa": 0.5,
        "rank_A": 42,
        "lambda_min_Delta1": 18.762750390032146,
        "lambda_max_Delta1": 450.407581222096,
        "obstruction_D1D0_F": 198.22431045344817
      },
      {
        "kappa": 0.75,
        "rank_A": 42,
        "lambda_min_Delta1": 19.866008197952933,
        "lambda_max_Delta1": 461.7040697012492,
        "obstruction_D1D0_F": 204.0478306616244
      },
      {
        "kappa": 1.0,
        "rank_A": 42,
        "lambda_min_Delta1": 21.03258257804758,
        "lambda_max_Delta1": 475.69332657390976,
        "obstruction_D1D0_F": 210.0447684770799
      },
      {
        "kappa": 1.5,
        "rank_A": 42,
        "lambda_min_Delta1": 23.552172752820027,
        "lambda_max_Delta1": 512.2941558055144,
        "obstruction_D1D0_F": 222.50241070616744
      },
      {
        "kappa": 2.0,
        "rank_A": 42,
        "lambda_min_Delta1": 26.312264673418618,
        "lambda_max_Delta1": 559.6393515244174,
        "obstruction_D1D0_F": 235.49613854826302
      }
    ]
  },
  "kappa_sweep_apex_anti": {
    "label": "bgtd_apex_anti",
    "sweep": [
      {
        "kappa": -2.0,
        "rank_A": 42,
        "lambda_min_Delta1": 9.933967745945495,
        "lambda_max_Delta1": 610.459549353149,
        "obstruction_D1D0_F": 314.24479963232744
      },
      {
        "kappa": -1.0,
        "rank_A": 42,
        "lambda_min_Delta1": 9.167336760036916,
        "lambda_max_Delta1": 547.1879719471976,
        "obstruction_D1D0_F": 284.6311475776397
      },
      {
        "kappa": -0.5,
        "rank_A": 42,
        "lambda_min_Delta1": 9.706095156874714,
        "lambda_max_Delta1": 524.2676072363831,
        "obstruction_D1D0_F": 277.2228348410219
      },
      {
        "kappa": 0.0,
        "rank_A": 42,
        "lambda_min_Delta1": 10.165632066502438,
        "lambda_max_Delta1": 506.2360504090529,
        "obstruction_D1D0_F": 275.3666975302308
      },
      {
        "kappa": 0.25,
        "rank_A": 42,
        "lambda_min_Delta1": 10.307813026158442,
        "lambda_max_Delta1": 498.9346352322784,
        "obstruction_D1D0_F": 276.5686941276416
      },
      {
        "kappa": 0.5,
        "rank_A": 42,
        "lambda_min_Delta1": 10.401330910072677,
        "lambda_max_Delta1": 496.900052167528,
        "obstruction_D1D0_F": 279.17350165372704
      },
      {
        "kappa": 0.75,
        "rank_A": 42,
        "lambda_min_Delta1": 10.458450780676687,
        "lambda_max_Delta1": 580.315550215605,
        "obstruction_D1D0_F": 283.1424066986598
      },
      {
        "kappa": 1.0,
        "rank_A": 42,
        "lambda_min_Delta1": 10.490066661398492,
        "lambda_max_Delta1": 682.7052872278321,
        "obstruction_D1D0_F": 288.4191011496745
      },
      {
        "kappa": 1.5,
        "rank_A": 42,
        "lambda_min_Delta1": 10.509510404952787,
        "lambda_max_Delta1": 923.5065054330792,
        "obstruction_D1D0_F": 302.6053861976908
      },
      {
        "kappa": 2.0,
        "rank_A": 42,
        "lambda_min_Delta1": 10.507144296901178,
        "lambda_max_Delta1": 1211.1241894081081,
        "obstruction_D1D0_F": 321.0781362366577
      }
    ]
  },
  "equatorial_gauge_covariance": {
    "G2_commutes_with_K_blk_error": 9.542429867210369e-16,
    "D1_kappa_gauge_covariance_error": 7.222851952903468e-15
  }
}
`````

## `audits/B7_GAUGE_CURVATURE_SYMMETRY_AUDIT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_GAUGE_CURVATURE_SYMMETRY_AUDIT.json · Blob SHA: `e477ef173c57803df5ee2c095786427be4afc222`

`````json
{
  "audit": "B7_GAUGE_CURVATURE_SYMMETRY_AUDIT",
  "status": "EXACT_CERTIFICATE over Q (no BGTD, no BBGN torsion)",
  "gauge_classification": {
    "q_star": {
      "D1_D0_zero": true,
      "ranks": [
        8,
        13
      ],
      "betti": [
        1,
        0,
        1
      ],
      "trace_L0": "1646",
      "trace_L1": "3292",
      "trace_L2": "1646",
      "eigs_L0_min_max": [
        0.0,
        53.924867,
        398.0
      ],
      "eigs_L1_min_max": [
        18.0,
        398.0
      ]
    },
    "q_unif": {
      "D1_D0_zero": true,
      "ranks": [
        8,
        13
      ],
      "betti": [
        1,
        0,
        1
      ],
      "trace_L0": "42",
      "trace_L1": "84",
      "trace_L2": "42",
      "eigs_L0_min_max": [
        0.0,
        2.75302,
        9.0
      ],
      "eigs_L1_min_max": [
        0.75302,
        9.0
      ]
    },
    "q_asym": {
      "D1_D0_zero": true,
      "ranks": [
        8,
        13
      ],
      "betti": [
        1,
        0,
        1
      ],
      "trace_L0": "763",
      "trace_L1": "1526",
      "trace_L2": "763",
      "eigs_L0_min_max": [
        0.0,
        35.317477,
        169.0
      ],
      "eigs_L1_min_max": [
        6.317477,
        169.0
      ]
    },
    "2_q_star": {
      "D1_D0_zero": true,
      "ranks": [
        8,
        13
      ],
      "betti": [
        1,
        0,
        1
      ],
      "trace_L0": "6584",
      "trace_L1": "13168",
      "trace_L2": "6584",
      "eigs_L0_min_max": [
        0.0,
        215.699466,
        1592.0
      ],
      "eigs_L1_min_max": [
        72.0,
        1592.0
      ]
    }
  },
  "edge_curvature_by_type": {
    "equatorial_e": [
      {
        "edge": "e0",
        "endpoints": [
          "v0",
          "v1"
        ],
        "parallel_count": 2,
        "parallel_edges": [
          "e1",
          "e6"
        ],
        "L1_diag": 55,
        "bochner_forman_F1": 38,
        "ricci_abbr_formula": -12
      },
      {
        "edge": "e1",
        "endpoints": [
          "v1",
          "v2"
        ],
        "parallel_count": 2,
        "parallel_edges": [
          "e0",
          "e2"
        ],
        "L1_diag": 175,
        "bochner_forman_F1": 116,
        "ricci_abbr_formula": 81
      },
      {
        "edge": "e2",
        "endpoints": [
          "v2",
          "v3"
        ],
        "parallel_count": 2,
        "parallel_edges": [
          "e1",
          "e3"
        ],
        "L1_diag": 203,
        "bochner_forman_F1": 34,
        "ricci_abbr_formula": 49
      },
      {
        "edge": "e3",
        "endpoints": [
          "v3",
          "v4"
        ],
        "parallel_count": 2,
        "parallel_edges": [
          "e2",
          "e4"
        ],
        "L1_diag": 203,
        "bochner_forman_F1": 34,
        "ricci_abbr_formula": 49
      },
      {
        "edge": "e4",
        "endpoints": [
          "v4",
          "v5"
        ],
        "parallel_count": 2,
        "parallel_edges": [
          "e3",
          "e5"
        ],
        "L1_diag": 175,
        "bochner_forman_F1": 116,
        "ricci_abbr_formula": 81
      },
      {
        "edge": "e5",
        "endpoints": [
          "v5",
          "v6"
        ],
        "parallel_count": 2,
        "parallel_edges": [
          "e4",
          "e6"
        ],
        "L1_diag": 55,
        "bochner_forman_F1": 38,
        "ricci_abbr_formula": -12
      },
      {
        "edge": "e6",
        "endpoints": [
          "v6",
          "v0"
        ],
        "parallel_count": 2,
        "parallel_edges": [
          "e0",
          "e5"
        ],
        "L1_diag": 20,
        "bochner_forman_F1": 8,
        "ricci_abbr_formula": 8
      }
    ],
    "upper_spoke_a": [
      {
        "edge": "a0",
        "endpoints": [
          "A",
          "v0"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a2",
          "a3",
          "a4",
          "a5",
          "b0"
        ],
        "L1_diag": 47,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": -64
      },
      {
        "edge": "a1",
        "endpoints": [
          "A",
          "v1"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a3",
          "a4",
          "a5",
          "a6",
          "b1"
        ],
        "L1_diag": 167,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": 71
      },
      {
        "edge": "a2",
        "endpoints": [
          "A",
          "v2"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a0",
          "a4",
          "a5",
          "a6",
          "b2"
        ],
        "L1_diag": 230,
        "bochner_forman_F1": 12,
        "ricci_abbr_formula": 140
      },
      {
        "edge": "a3",
        "endpoints": [
          "A",
          "v3"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a0",
          "a1",
          "a5",
          "a6",
          "b3"
        ],
        "L1_diag": 315,
        "bochner_forman_F1": 194,
        "ricci_abbr_formula": 249
      },
      {
        "edge": "a4",
        "endpoints": [
          "A",
          "v4"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a0",
          "a1",
          "a2",
          "a6",
          "b4"
        ],
        "L1_diag": 230,
        "bochner_forman_F1": 12,
        "ricci_abbr_formula": 140
      },
      {
        "edge": "a5",
        "endpoints": [
          "A",
          "v5"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a0",
          "a1",
          "a2",
          "a3",
          "b5"
        ],
        "L1_diag": 167,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": 71
      },
      {
        "edge": "a6",
        "endpoints": [
          "A",
          "v6"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a1",
          "a2",
          "a3",
          "a4",
          "b6"
        ],
        "L1_diag": 47,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": -64
      }
    ],
    "lower_spoke_b": [
      {
        "edge": "b0",
        "endpoints": [
          "B",
          "v0"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a0",
          "b2",
          "b3",
          "b4",
          "b5"
        ],
        "L1_diag": 47,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": -64
      },
      {
        "edge": "b1",
        "endpoints": [
          "B",
          "v1"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a1",
          "b3",
          "b4",
          "b5",
          "b6"
        ],
        "L1_diag": 167,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": 71
      },
      {
        "edge": "b2",
        "endpoints": [
          "B",
          "v2"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a2",
          "b0",
          "b4",
          "b5",
          "b6"
        ],
        "L1_diag": 230,
        "bochner_forman_F1": 12,
        "ricci_abbr_formula": 140
      },
      {
        "edge": "b3",
        "endpoints": [
          "B",
          "v3"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a3",
          "b0",
          "b1",
          "b5",
          "b6"
        ],
        "L1_diag": 315,
        "bochner_forman_F1": 194,
        "ricci_abbr_formula": 249
      },
      {
        "edge": "b4",
        "endpoints": [
          "B",
          "v4"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a4",
          "b0",
          "b1",
          "b2",
          "b6"
        ],
        "L1_diag": 230,
        "bochner_forman_F1": 12,
        "ricci_abbr_formula": 140
      },
      {
        "edge": "b5",
        "endpoints": [
          "B",
          "v5"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a5",
          "b0",
          "b1",
          "b2",
          "b3"
        ],
        "L1_diag": 167,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": 71
      },
      {
        "edge": "b6",
        "endpoints": [
          "B",
          "v6"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a6",
          "b1",
          "b2",
          "b3",
          "b4"
        ],
        "L1_diag": 47,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": -64
      }
    ]
  },
  "symmetry_audit": {
    "aut_B7_order": 28,
    "stab_q_star_order": 4,
    "index_aut_over_stab": 7,
    "stabilizer_elements": [
      {
        "A": "A",
        "B": "B",
        "eq_image": [
          "v0",
          "v1",
          "v2",
          "v3",
          "v4",
          "v5",
          "v6"
        ]
      },
      {
        "A": "A",
        "B": "B",
        "eq_image": [
          "v6",
          "v5",
          "v4",
          "v3",
          "v2",
          "v1",
          "v0"
        ]
      },
      {
        "A": "B",
        "B": "A",
        "eq_image": [
          "v0",
          "v1",
          "v2",
          "v3",
          "v4",
          "v5",
          "v6"
        ]
      },
      {
        "A": "B",
        "B": "A",
        "eq_image": [
          "v6",
          "v5",
          "v4",
          "v3",
          "v2",
          "v1",
          "v0"
        ]
      }
    ]
  }
}
`````

## `audits/B7_KANIADAKIS_PAIR_DEFORMATION.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_KANIADAKIS_PAIR_DEFORMATION.json · Blob SHA: `17caa9734491777bf35c95a8129de01595d580a5`

`````json
{
  "audit": "B7_KANIADAKIS_PAIR_DEFORMATION",
  "status": "GENERATED_BY_SCRIPT"
}

`````


## `audits/B7_KANIADAKIS_RECTANGULAR_OPERATOR.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_KANIADAKIS_RECTANGULAR_OPERATOR.json · Blob SHA: `2c8d8a192d42509d767bc645ee591850c6281a89`

`````json
{
  "audit": "B7_KANIADAKIS_RECTANGULAR_OPERATOR",
  "construction": {
    "A_shape": [
      46,
      42
    ],
    "polar_decomposition": "A=U(A^T A)^(1/2)",
    "deformed_operator": "A_kappa,t=U*g_kappa,t(A^T A)^(1/2)",
    "g": "1-exp_kappa_K(-t*lambda)",
    "kappa_BBGN_and_kappa_K_independent": true
  },
  "theorem": {
    "if_rank_A_42": {
      "rank_deformed_A": 42,
      "kernel_dimension": 0,
      "cokernel_dimension": 4,
      "image_preserved": true,
      "kernel_preserved": true,
      "transpose_index": 4,
      "minimum_singular_value": "sqrt(1-exp_kappa_K(-t*sigma_min(A)^2))"
    },
    "status": "PROVED_CONDITIONALLY_ON_FULL_COLUMN_RANK_OF_INPUT_A"
  },
  "source_dossier19": {
    "flat_exact_rank_certificate": {
      "scalar_rank": 21,
      "rank_2_flat_rank": 42
    },
    "finite_regimes_rank42": 7,
    "scope": "FLAT_EXACT_CERTIFICATE / OTHER_REGIMES_NUMERIC"
  },
  "sweeps": {
    "bgtd_LC": {
      "label": "bgtd_LC",
      "bbgn_kappa_samples": [
        -2,
        -1,
        -0.5,
        0,
        0.25,
        0.5,
        0.75,
        1,
        1.5,
        2
      ],
      "lambda_min_AstarA_samples": [
        11.318506675326901,
        13.503925489735972,
        14.99488114316953,
        16.748792702867775,
        17.72349067003183,
        18.762750390032146,
        19.866008197952933,
        21.03258257804758,
        23.552172752820027,
        26.312264673418618
      ],
      "kappa_K_grid": [
        0,
        0.2,
        0.5,
        0.8
      ],
      "time_scale": 1,
      "transformed": {
        "0": {
          "kappa_K": 0,
          "minimum_singular_gap_samples": [
            0.999993926957,
            0.999999317206,
            0.999999846264,
            0.999999973389,
            0.999999989959,
            0.999999996449,
            0.999999998822,
            0.999999999633,
            0.99999999997,
            0.999999999998
          ],
          "sampled_minimum": 0.999993926957,
          "positive_and_below_one": true
        },
        "0.2": {
          "kappa_K": 0.2,
          "minimum_singular_gap_samples": [
            0.999790667145,
            0.999907631399,
            0.999943638955,
            0.999966740112,
            0.999974651087,
            0.999980741247,
            0.999985394348,
            0.999988929675,
            0.999993625392,
            0.999996297141
          ],
          "sampled_minimum": 0.999790667145,
          "positive_and_below_one": true
        },
        "0.5": {
          "kappa_K": 0.5,
          "minimum_singular_gap_samples": [
            0.996149415754,
            0.997284088266,
            0.997793388583,
            0.998228635637,
            0.9984170641,
            0.998586723457,
            0.998738665659,
            0.998874170897,
            0.999101451407,
            0.999279625829
          ],
          "sampled_minimum": 0.996149415754,
          "positive_and_below_one": true
        },
        "0.8": {
          "kappa_K": 0.8,
          "minimum_singular_gap_samples": [
            0.986576662781,
            0.989237100864,
            0.990559272801,
            0.991779941334,
            0.992341816471,
            0.99286901911,
            0.993361205389,
            0.9938188421,
            0.994635046438,
            0.995329842765
          ],
          "sampled_minimum": 0.986576662781,
          "positive_and_below_one": true
        }
      },
      "scope": "NUMERIC_FINITE_SAMPLES"
    },
    "bgtd_apex_anti": {
      "label": "bgtd_apex_anti",
      "bbgn_kappa_samples": [
        -2,
        -1,
        -0.5,
        0,
        0.25,
        0.5,
        0.75,
        1,
        1.5,
        2
      ],
      "lambda_min_AstarA_samples": [
        9.933967745945495,
        9.167336760036916,
        9.706095156874714,
        10.165632066502438,
        10.307813026158442,
        10.401330910072677,
        10.458450780676687,
        10.490066661398492,
        10.509510404952787,
        10.507144296901178
      ],
      "kappa_K_grid": [
        0,
        0.2,
        0.5,
        0.8
      ],
      "time_scale": 1,
      "transformed": {
        "0": {
          "kappa_K": 0,
          "minimum_singular_gap_samples": [
            0.999975750215,
            0.999947801554,
            0.999969543987,
            0.999980764819,
            0.999983314189,
            0.999984803881,
            0.999985647563,
            0.999986094233,
            0.999986362003,
            0.999986329696
          ],
          "sampled_minimum": 0.999947801554,
          "positive_and_below_one": true
        },
        "0.2": {
          "kappa_K": 0.2,
          "minimum_singular_gap_samples": [
            0.999622344045,
            0.99946098898,
            0.999581197126,
            0.999659379007,
            0.999679987921,
            0.999692742179,
            0.999700237241,
            0.999704292916,
            0.999706754983,
            0.999706456672
          ],
          "sampled_minimum": 0.99946098898,
          "positive_and_below_one": true
        },
        "0.5": {
          "kappa_K": 0.5,
          "minimum_singular_gap_samples": [
            0.995021068755,
            0.994170979745,
            0.9947888024,
            0.995241719923,
            0.995369992712,
            0.9954515699,
            0.995500345796,
            0.995527008415,
            0.995543288986,
            0.995541312534
          ],
          "sampled_minimum": 0.994170979745,
          "positive_and_below_one": true
        },
        "0.8": {
          "kappa_K": 0.8,
          "minimum_singular_gap_samples": [
            0.984197511855,
            0.982528884496,
            0.983732373776,
            0.984646465028,
            0.984910808956,
            0.985080260228,
            0.985182086967,
            0.985237913005,
            0.985272058713,
            0.985267911108
          ],
          "sampled_minimum": 0.982528884496,
          "positive_and_below_one": true
        }
      },
      "scope": "NUMERIC_FINITE_SAMPLES"
    }
  },
  "limitations": {
    "continuous_rank_of_original_BBGN_family": "OPEN",
    "D1D0_defect_compatibility": "OPEN",
    "torsion_relation": "OPEN"
  }
}
`````


## `audits/B7_KANIADAKIS_SPECTRAL_DEFORMATION.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_KANIADAKIS_SPECTRAL_DEFORMATION.json · Blob SHA: `35d0dbc8a89c5eb43ecd1184471fa047a1a6cb9d`

`````json
{
  "audit": "B7_KANIADAKIS_SPECTRAL_DEFORMATION",
  "operator": {
    "A_shape": [
      46,
      42
    ],
    "H": "A A^T",
    "H_shape": [
      46,
      46
    ],
    "conditional_rank_H": 42,
    "conditional_kernel_dimension_H": 4
  },
  "definition": {
    "exp_kappa": "exp(asinh(kappa_K*x)/kappa_K), with exp_0(x)=exp(x)",
    "G": "I - exp_kappa_K(-t H)",
    "gap": "1 - exp_kappa_K(-t*lambda_min_positive(H))",
    "kappa_K_grid": [
      0,
      0.2,
      0.5,
      0.8
    ],
    "time_scale": 1
  },
  "theorem": {
    "kernel_preserved": true,
    "rank_preserved": true,
    "zero_modes_if_rank_A_42": 4,
    "gap_positive_if_rank_A_42": true,
    "status": "PROVED_CONDITIONALLY_ON_RANK_42"
  },
  "source_dossier19": {
    "file": "audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json",
    "flat_rank_certificate": {
      "scalar_rank": 21,
      "rank_2_flat_rank": 42
    },
    "finite_regimes_rank42": 7,
    "scope": "FLAT_EXACT_CERTIFICATE / OTHER_REGIMES_NUMERIC"
  },
  "sweeps": {
    "bgtd_LC": {
      "label": "bgtd_LC",
      "bbgn_kappa_samples": [
        -2,
        -1,
        -0.5,
        0,
        0.25,
        0.5,
        0.75,
        1,
        1.5,
        2
      ],
      "lambda_min_AstarA_samples": [
        11.318506675326901,
        13.503925489735972,
        14.99488114316953,
        16.748792702867775,
        17.72349067003183,
        18.762750390032146,
        19.866008197952933,
        21.03258257804758,
        23.552172752820027,
        26.312264673418618
      ],
      "sample_count": 10,
      "kappa_K_grid": [
        0,
        0.2,
        0.5,
        0.8
      ],
      "time_scale": 1,
      "transformed_gaps": {
        "0": {
          "kappa_K": 0,
          "gap_samples": [
            0.999987853952,
            0.999998634412,
            0.999999692528,
            0.999999946778,
            0.999999979919,
            0.999999992897,
            0.999999997643,
            0.999999999266,
            0.999999999941,
            0.999999999996
          ],
          "sampled_min_gap": 0.999987853952,
          "positive_at_all_samples": true,
          "scope": "NUMERIC_TRANSFORM_OF_DOSSIER19_SAMPLES"
        },
        "0.2": {
          "kappa_K": 0.2,
          "gap_samples": [
            0.99958137811,
            0.99981527133,
            0.999887281086,
            0.999933481331,
            0.999949302817,
            0.999961482866,
            0.999970788908,
            0.999977859472,
            0.999987250825,
            0.999992594296
          ],
          "sampled_min_gap": 0.99958137811,
          "positive_at_all_samples": true,
          "scope": "NUMERIC_TRANSFORM_OF_DOSSIER19_SAMPLES"
        },
        "0.5": {
          "kappa_K": 0.5,
          "gap_samples": [
            0.992313658506,
            0.994575552708,
            0.995591646299,
            0.996460409006,
            0.996836633887,
            0.997175444265,
            0.997478922282,
            0.997749609285,
            0.998203710203,
            0.998559770598
          ],
          "sampled_min_gap": 0.992313658506,
          "positive_at_all_samples": true,
          "scope": "NUMERIC_TRANSFORM_OF_DOSSIER19_SAMPLES"
        },
        "0.8": {
          "kappa_K": 0.8,
          "gap_samples": [
            0.973333511543,
            0.978590041727,
            0.981207672932,
            0.983627452032,
            0.984742280718,
            0.985788889109,
            0.986766484373,
            0.987675890912,
            0.989298875603,
            0.990681495899
          ],
          "sampled_min_gap": 0.973333511543,
          "positive_at_all_samples": true,
          "scope": "NUMERIC_TRANSFORM_OF_DOSSIER19_SAMPLES"
        }
      },
      "rank_status": "NUMERIC_AT_FINITE_BBGN_SAMPLES"
    },
    "bgtd_apex_anti": {
      "label": "bgtd_apex_anti",
      "bbgn_kappa_samples": [
        -2,
        -1,
        -0.5,
        0,
        0.25,
        0.5,
        0.75,
        1,
        1.5,
        2
      ],
      "lambda_min_AstarA_samples": [
        9.933967745945495,
        9.167336760036916,
        9.706095156874714,
        10.165632066502438,
        10.307813026158442,
        10.401330910072677,
        10.458450780676687,
        10.490066661398492,
        10.509510404952787,
        10.507144296901178
      ],
      "sample_count": 10,
      "kappa_K_grid": [
        0,
        0.2,
        0.5,
        0.8
      ],
      "time_scale": 1,
      "transformed_gaps": {
        "0": {
          "kappa_K": 0,
          "gap_samples": [
            0.999951501018,
            0.999895605833,
            0.999939088901,
            0.999961530009,
            0.999966628657,
            0.999969607993,
            0.999971295331,
            0.999972188659,
            0.999972724192,
            0.999972659578
          ],
          "sampled_min_gap": 0.999895605833,
          "positive_at_all_samples": true,
          "scope": "NUMERIC_TRANSFORM_OF_DOSSIER19_SAMPLES"
        },
        "0.2": {
          "kappa_K": 0.2,
          "gap_samples": [
            0.999244830714,
            0.998922268492,
            0.999162569647,
            0.999318874036,
            0.99936007825,
            0.999385578765,
            0.999400564341,
            0.999408673275,
            0.999413595959,
            0.999412999511
          ],
          "sampled_min_gap": 0.998922268492,
          "positive_at_all_samples": true,
          "scope": "NUMERIC_TRANSFORM_OF_DOSSIER19_SAMPLES"
        },
        "0.5": {
          "kappa_K": 0.5,
          "gap_samples": [
            0.990066927267,
            0.988375936967,
            0.98960476138,
            0.990506081076,
            0.990761422392,
            0.990923828016,
            0.99102093848,
            0.991074024483,
            0.991106440245,
            0.991102504962
          ],
          "sampled_min_gap": 0.988375936967,
          "positive_at_all_samples": true,
          "scope": "NUMERIC_TRANSFORM_OF_DOSSIER19_SAMPLES"
        },
        "0.8": {
          "kappa_K": 0.8,
          "gap_samples": [
            0.968644742342,
            0.965363008869,
            0.967729383215,
            0.969528661092,
            0.970049301598,
            0.970383119091,
            0.970583744481,
            0.970693745223,
            0.970761029681,
            0.970752856658
          ],
          "sampled_min_gap": 0.965363008869,
          "positive_at_all_samples": true,
          "scope": "NUMERIC_TRANSFORM_OF_DOSSIER19_SAMPLES"
        }
      },
      "rank_status": "NUMERIC_AT_FINITE_BBGN_SAMPLES"
    }
  },
  "limitations": {
    "continuous_BBGN_rank": "OPEN",
    "monotonicity_in_kappa_K": "NOT_CLAIMED",
    "semigroup_for_nonzero_kappa_K": "GENERALLY_FALSE",
    "torsion_defect_identity": "OPEN",
    "note": "The Kaniadakis parameter kappa_K is independent of the BBGN sweep parameter. Finite samples do not certify a continuous rank or gap bound."
  }
}
`````


## `audits/B7_NILPOTENCY_DEFECT_THEOREM.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_NILPOTENCY_DEFECT_THEOREM.json · Blob SHA: `bc6c6a72b68310d87f8ddd1cde2adff9c93cd8d4`

`````json
{
  "audit": "B7_NILPOTENCY_DEFECT_THEOREM",
  "exact_rational_det_check": {
    "exact_det_identity_verified_over_Q": true,
    "test_det_value": "30361/11025"
  },
  "regimes": [
    {
      "regime": "0_flat_alpha0_kappa0",
      "kappa": 0.0,
      "min_det_M_t": 1.0,
      "max_det_M_t": 1.0,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 0.0,
      "rank_R_alpha": 0,
      "rank_R_alpha_kappa": 0,
      "norm_R_alpha_F": 0.0,
      "norm_R_alpha_kappa_F": 0.0
    },
    {
      "regime": "0b_flat_alpha0_kappa1_deformed_complex",
      "kappa": 1.0,
      "min_det_M_t": 1.2205545676993723,
      "max_det_M_t": 2.2854862248656937,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 3.6830299733111293e-14,
      "rank_R_alpha": 0,
      "rank_R_alpha_kappa": 0,
      "norm_R_alpha_F": 0.0,
      "norm_R_alpha_kappa_F": 3.6830299733111293e-14
    },
    {
      "regime": "1_pure_hinge_eta_kappa0",
      "kappa": 0.0,
      "min_det_M_t": 1.0,
      "max_det_M_t": 1.0,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 0.0,
      "rank_R_alpha": 14,
      "rank_R_alpha_kappa": 14,
      "norm_R_alpha_F": 270.7778086565605,
      "norm_R_alpha_kappa_F": 270.7778086565605
    },
    {
      "regime": "2_pure_hinge_eta_kappa1",
      "kappa": 1.0,
      "min_det_M_t": 0.9999999999999996,
      "max_det_M_t": 1.0,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 3.2659152700553926e-14,
      "rank_R_alpha": 14,
      "rank_R_alpha_kappa": 14,
      "norm_R_alpha_F": 270.7778086565605,
      "norm_R_alpha_kappa_F": 270.7778086565605
    },
    {
      "regime": "3_bgtd_LC_kappa0",
      "kappa": 0.0,
      "min_det_M_t": 1.0,
      "max_det_M_t": 1.0,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 0.0,
      "rank_R_alpha": 14,
      "rank_R_alpha_kappa": 14,
      "norm_R_alpha_F": 187.16180230089878,
      "norm_R_alpha_kappa_F": 187.16180230089878
    },
    {
      "regime": "4_bgtd_LC_kappa1",
      "kappa": 1.0,
      "min_det_M_t": 1.2594742740458604,
      "max_det_M_t": 1.2594742740458627,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 4.0040240221657734e-14,
      "rank_R_alpha": 14,
      "rank_R_alpha_kappa": 14,
      "norm_R_alpha_F": 187.16180230089878,
      "norm_R_alpha_kappa_F": 210.0447684770799
    },
    {
      "regime": "5_bgtd_apex_anti_kappa0",
      "kappa": 0.0,
      "min_det_M_t": 1.0,
      "max_det_M_t": 1.0,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 0.0,
      "rank_R_alpha": 14,
      "rank_R_alpha_kappa": 14,
      "norm_R_alpha_F": 275.3666975302308,
      "norm_R_alpha_kappa_F": 275.3666975302308
    },
    {
      "regime": "6_bgtd_apex_anti_kappa1",
      "kappa": 1.0,
      "min_det_M_t": 0.8447414764983499,
      "max_det_M_t": 2.049526597378862,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 5.1204355134038793e-14,
      "rank_R_alpha": 14,
      "rank_R_alpha_kappa": 14,
      "norm_R_alpha_F": 275.3666975302308,
      "norm_R_alpha_kappa_F": 288.4191011496745
    }
  ]
}
`````


## `audits/B7_ORBITS_AND_SELECTION_AUDIT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_ORBITS_AND_SELECTION_AUDIT.json · Blob SHA: `7fbcc99824a29d31814329235113c4ac20025cf6`

`````json
{
  "audit": "B7_ORBITS_AND_SELECTION_AUDIT",
  "status": "EXACT_CERTIFICATE over Q",
  "c7_invariant_impossibility": {
    "r=1": {
      "F1_equatorial": [
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "F1_spokes": [
        -1,
        -1,
        -1,
        -1,
        -1,
        -1,
        -1
      ],
      "min_F1": -1,
      "trace_L0": 42
    },
    "r=2": {
      "F1_equatorial": [
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "F1_spokes": [
        -1,
        -1,
        -1,
        -1,
        -1,
        -1,
        -1
      ],
      "min_F1": -1,
      "trace_L0": 84
    },
    "r=3": {
      "F1_equatorial": [
        18,
        18,
        18,
        18,
        18,
        18,
        18
      ],
      "F1_spokes": [
        -1,
        -1,
        -1,
        -1,
        -1,
        -1,
        -1
      ],
      "min_F1": -1,
      "trace_L0": 154
    },
    "r=5": {
      "F1_equatorial": [
        50,
        50,
        50,
        50,
        50,
        50,
        50
      ],
      "F1_spokes": [
        -1,
        -1,
        -1,
        -1,
        -1,
        -1,
        -1
      ],
      "min_F1": -1,
      "trace_L0": 378
    },
    "r=10": {
      "F1_equatorial": [
        200,
        200,
        200,
        200,
        200,
        200,
        200
      ],
      "F1_spokes": [
        -1,
        -1,
        -1,
        -1,
        -1,
        -1,
        -1
      ],
      "min_F1": -1,
      "trace_L0": 1428
    }
  },
  "orbit_of_qstar_size": 7,
  "orbit_of_qstar": [
    {
      "shift": 0,
      "eq_weights": [
        1,
        6,
        11,
        8,
        11,
        6,
        1
      ],
      "sorted_F1_multiset": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        8,
        12,
        12,
        12,
        12,
        34,
        34,
        38,
        38,
        116,
        116,
        194,
        194
      ],
      "trace_L0": 1646
    },
    {
      "shift": 1,
      "eq_weights": [
        1,
        1,
        6,
        11,
        8,
        11,
        6
      ],
      "sorted_F1_multiset": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        8,
        12,
        12,
        12,
        12,
        34,
        34,
        38,
        38,
        116,
        116,
        194,
        194
      ],
      "trace_L0": 1646
    },
    {
      "shift": 2,
      "eq_weights": [
        6,
        1,
        1,
        6,
        11,
        8,
        11
      ],
      "sorted_F1_multiset": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        8,
        12,
        12,
        12,
        12,
        34,
        34,
        38,
        38,
        116,
        116,
        194,
        194
      ],
      "trace_L0": 1646
    },
    {
      "shift": 3,
      "eq_weights": [
        11,
        6,
        1,
        1,
        6,
        11,
        8
      ],
      "sorted_F1_multiset": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        8,
        12,
        12,
        12,
        12,
        34,
        34,
        38,
        38,
        116,
        116,
        194,
        194
      ],
      "trace_L0": 1646
    },
    {
      "shift": 4,
      "eq_weights": [
        8,
        11,
        6,
        1,
        1,
        6,
        11
      ],
      "sorted_F1_multiset": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        8,
        12,
        12,
        12,
        12,
        34,
        34,
        38,
        38,
        116,
        116,
        194,
        194
      ],
      "trace_L0": 1646
    },
    {
      "shift": 5,
      "eq_weights": [
        11,
        8,
        11,
        6,
        1,
        1,
        6
      ],
      "sorted_F1_multiset": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        8,
        12,
        12,
        12,
        12,
        34,
        34,
        38,
        38,
        116,
        116,
        194,
        194
      ],
      "trace_L0": 1646
    },
    {
      "shift": 6,
      "eq_weights": [
        6,
        11,
        8,
        11,
        6,
        1,
        1
      ],
      "sorted_F1_multiset": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        8,
        12,
        12,
        12,
        12,
        34,
        34,
        38,
        38,
        116,
        116,
        194,
        194
      ],
      "trace_L0": 1646
    }
  ],
  "candidate_comparison": {
    "q_star": {
      "weights": [
        1,
        6,
        11,
        8,
        11,
        6,
        1,
        3
      ],
      "min_F1": 2,
      "max_F1": 194,
      "all_positive": true,
      "F1_equatorial": [
        38,
        116,
        34,
        34,
        116,
        38,
        8
      ],
      "F1_spokes": [
        2,
        2,
        12,
        194,
        12,
        2,
        2
      ],
      "trace_L0": 1646
    },
    "q_alt_v3_9": {
      "weights": [
        1,
        6,
        11,
        9,
        11,
        6,
        1,
        3
      ],
      "min_F1": -4,
      "max_F1": 197,
      "all_positive": false,
      "F1_equatorial": [
        38,
        110,
        45,
        45,
        110,
        38,
        8
      ],
      "F1_spokes": [
        1,
        -4,
        29,
        197,
        29,
        -4,
        1
      ],
      "trace_L0": 1714
    },
    "q_alt_scaled_2": {
      "weights": [
        2,
        12,
        22,
        16,
        22,
        12,
        2,
        6
      ],
      "min_F1": 8,
      "max_F1": 776,
      "all_positive": true,
      "F1_equatorial": [
        152,
        464,
        136,
        136,
        464,
        152,
        32
      ],
      "F1_spokes": [
        8,
        8,
        48,
        776,
        48,
        8,
        8
      ],
      "trace_L0": 6584
    },
    "q_alt_smaller_sum": {
      "weights": [
        1,
        5,
        9,
        7,
        9,
        5,
        1,
        3
      ],
      "min_F1": -3,
      "max_F1": 127,
      "all_positive": false,
      "F1_equatorial": [
        30,
        80,
        32,
        32,
        80,
        30,
        10
      ],
      "F1_spokes": [
        -3,
        -3,
        11,
        127,
        11,
        -3,
        -3
      ],
      "trace_L0": 1178
    },
    "q_alt_min_check": {
      "weights": [
        1,
        4,
        7,
        5,
        7,
        4,
        1,
        2
      ],
      "min_F1": -5,
      "max_F1": 73,
      "all_positive": false,
      "F1_equatorial": [
        14,
        46,
        13,
        13,
        46,
        14,
        2
      ],
      "F1_spokes": [
        -5,
        -2,
        -1,
        73,
        -1,
        -2,
        -5
      ],
      "trace_L0": 684
    }
  },
  "grid_positive_F1_count_a1_b1to9_c1to12_d1to11_r1to5": 3,
  "smallest_sum_positive_solutions": [
    {
      "vec": [
        1,
        6,
        11,
        8,
        3
      ],
      "sum_q": 50,
      "min_F1": 2,
      "max_F1": 194
    },
    {
      "vec": [
        1,
        6,
        11,
        8,
        4
      ],
      "sum_q": 52,
      "min_F1": 2,
      "max_F1": 194
    },
    {
      "vec": [
        1,
        6,
        11,
        8,
        5
      ],
      "sum_q": 54,
      "min_F1": 2,
      "max_F1": 194
    }
  ]
}
`````


## `audits/B7_TO_Q6_CARTAN_TORSION_BRIDGE.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_TO_Q6_CARTAN_TORSION_BRIDGE.json · Blob SHA: `dab690112d5990b530fedc26513907a587684d40`

`````json
{
  "audit": "B7_TO_Q6_CARTAN_TORSION_BRIDGE",
  "status": "EXACT_CERTIFICATE over Z/Q",
  "q6_torsion_summary": {
    "total_squares": 240,
    "nonzero_torsion_squares": 96,
    "antipodal_active_pairs": 48,
    "nonzero_by_fano_sector_support": {
      "fano_L_7+origin_1": 3,
      "fano_R_7+origin_1": 3,
      "fano_R_7+mixed_49": 21,
      "fano_R_7": 3,
      "fano_L_7": 3,
      "fano_L_7+mixed_49": 21,
      "mixed_49": 42
    }
  },
  "t386_7_cycle_z_pairing": {
    "c012_nonzero_faces": 6,
    "c345_nonzero_faces": 6,
    "c012_torsion_integral": [
      0,
      0,
      0,
      0,
      0,
      0
    ],
    "minus_c345_torsion_integral": [
      0,
      0,
      0,
      0,
      0,
      0
    ],
    "z_total_torsion_integral": [
      0,
      0,
      0,
      0,
      0,
      0
    ]
  }
}
`````


## `audits/B7_UNIQUENESS_ISOMETRY_GAUGE_AUDIT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_UNIQUENESS_ISOMETRY_GAUGE_AUDIT.json · Blob SHA: `be1268e5b22c81ac717834d36bda9cb7192e8620`

`````json
{
  "audit": "B7_UNIQUENESS_ISOMETRY_GAUGE_AUDIT",
  "expanded_minimality": {
    "box": "a=1, b in [1,15], c in [1,20], d in [1,20], r in [1,8] (48,000 vectors)",
    "total_positive_F1_solutions": 632,
    "unique_min_by_sum_q": {
      "vec": [
        1,
        6,
        11,
        8,
        3
      ],
      "sum_q": 50,
      "trace_L0": 1646,
      "min_F1": 2,
      "max_F1": 194
    },
    "unique_min_by_trace_L0": {
      "vec": [
        1,
        6,
        11,
        8,
        3
      ],
      "sum_q": 50,
      "trace_L0": 1646,
      "min_F1": 2,
      "max_F1": 194
    },
    "top5_by_sum_q": [
      {
        "vec": [
          1,
          6,
          11,
          8,
          3
        ],
        "sum_q": 50,
        "trace_L0": 1646,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          6,
          11,
          8,
          4
        ],
        "sum_q": 52,
        "trace_L0": 1744,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          6,
          11,
          8,
          5
        ],
        "sum_q": 54,
        "trace_L0": 1870,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          6,
          11,
          8,
          6
        ],
        "sum_q": 56,
        "trace_L0": 2024,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          7,
          13,
          9,
          3
        ],
        "sum_q": 57,
        "trace_L0": 2202,
        "min_F1": 6,
        "max_F1": 275
      }
    ],
    "top5_by_trace_L0": [
      {
        "vec": [
          1,
          6,
          11,
          8,
          3
        ],
        "sum_q": 50,
        "trace_L0": 1646,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          6,
          11,
          8,
          4
        ],
        "sum_q": 52,
        "trace_L0": 1744,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          6,
          11,
          8,
          5
        ],
        "sum_q": 54,
        "trace_L0": 1870,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          6,
          11,
          8,
          6
        ],
        "sum_q": 56,
        "trace_L0": 2024,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          7,
          13,
          9,
          3
        ],
        "sum_q": 57,
        "trace_L0": 2202,
        "min_F1": 6,
        "max_F1": 275
      }
    ]
  },
  "isometric_automorphisms": {
    "aut_B7_verified": 28,
    "max_frobenius_error_D0_isometry": 0.0,
    "max_frobenius_error_D1_isometry": 0.0
  },
  "equatorial_torsion_gauge_proof": {
    "delta_rad": 0.25,
    "G0_G1_G2_orthogonal": true,
    "frobenius_error_G1_D0_G0T_minus_D0eq": 3.618189411527534e-15,
    "frobenius_error_G2_D1_G1T_minus_D1eq": 3.614624287906422e-15
  }
}
`````


## `audits/Q6_ANISOTROPIC_TRANSPORT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_ANISOTROPIC_TRANSPORT.json · Blob SHA: `32a5cf68ec84673f0fb258da92d1a25049eedd65`

`````json
{
  "model": "cubical 6-cube = T_L x T_R, Q6 = F_2^3 x F_2^3",
  "vertex_level": {
    "U": {
      "max_commutator": 0.0,
      "per_sector": {
        "1": 0.0,
        "7_L": 0.0,
        "7_R": 0.0,
        "49": 0.0
      },
      "preserves": true
    },
    "D": {
      "max_commutator": 2.793781717603963e-15,
      "per_sector": {
        "1": 5.072516540831925e-16,
        "7_L": 1.4946190626693996e-15,
        "7_R": 1.6537875057045006e-15,
        "49": 2.793781717603963e-15
      },
      "preserves": true
    },
    "F": {
      "max_commutator": 4.905881413112913e-15,
      "per_sector": {
        "1": 8.050163676360873e-16,
        "7_L": 2.363841935472695e-15,
        "7_R": 2.9466125506308334e-15,
        "49": 4.905881413112913e-15
      },
      "preserves": true
    },
    "O": {
      "max_commutator": 3.3941125496954245,
      "per_sector": {
        "1": 1.51566791800351e-15,
        "7_L": 2.3999999999999972,
        "7_R": 2.3999999999999986,
        "49": 3.3941125496954245
      },
      "preserves": false
    },
    "R": {
      "max_commutator": 3.5456391285187165,
      "per_sector": {
        "1": 7.165856912408805e-16,
        "7_L": 2.4148158248534033,
        "7_R": 2.5961936294738384,
        "49": 3.5456391285187165
      },
      "preserves": false
    },
    "criterion": "sector preserved iff edge weights do not depend on the OTHER factor's coordinates (same-factor dependence OK)"
  },
  "edge_level_k1": {
    "U": {
      "max_commutator": 0.0,
      "preserves": true
    },
    "D": {
      "max_commutator": 1.5059797815742444e-15,
      "preserves": true
    },
    "F": {
      "max_commutator": 1.1644117316690922e-15,
      "preserves": true
    },
    "O": {
      "max_commutator": 1.630819315913467,
      "preserves": false
    },
    "R": {
      "max_commutator": 6.325893110791991,
      "preserves": false
    },
    "criterion": "edge purity grading preserved under the same factor-respecting weight condition"
  },
  "verdict": {
    "vertex": "ANOVA sectors {1,7L,7R,49} preserved iff weights avoid other-factor dependence -- see vertex_level table",
    "edge": "purity grading {same,mixed}x{L,R} preserved under factor-respecting anisotropy -- see edge_level_k1 table",
    "anisotropic_transport_theorem": "factor-structured anisotropy (weights constant on each factor's coordinates) transports the sector decomposition EXACTLY; generic position-dependent anisotropy leaks across sectors -- the transport defect is precisely the other-factor weight dependence",
    "literature": "FEEC diagonal Hodge/Laplacian (Arnold-Falk-Winther); anisotropic diffusion tensors preserve product grading iff block-diagonal w.r.t. factors"
  }
}
`````


## `audits/Q6_BBGN_FANO_SHEAF_BENCHMARK.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_BBGN_FANO_SHEAF_BENCHMARK.json · Blob SHA: `98f11967cf508c39d720470b434585d540c576ae`

`````json
{
  "audit": "Q6_BBGN_FANO_SHEAF_BENCHMARK",
  "status": "NUMERIC synthetic benchmark across 5 seeds with 95% CI",
  "seeds": [
    202601,
    202602,
    202603,
    202604,
    202605
  ],
  "parameter_and_flops": {
    "stalk_dim": 4,
    "linear_64x64_unconstrained": {
      "params": 65536,
      "macs": 65536
    },
    "linear_partition_1_7_7_49": {
      "params": 40000,
      "macs": 40000,
      "reduction_vs_unconstrained": 0.3896484375
    },
    "linear_GL32_equivariant": {
      "params": 176,
      "macs": 2032,
      "reduction_vs_unconstrained": 0.997314453125
    },
    "linear_Singer_C7_circulant": {
      "params": 464,
      "macs": 12560,
      "reduction_vs_unconstrained": 0.992919921875
    },
    "edge_sheaf_NSD_192_edges": {
      "params": 3072,
      "macs": 6144
    },
    "edge_sheaf_antipodal_96_pairs": {
      "params": 1536,
      "macs": 6144,
      "reduction_vs_NSD": 0.5
    },
    "fano_duality_M_Fano": {
      "params": 0,
      "additions": 84
    }
  },
  "regime_A_heterophilic_exchange_odd": {
    "MLP": {
      "accuracy": {
        "mean": 0.78,
        "ci95_halfwidth": 0.056011665451642004
      },
      "macro_f1": {
        "mean": 0.7767545342106589,
        "ci95_halfwidth": 0.05566935131946576
      },
      "nll": {
        "mean": 0.4334955410942142,
        "ci95_halfwidth": 0.07537005119444624
      },
      "brier": {
        "mean": 0.2864279746847475,
        "ci95_halfwidth": 0.05338733594806417
      },
      "ece": {
        "mean": 0.08061366603389089,
        "ci95_halfwidth": 0.021570364510425977
      },
      "latency_ms": {
        "mean": 3.068748800023968,
        "ci95_halfwidth": 0.1527565811476569
      }
    },
    "GCN": {
      "accuracy": {
        "mean": 0.7033333333333334,
        "ci95_halfwidth": 0.06317432671232483
      },
      "macro_f1": {
        "mean": 0.6977494422776855,
        "ci95_halfwidth": 0.06433764524722232
      },
      "nll": {
        "mean": 0.5795351459275444,
        "ci95_halfwidth": 0.0656437163073962
      },
      "brier": {
        "mean": 0.3941736476423371,
        "ci95_halfwidth": 0.05160942151637848
      },
      "ece": {
        "mean": 0.055280712989071654,
        "ci95_halfwidth": 0.015204198699795748
      },
      "latency_ms": {
        "mean": 5.8752487999981895,
        "ci95_halfwidth": 0.3187308531511816
      },
      "dirichlet_energy": {
        "mean": 2.037488482921335,
        "ci95_halfwidth": 0.09318624453907369
      }
    },
    "Hodge_GNN": {
      "accuracy": {
        "mean": 0.7033333333333334,
        "ci95_halfwidth": 0.053077050910288255
      },
      "macro_f1": {
        "mean": 0.6935317413968891,
        "ci95_halfwidth": 0.059320450360629814
      },
      "nll": {
        "mean": 0.6135671954274934,
        "ci95_halfwidth": 0.06455631084653024
      },
      "brier": {
        "mean": 0.42403376754923716,
        "ci95_halfwidth": 0.052481482074863195
      },
      "ece": {
        "mean": 0.10570277303072213,
        "ci95_halfwidth": 0.024853949200124677
      },
      "latency_ms": {
        "mean": 5.685334200006764,
        "ci95_halfwidth": 0.34922230741101445
      },
      "dirichlet_energy": {
        "mean": 0.5041918935430626,
        "ci95_halfwidth": 0.009480711355648892
      }
    },
    "NSD_Od_free": {
      "accuracy": {
        "mean": 0.69,
        "ci95_halfwidth": 0.05327772100564696
      },
      "macro_f1": {
        "mean": 0.6853799120529702,
        "ci95_halfwidth": 0.054754295917332094
      },
      "nll": {
        "mean": 0.561180567232529,
        "ci95_halfwidth": 0.038719042212254015
      },
      "brier": {
        "mean": 0.3814090312633254,
        "ci95_halfwidth": 0.032324233442713644
      },
      "ece": {
        "mean": 0.10505613414438941,
        "ci95_halfwidth": 0.02588613152975634
      },
      "latency_ms": {
        "mean": 5.5071861999977045,
        "ci95_halfwidth": 0.10117103561989219
      },
      "dirichlet_energy": {
        "mean": 12.696325915358447,
        "ci95_halfwidth": 0.11250452427187835
      }
    },
    "Gated_Markov_M3": {
      "accuracy": {
        "mean": 0.7799999999999999,
        "ci95_halfwidth": 0.05695627952893145
      },
      "macro_f1": {
        "mean": 0.7769084458448337,
        "ci95_halfwidth": 0.05681536136636502
      },
      "nll": {
        "mean": 0.42989218870011203,
        "ci95_halfwidth": 0.07410818912689718
      },
      "brier": {
        "mean": 0.2833963769356654,
        "ci95_halfwidth": 0.05280080448753715
      },
      "ece": {
        "mean": 0.08932627629290282,
        "ci95_halfwidth": 0.0222900819571881
      },
      "latency_ms": {
        "mean": 3.6533171999963088,
        "ci95_halfwidth": 0.23641533516048047
      }
    },
    "Abl_Partition": {
      "accuracy": {
        "mean": 0.7033333333333334,
        "ci95_halfwidth": 0.07112036745311898
      },
      "macro_f1": {
        "mean": 0.6974274659954747,
        "ci95_halfwidth": 0.06695209809759242
      },
      "nll": {
        "mean": 0.5443414189647806,
        "ci95_halfwidth": 0.09305037058258328
      },
      "brier": {
        "mean": 0.3730858061801,
        "ci95_halfwidth": 0.07604055457142035
      },
      "ece": {
        "mean": 0.07016144893964077,
        "ci95_halfwidth": 0.01227453478525033
      },
      "latency_ms": {
        "mean": 5.572199200014438,
        "ci95_halfwidth": 0.35638150864457
      }
    },
    "Abl_GL32": {
      "accuracy": {
        "mean": 0.7033333333333334,
        "ci95_halfwidth": 0.053077050910288304
      },
      "macro_f1": {
        "mean": 0.698355342269816,
        "ci95_halfwidth": 0.0502469870232739
      },
      "nll": {
        "mean": 0.5837077963362877,
        "ci95_halfwidth": 0.054890051750818146
      },
      "brier": {
        "mean": 0.3939520621637981,
        "ci95_halfwidth": 0.04393398689035473
      },
      "ece": {
        "mean": 0.1013522996461318,
        "ci95_halfwidth": 0.016366955828085422
      },
      "latency_ms": {
        "mean": 5.995073199983381,
        "ci95_halfwidth": 0.9654085932887818
      }
    },
    "Abl_Duality": {
      "accuracy": {
        "mean": 0.6533333333333332,
        "ci95_halfwidth": 0.05970051181615706
      },
      "macro_f1": {
        "mean": 0.6479513848061438,
        "ci95_halfwidth": 0.06103959557624032
      },
      "nll": {
        "mean": 0.6134544310649418,
        "ci95_halfwidth": 0.03511519035390608
      },
      "brier": {
        "mean": 0.425762083855281,
        "ci95_halfwidth": 0.03380971152102739
      },
      "ece": {
        "mean": 0.07456892185205029,
        "ci95_halfwidth": 0.0390924485697268
      },
      "latency_ms": {
        "mean": 5.617740600041543,
        "ci95_halfwidth": 0.26642615473357195
      }
    },
    "Abl_Antipodal": {
      "accuracy": {
        "mean": 0.6799999999999999,
        "ci95_halfwidth": 0.09983395102758266
      },
      "macro_f1": {
        "mean": 0.6740055135111469,
        "ci95_halfwidth": 0.10383141382974916
      },
      "nll": {
        "mean": 0.5878670385450209,
        "ci95_halfwidth": 0.08691046113806486
      },
      "brier": {
        "mean": 0.40112122238442194,
        "ci95_halfwidth": 0.08012576934374999
      },
      "ece": {
        "mean": 0.11701188882231921,
        "ci95_halfwidth": 0.01663412708220224
      },
      "latency_ms": {
        "mean": 5.504276600004232,
        "ci95_halfwidth": 0.1450637510333439
      }
    },
    "BBGN_Q6_Full": {
      "accuracy": {
        "mean": 0.6799999999999999,
        "ci95_halfwidth": 0.040538267243570125
      },
      "macro_f1": {
        "mean": 0.6732515131782867,
        "ci95_halfwidth": 0.04142892798696689
      },
      "nll": {
        "mean": 0.6282389371622905,
        "ci95_halfwidth": 0.07074648959815574
      },
      "brier": {
        "mean": 0.42566336764369633,
        "ci95_halfwidth": 0.03991360445054599
      },
      "ece": {
        "mean": 0.10576916029468848,
        "ci95_halfwidth": 0.03857224298312424
      },
      "latency_ms": {
        "mean": 5.619955800011667,
        "ci95_halfwidth": 0.18715932226146345
      },
      "dirichlet_energy": {
        "mean": 9.48646464792596,
        "ci95_halfwidth": 0.11024991369118338
      }
    },
    "Shuffled_Label_Ctrl": {
      "accuracy": {
        "mean": 0.4533333333333334,
        "ci95_halfwidth": 0.07333648478076928
      },
      "macro_f1": {
        "mean": 0.45150803089799635,
        "ci95_halfwidth": 0.07458046449958705
      },
      "nll": {
        "mean": 0.7109532811393953,
        "ci95_halfwidth": 0.016518080634153918
      },
      "brier": {
        "mean": 0.5175295181811324,
        "ci95_halfwidth": 0.016359655134312145
      },
      "ece": {
        "mean": 0.09224107440996923,
        "ci95_halfwidth": 0.06635301172113096
      },
      "latency_ms": {
        "mean": 6.433074400024452,
        "ci95_halfwidth": 1.948687107667082
      },
      "dirichlet_energy": {
        "mean": 9.48646464792596,
        "ci95_halfwidth": 0.11024991369118338
      }
    }
  },
  "regime_B_homophilic_misspecified_negative_ctrl": {
    "MLP": {
      "accuracy": {
        "mean": 0.7766666666666667,
        "ci95_halfwidth": 0.042088055840635415
      },
      "macro_f1": {
        "mean": 0.7723785252564399,
        "ci95_halfwidth": 0.0433426950576247
      },
      "nll": {
        "mean": 0.4879749247007898,
        "ci95_halfwidth": 0.07932165558992375
      },
      "brier": {
        "mean": 0.31434716834846876,
        "ci95_halfwidth": 0.048085231851709244
      },
      "ece": {
        "mean": 0.09242680127705195,
        "ci95_halfwidth": 0.027210676156541717
      },
      "latency_ms": {
        "mean": 3.062217199976658,
        "ci95_halfwidth": 0.16428079692944852
      }
    },
    "GCN": {
      "accuracy": {
        "mean": 0.86,
        "ci95_halfwidth": 0.02215561127820921
      },
      "macro_f1": {
        "mean": 0.8564978113318906,
        "ci95_halfwidth": 0.024013364468433527
      },
      "nll": {
        "mean": 0.31864512324655797,
        "ci95_halfwidth": 0.052306025166853516
      },
      "brier": {
        "mean": 0.195214434982492,
        "ci95_halfwidth": 0.02664322009868281
      },
      "ece": {
        "mean": 0.06260531373785486,
        "ci95_halfwidth": 0.012913782843442518
      },
      "latency_ms": {
        "mean": 5.780856600017614,
        "ci95_halfwidth": 0.1337734136578973
      },
      "dirichlet_energy": {
        "mean": 1.9861857196938157,
        "ci95_halfwidth": 0.07115029012885796
      }
    },
    "Hodge_GNN": {
      "accuracy": {
        "mean": 0.9133333333333333,
        "ci95_halfwidth": 0.0216686152969886
      },
      "macro_f1": {
        "mean": 0.910568725559185,
        "ci95_halfwidth": 0.024434837032041336
      },
      "nll": {
        "mean": 0.30818363891764006,
        "ci95_halfwidth": 0.07279027010024323
      },
      "brier": {
        "mean": 0.15997508775584796,
        "ci95_halfwidth": 0.028066416534312938
      },
      "ece": {
        "mean": 0.07027969492663748,
        "ci95_halfwidth": 0.011178764595415445
      },
      "latency_ms": {
        "mean": 5.548642600001585,
        "ci95_halfwidth": 0.1556122571687038
      },
      "dirichlet_energy": {
        "mean": 0.4637206972779927,
        "ci95_halfwidth": 0.007737766536819168
      }
    },
    "NSD_Od_free": {
      "accuracy": {
        "mean": 0.5833333333333333,
        "ci95_halfwidth": 0.045027892590161385
      },
      "macro_f1": {
        "mean": 0.578871262507674,
        "ci95_halfwidth": 0.04758312496245556
      },
      "nll": {
        "mean": 0.6564642020398667,
        "ci95_halfwidth": 0.024682341247978114
      },
      "brier": {
        "mean": 0.46627652573833095,
        "ci95_halfwidth": 0.022167877252520948
      },
      "ece": {
        "mean": 0.05109885565986396,
        "ci95_halfwidth": 0.041706900554600655
      },
      "latency_ms": {
        "mean": 5.5933454000069105,
        "ci95_halfwidth": 0.28540680173285
      },
      "dirichlet_energy": {
        "mean": 12.653299465635882,
        "ci95_halfwidth": 0.10695388000965994
      }
    },
    "Gated_Markov_M3": {
      "accuracy": {
        "mean": 0.78,
        "ci95_halfwidth": 0.0363760605038228
      },
      "macro_f1": {
        "mean": 0.7761217964779721,
        "ci95_halfwidth": 0.036747540742592164
      },
      "nll": {
        "mean": 0.4827097428203763,
        "ci95_halfwidth": 0.07987703181828038
      },
      "brier": {
        "mean": 0.31021425457947305,
        "ci95_halfwidth": 0.04814232247696947
      },
      "ece": {
        "mean": 0.08714505964883593,
        "ci95_halfwidth": 0.028906910965299352
      },
      "latency_ms": {
        "mean": 3.644422599995778,
        "ci95_halfwidth": 0.28616883769528023
      }
    },
    "Abl_Partition": {
      "accuracy": {
        "mean": 0.63,
        "ci95_halfwidth": 0.037814400549114745
      },
      "macro_f1": {
        "mean": 0.6261855858622589,
        "ci95_halfwidth": 0.03798511980096342
      },
      "nll": {
        "mean": 0.6564358102967025,
        "ci95_halfwidth": 0.01913421436716143
      },
      "brier": {
        "mean": 0.4637710914090614,
        "ci95_halfwidth": 0.017766708084955493
      },
      "ece": {
        "mean": 0.0853321167125255,
        "ci95_halfwidth": 0.019489484922614188
      },
      "latency_ms": {
        "mean": 5.821778999984417,
        "ci95_halfwidth": 0.38080516223670574
      }
    },
    "Abl_GL32": {
      "accuracy": {
        "mean": 0.6033333333333333,
        "ci95_halfwidth": 0.07186666666666666
      },
      "macro_f1": {
        "mean": 0.5983255282536485,
        "ci95_halfwidth": 0.07489370715083264
      },
      "nll": {
        "mean": 0.6655689298514217,
        "ci95_halfwidth": 0.01932133965658052
      },
      "brier": {
        "mean": 0.47401340619027377,
        "ci95_halfwidth": 0.018568462060926775
      },
      "ece": {
        "mean": 0.09542282192698254,
        "ci95_halfwidth": 0.0518381386007513
      },
      "latency_ms": {
        "mean": 5.883650599980683,
        "ci95_halfwidth": 0.5429600408773605
      }
    },
    "Abl_Duality": {
      "accuracy": {
        "mean": 0.5966666666666666,
        "ci95_halfwidth": 0.08789701044088155
      },
      "macro_f1": {
        "mean": 0.5945828994369039,
        "ci95_halfwidth": 0.08950240878169438
      },
      "nll": {
        "mean": 0.6470374936166958,
        "ci95_halfwidth": 0.0364466238146918
      },
      "brier": {
        "mean": 0.4559977134180033,
        "ci95_halfwidth": 0.035091952581571426
      },
      "ece": {
        "mean": 0.07359090199603391,
        "ci95_halfwidth": 0.020458919417820593
      },
      "latency_ms": {
        "mean": 5.485960999931194,
        "ci95_halfwidth": 0.20868605600328613
      }
    },
    "Abl_Antipodal": {
      "accuracy": {
        "mean": 0.6900000000000001,
        "ci95_halfwidth": 0.09940547715739252
      },
      "macro_f1": {
        "mean": 0.6833908669343634,
        "ci95_halfwidth": 0.10993172060703611
      },
      "nll": {
        "mean": 0.5806979762855178,
        "ci95_halfwidth": 0.08438817592840435
      },
      "brier": {
        "mean": 0.39272275089968234,
        "ci95_halfwidth": 0.06196111381786597
      },
      "ece": {
        "mean": 0.10396534949297524,
        "ci95_halfwidth": 0.040788596757929035
      },
      "latency_ms": {
        "mean": 5.57029720000628,
        "ci95_halfwidth": 0.2839185370466418
      }
    },
    "BBGN_Q6_Full": {
      "accuracy": {
        "mean": 0.65,
        "ci95_halfwidth": 0.07304488726499316
      },
      "macro_f1": {
        "mean": 0.6443353229393274,
        "ci95_halfwidth": 0.07854565476711009
      },
      "nll": {
        "mean": 0.637180396521721,
        "ci95_halfwidth": 0.10805618110834658
      },
      "brier": {
        "mean": 0.4287627542444804,
        "ci95_halfwidth": 0.06485985833931189
      },
      "ece": {
        "mean": 0.11171042098842743,
        "ci95_halfwidth": 0.04389390824480701
      },
      "latency_ms": {
        "mean": 5.551157400009288,
        "ci95_halfwidth": 0.12928067616109096
      },
      "dirichlet_energy": {
        "mean": 9.419723786957046,
        "ci95_halfwidth": 0.1060898807003085
      }
    },
    "Shuffled_Label_Ctrl": {
      "accuracy": {
        "mean": 0.5066666666666666,
        "ci95_halfwidth": 0.07051764160674813
      },
      "macro_f1": {
        "mean": 0.5051701279371643,
        "ci95_halfwidth": 0.07067906334688939
      },
      "nll": {
        "mean": 0.7029557786500782,
        "ci95_halfwidth": 0.01730067618611427
      },
      "brier": {
        "mean": 0.5096056905789836,
        "ci95_halfwidth": 0.017082275403479785
      },
      "ece": {
        "mean": 0.07441430838690488,
        "ci95_halfwidth": 0.02850369596049092
      },
      "latency_ms": {
        "mean": 5.543389600006776,
        "ci95_halfwidth": 0.21451614417289203
      },
      "dirichlet_energy": {
        "mean": 9.419723786957046,
        "ci95_halfwidth": 0.1060898807003085
      }
    }
  },
  "oversmoothing_depth_sweep_regime_A": {
    "1": {
      "GCN": {
        "accuracy": {
          "mean": 0.7200000000000001,
          "ci95_halfwidth": 0.024004999479275178
        },
        "dirichlet_energy": {
          "mean": 22.911178374043647,
          "ci95_halfwidth": 0.4312089383458587
        }
      },
      "Hodge_GNN": {
        "accuracy": {
          "mean": 0.6766666666666666,
          "ci95_halfwidth": 0.05620185841134513
        },
        "dirichlet_energy": {
          "mean": 8.444501509982402,
          "ci95_halfwidth": 0.10238665583503606
        }
      },
      "NSD_Od_free": {
        "accuracy": {
          "mean": 0.7766666666666667,
          "ci95_halfwidth": 0.04080065358953623
        },
        "dirichlet_energy": {
          "mean": 187.1737612165128,
          "ci95_halfwidth": 0.8723848336208613
        }
      },
      "BBGN_Q6_Full": {
        "accuracy": {
          "mean": 0.7533333333333333,
          "ci95_halfwidth": 0.06565918739132313
        },
        "dirichlet_energy": {
          "mean": 166.7473906796546,
          "ci95_halfwidth": 0.6791854940426768
        }
      }
    },
    "2": {
      "GCN": {
        "accuracy": {
          "mean": 0.6399999999999999,
          "ci95_halfwidth": 0.04573333333333332
        },
        "dirichlet_energy": {
          "mean": 7.425859713666542,
          "ci95_halfwidth": 0.23243638887074453
        }
      },
      "Hodge_GNN": {
        "accuracy": {
          "mean": 0.6433333333333333,
          "ci95_halfwidth": 0.060763512443278316
        },
        "dirichlet_energy": {
          "mean": 2.243261504648572,
          "ci95_halfwidth": 0.03991910595472964
        }
      },
      "NSD_Od_free": {
        "accuracy": {
          "mean": 0.7233333333333333,
          "ci95_halfwidth": 0.044551393543487146
        },
        "dirichlet_energy": {
          "mean": 59.248775723252855,
          "ci95_halfwidth": 0.4038321245254893
        }
      },
      "BBGN_Q6_Full": {
        "accuracy": {
          "mean": 0.7100000000000001,
          "ci95_halfwidth": 0.046885486975063916
        },
        "dirichlet_energy": {
          "mean": 49.11679864672393,
          "ci95_halfwidth": 0.3305955755126376
        }
      }
    },
    "4": {
      "GCN": {
        "accuracy": {
          "mean": 0.7033333333333334,
          "ci95_halfwidth": 0.06317432671232483
        },
        "dirichlet_energy": {
          "mean": 2.037488482921335,
          "ci95_halfwidth": 0.09318624453907369
        }
      },
      "Hodge_GNN": {
        "accuracy": {
          "mean": 0.7033333333333334,
          "ci95_halfwidth": 0.053077050910288255
        },
        "dirichlet_energy": {
          "mean": 0.5041918935430626,
          "ci95_halfwidth": 0.009480711355648892
        }
      },
      "NSD_Od_free": {
        "accuracy": {
          "mean": 0.69,
          "ci95_halfwidth": 0.05327772100564696
        },
        "dirichlet_energy": {
          "mean": 12.696325915358447,
          "ci95_halfwidth": 0.11250452427187835
        }
      },
      "BBGN_Q6_Full": {
        "accuracy": {
          "mean": 0.6799999999999999,
          "ci95_halfwidth": 0.040538267243570125
        },
        "dirichlet_energy": {
          "mean": 9.48646464792596,
          "ci95_halfwidth": 0.11024991369118338
        }
      }
    },
    "8": {
      "GCN": {
        "accuracy": {
          "mean": 0.6599999999999999,
          "ci95_halfwidth": 0.0777164647220194
        },
        "dirichlet_energy": {
          "mean": 0.32987324422196196,
          "ci95_halfwidth": 0.013902784743568052
        }
      },
      "Hodge_GNN": {
        "accuracy": {
          "mean": 0.6466666666666667,
          "ci95_halfwidth": 0.0680533777429322
        },
        "dirichlet_energy": {
          "mean": 0.03347874701848221,
          "ci95_halfwidth": 0.0005766956111512699
        }
      },
      "NSD_Od_free": {
        "accuracy": {
          "mean": 0.7233333333333334,
          "ci95_halfwidth": 0.05898120227854144
        },
        "dirichlet_energy": {
          "mean": 1.5499083177497135,
          "ci95_halfwidth": 0.024647179521409383
        }
      },
      "BBGN_Q6_Full": {
        "accuracy": {
          "mean": 0.6599999999999999,
          "ci95_halfwidth": 0.04208805584063539
        },
        "dirichlet_energy": {
          "mean": 1.3123911500435408,
          "ci95_halfwidth": 0.045280395615424116
        }
      }
    },
    "16": {
      "GCN": {
        "accuracy": {
          "mean": 0.62,
          "ci95_halfwidth": 0.028100929205672556
        },
        "dirichlet_energy": {
          "mean": 0.007332875339102496,
          "ci95_halfwidth": 0.00034823845071196136
        }
      },
      "Hodge_GNN": {
        "accuracy": {
          "mean": 0.47333333333333333,
          "ci95_halfwidth": 0.046885486975063916
        },
        "dirichlet_energy": {
          "mean": 7.976675003611962e-05,
          "ci95_halfwidth": 9.92817142814309e-06
        }
      },
      "NSD_Od_free": {
        "accuracy": {
          "mean": 0.65,
          "ci95_halfwidth": 0.0413204280928668
        },
        "dirichlet_energy": {
          "mean": 0.0668824952444164,
          "ci95_halfwidth": 0.004179137663295349
        }
      },
      "BBGN_Q6_Full": {
        "accuracy": {
          "mean": 0.6300000000000001,
          "ci95_halfwidth": 0.06960376745869752
        },
        "dirichlet_energy": {
          "mean": 0.20162185758013132,
          "ci95_halfwidth": 0.02126400525437654
        }
      }
    }
  }
}
`````


## `audits/Q6_BBGN_SIGN_20SEED_HOLM.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_BBGN_SIGN_20SEED_HOLM.json · Blob SHA: `620d21173317262b05d90ffb64ba6da822f984e0`

`````json
{
  "audit": "Q6_BBGN_SIGN_20SEED_HOLM",
  "status": "NUMERIC 20-seed replication with global Holm-Bonferroni correction (12 tests)",
  "seeds": [
    202601,
    202602,
    202603,
    202604,
    202605,
    202606,
    202607,
    202608,
    202609,
    202610,
    202611,
    202612,
    202613,
    202614,
    202615,
    202616,
    202617,
    202618,
    202619,
    202620
  ],
  "df": 19,
  "t_crit_95": 2.093024054408263,
  "conditions": {
    "depth_4_regime_A": {
      "means": {
        "Fixed_Sign_BBGN": {
          "acc_mean": 0.69,
          "acc_ci95": 0.031036310410999,
          "nll_mean": 0.5910245846292339,
          "nll_ci95": 0.03072129029443954
        },
        "Val_Selected_Sign_BBGN": {
          "acc_mean": 0.7016666666666667,
          "acc_ci95": 0.032596379224306714,
          "nll_mean": 0.5868193948777132,
          "nll_ci95": 0.03402030358792771
        },
        "Learnable_Sign_BBGN": {
          "acc_mean": 0.7,
          "acc_ci95": 0.026055481385212045,
          "nll_mean": 0.5864676254279807,
          "nll_ci95": 0.015286680178534049
        }
      },
      "paired_comparisons": {
        "Learnable_minus_Fixed": {
          "delta_acc_mean": 0.009999999999999998,
          "delta_acc_ci95": 0.03322881083971546,
          "wins_acc": 11,
          "ties_acc": 1,
          "t_stat_acc": 0.629882322453338,
          "p_raw_acc": 0.536273652738074,
          "delta_nll_mean": -0.00455695920125328,
          "delta_nll_ci95": 0.02871873876252015,
          "wins_nll_lower": 9,
          "t_stat_nll": -0.33211156318701823,
          "p_raw_nll": 0.7434408340584407,
          "p_holm_global_acc": 1.0,
          "p_holm_global_nll": 1.0
        },
        "ValSelected_minus_Fixed": {
          "delta_acc_mean": 0.011666666666666669,
          "delta_acc_ci95": 0.02807858352060199,
          "wins_acc": 8,
          "ties_acc": 9,
          "t_stat_acc": 0.8696526286726619,
          "p_raw_acc": 0.3953442287425618,
          "delta_nll_mean": -0.0042051897515206545,
          "delta_nll_ci95": 0.02511090326316227,
          "wins_nll_lower": 8,
          "t_stat_nll": -0.35050763451411726,
          "p_raw_nll": 0.7298137860080252,
          "p_holm_global_acc": 1.0,
          "p_holm_global_nll": 1.0
        },
        "Learnable_minus_ValSelected": {
          "delta_acc_mean": -0.0016666666666666718,
          "delta_acc_ci95": 0.03249798968738627,
          "wins_acc": 8,
          "ties_acc": 2,
          "t_stat_acc": -0.1073412065660097,
          "p_raw_acc": 0.9156436584011634,
          "delta_nll_mean": -0.00035176944973262515,
          "delta_nll_ci95": 0.03522640394426028,
          "wins_nll_lower": 8,
          "t_stat_nll": -0.020900853832862148,
          "p_raw_nll": 0.9835426829793702,
          "p_holm_global_acc": 1.0,
          "p_holm_global_nll": 1.0
        }
      }
    },
    "depth_4_regime_B": {
      "means": {
        "Fixed_Sign_BBGN": {
          "acc_mean": 0.7224999999999999,
          "acc_ci95": 0.035000582647629994,
          "nll_mean": 0.5522912139474163,
          "nll_ci95": 0.032814079098857814
        },
        "Val_Selected_Sign_BBGN": {
          "acc_mean": 0.8158333333333333,
          "acc_ci95": 0.01850638382812556,
          "nll_mean": 0.41556721542993164,
          "nll_ci95": 0.03172066605377236
        },
        "Learnable_Sign_BBGN": {
          "acc_mean": 0.7908333333333333,
          "acc_ci95": 0.02574328034772224,
          "nll_mean": 0.4549738630378629,
          "nll_ci95": 0.037010625734831035
        }
      },
      "paired_comparisons": {
        "Learnable_minus_Fixed": {
          "delta_acc_mean": 0.06833333333333334,
          "delta_acc_ci95": 0.035781007562514566,
          "wins_acc": 17,
          "ties_acc": 0,
          "t_stat_acc": 3.997185102590595,
          "p_raw_acc": 0.0007711348099918304,
          "delta_nll_mean": -0.0973173509095535,
          "delta_nll_ci95": 0.032814291799325726,
          "wins_nll_lower": 18,
          "t_stat_nll": -6.20728180302129,
          "p_raw_nll": 5.798678123720851e-06,
          "p_holm_global_acc": 0.006940213289926473,
          "p_holm_global_nll": 5.218810311348766e-05
        },
        "ValSelected_minus_Fixed": {
          "delta_acc_mean": 0.09333333333333335,
          "delta_acc_ci95": 0.03591500256729421,
          "wins_acc": 18,
          "ties_acc": 1,
          "t_stat_acc": 5.43920082920068,
          "p_raw_acc": 3.009498038417515e-05,
          "delta_nll_mean": -0.1367239985174847,
          "delta_nll_ci95": 0.03803702953979094,
          "wins_nll_lower": 18,
          "t_stat_nll": -7.523369231885294,
          "p_raw_nll": 4.1222806440381644e-07,
          "p_holm_global_acc": 0.00030094980384175147,
          "p_holm_global_nll": 4.122280644038165e-06
        },
        "Learnable_minus_ValSelected": {
          "delta_acc_mean": -0.025,
          "delta_acc_ci95": 0.024731351755918105,
          "wins_acc": 6,
          "ties_acc": 2,
          "t_stat_acc": -2.115759861273466,
          "p_raw_acc": 0.04779676184496369,
          "delta_nll_mean": 0.03940664760793119,
          "delta_nll_ci95": 0.028023550872341426,
          "wins_nll_lower": 4,
          "t_stat_nll": 2.943205224873721,
          "p_raw_nll": 0.008346019843023427,
          "p_holm_global_acc": 0.3823740947597095,
          "p_holm_global_nll": 0.06676815874418741
        }
      }
    },
    "depth_16_regime_A": {
      "means": {
        "Fixed_Sign_BBGN": {
          "acc_mean": 0.6258333333333335,
          "acc_ci95": 0.03155560066542288,
          "nll_mean": 0.6555388169627895,
          "nll_ci95": 0.029322992040646343
        },
        "Val_Selected_Sign_BBGN": {
          "acc_mean": 0.6325000000000001,
          "acc_ci95": 0.03636469137551566,
          "nll_mean": 0.646398554973324,
          "nll_ci95": 0.035158224303899005
        },
        "Learnable_Sign_BBGN": {
          "acc_mean": 0.6491666666666667,
          "acc_ci95": 0.02227547435890679,
          "nll_mean": 0.6332789337541618,
          "nll_ci95": 0.023259427204404604
        }
      },
      "paired_comparisons": {
        "Learnable_minus_Fixed": {
          "delta_acc_mean": 0.02333333333333332,
          "delta_acc_ci95": 0.028452452414642174,
          "wins_acc": 13,
          "ties_acc": 1,
          "t_stat_acc": 1.7164505619578931,
          "p_raw_acc": 0.10233915181056334,
          "delta_nll_mean": -0.0222598832086277,
          "delta_nll_ci95": 0.029121776449643096,
          "wins_nll_lower": 14,
          "t_stat_nll": -1.5998498953022267,
          "p_raw_nll": 0.12612850710536383,
          "p_holm_global_acc": 0.7163740626739434,
          "p_holm_global_nll": 0.8828995497375468
        },
        "ValSelected_minus_Fixed": {
          "delta_acc_mean": 0.006666666666666665,
          "delta_acc_ci95": 0.0251040457622605,
          "wins_acc": 3,
          "ties_acc": 13,
          "t_stat_acc": 0.5558264921995839,
          "p_raw_acc": 0.5848160183600094,
          "delta_nll_mean": -0.00914026198946559,
          "delta_nll_ci95": 0.023614487190569234,
          "wins_nll_lower": 5,
          "t_stat_nll": -0.8101293097393681,
          "p_raw_nll": 0.4278965039096523,
          "p_holm_global_acc": 1.0,
          "p_holm_global_nll": 1.0
        },
        "Learnable_minus_ValSelected": {
          "delta_acc_mean": 0.016666666666666656,
          "delta_acc_ci95": 0.037876529384177564,
          "wins_acc": 12,
          "ties_acc": 2,
          "t_stat_acc": 0.9209854970162585,
          "p_raw_acc": 0.3686047735883756,
          "delta_nll_mean": -0.013119621219162112,
          "delta_nll_ci95": 0.03543883468376423,
          "wins_nll_lower": 12,
          "t_stat_nll": -0.7748472273839073,
          "p_raw_nll": 0.447966296666661,
          "p_holm_global_acc": 1.0,
          "p_holm_global_nll": 1.0
        }
      }
    },
    "depth_16_regime_B": {
      "means": {
        "Fixed_Sign_BBGN": {
          "acc_mean": 0.4841666666666666,
          "acc_ci95": 0.018849282533311654,
          "nll_mean": 0.7073082215914441,
          "nll_ci95": 0.014477573127370367
        },
        "Val_Selected_Sign_BBGN": {
          "acc_mean": 0.9200000000000002,
          "acc_ci95": 0.013295378627495653,
          "nll_mean": 0.20650591886276728,
          "nll_ci95": 0.02939265396175983
        },
        "Learnable_Sign_BBGN": {
          "acc_mean": 0.9058333333333334,
          "acc_ci95": 0.016060680522869603,
          "nll_mean": 0.2274826688556188,
          "nll_ci95": 0.03367852068686272
        }
      },
      "paired_comparisons": {
        "Learnable_minus_Fixed": {
          "delta_acc_mean": 0.4216666666666667,
          "delta_acc_ci95": 0.02133933931098162,
          "wins_acc": 20,
          "ties_acc": 0,
          "t_stat_acc": 41.35828496908071,
          "p_raw_acc": 4.435230059767279e-20,
          "delta_nll_mean": -0.4798255527358252,
          "delta_nll_ci95": 0.03906241928720134,
          "wins_nll_lower": 20,
          "t_stat_nll": -25.70978557195697,
          "p_raw_nll": 3.175259272113522e-16,
          "p_holm_global_acc": 5.322276071720735e-19,
          "p_holm_global_nll": 3.492785199324874e-15
        },
        "ValSelected_minus_Fixed": {
          "delta_acc_mean": 0.43583333333333335,
          "delta_acc_ci95": 0.024178095548213638,
          "wins_acc": 20,
          "ties_acc": 0,
          "t_stat_acc": 37.72876356454793,
          "p_raw_acc": 2.489599858727287e-19,
          "delta_nll_mean": -0.5008023027286768,
          "delta_nll_ci95": 0.02893451334521635,
          "wins_nll_lower": 20,
          "t_stat_nll": -36.22633128845982,
          "p_raw_nll": 5.334156897065666e-19,
          "p_holm_global_acc": 2.7385598446000155e-18,
          "p_holm_global_nll": 6.400988276478799e-18
        },
        "Learnable_minus_ValSelected": {
          "delta_acc_mean": -0.01416666666666666,
          "delta_acc_ci95": 0.018297560400716995,
          "wins_acc": 4,
          "ties_acc": 7,
          "t_stat_acc": -1.6204987689481904,
          "p_raw_acc": 0.12160358970317275,
          "delta_nll_mean": 0.020976749992851502,
          "delta_nll_ci95": 0.031410763821356026,
          "wins_nll_lower": 6,
          "t_stat_nll": 1.3977642367453624,
          "p_raw_nll": 0.17829134685539716,
          "p_holm_global_acc": 0.7296215382190365,
          "p_holm_global_nll": 1.0
        }
      }
    }
  }
}
`````


## `audits/Q6_BBGN_SIGN_ABLATION.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_BBGN_SIGN_ABLATION.json · Blob SHA: `bd3b517a1ef51cfc20072bbd6aa841b4e8d22e80`

`````json
{
  "audit": "Q6_BBGN_SIGN_ABLATION",
  "status": "NUMERIC controlled sign ablation (5 seeds, identical splits/budget)",
  "seeds": [
    202601,
    202602,
    202603,
    202604,
    202605
  ],
  "depth_4": {
    "regime_A_heterophilic_exchange_odd": {
      "Fixed_Sign_BBGN": {
        "accuracy": {
          "mean": 0.7133333333333333,
          "ci95_halfwidth": 0.08094480972997728
        },
        "macro_f1": {
          "mean": 0.7094731843044972,
          "ci95_halfwidth": 0.07931843563062176
        },
        "nll": {
          "mean": 0.5887330974907237,
          "ci95_halfwidth": 0.09865168754872829
        },
        "brier": {
          "mean": 0.393822721729605,
          "ci95_halfwidth": 0.06803609152412579
        },
        "ece": {
          "mean": 0.13153457906208885,
          "ci95_halfwidth": 0.06399913131847534
        },
        "latency_ms": {
          "mean": 13.05700939997223,
          "ci95_halfwidth": 5.018392269906058
        },
        "dirichlet_energy": {
          "mean": 8.889158716518935,
          "ci95_halfwidth": 0.08965295100184689
        }
      },
      "Val_Selected_Sign_BBGN": {
        "accuracy": {
          "mean": 0.6966666666666667,
          "ci95_halfwidth": 0.09546270941518938
        },
        "macro_f1": {
          "mean": 0.6927833630578546,
          "ci95_halfwidth": 0.09345467122724599
        },
        "nll": {
          "mean": 0.5809235589436172,
          "ci95_halfwidth": 0.09742996649125506
        },
        "brier": {
          "mean": 0.3889811157696353,
          "ci95_halfwidth": 0.06615173589467475
        },
        "ece": {
          "mean": 0.14871665288554564,
          "ci95_halfwidth": 0.05896282924193757
        },
        "selected_gamma_R": {
          "mean": -0.6,
          "ci95_halfwidth": 0.784
        },
        "latency_ms": {
          "mean": 25.305460200024754,
          "ci95_halfwidth": 2.8881838655713725
        },
        "dirichlet_energy": {
          "mean": 8.910809324677782,
          "ci95_halfwidth": 0.07791899028096977
        }
      },
      "Learnable_Sign_BBGN": {
        "accuracy": {
          "mean": 0.7033333333333334,
          "ci95_halfwidth": 0.0640133319447337
        },
        "macro_f1": {
          "mean": 0.6979607070662595,
          "ci95_halfwidth": 0.06432565336642547
        },
        "nll": {
          "mean": 0.6021737610195778,
          "ci95_halfwidth": 0.023995562756883637
        },
        "brier": {
          "mean": 0.4134419218509868,
          "ci95_halfwidth": 0.023063482030670338
        },
        "ece": {
          "mean": 0.13049868119938052,
          "ci95_halfwidth": 0.028423278661128662
        },
        "learned_gamma_L": {
          "mean": 0.38705266098776037,
          "ci95_halfwidth": 0.1274080042977056
        },
        "learned_gamma_R": {
          "mean": -0.04975757634825295,
          "ci95_halfwidth": 0.11952953649761332
        },
        "latency_ms": {
          "mean": 728.2596747999605,
          "ci95_halfwidth": 22.879463296528428
        },
        "dirichlet_energy": {
          "mean": 19.982615629046848,
          "ci95_halfwidth": 0.6963928016035819
        }
      }
    },
    "regime_B_homophilic_even": {
      "Fixed_Sign_BBGN": {
        "accuracy": {
          "mean": 0.7133333333333333,
          "ci95_halfwidth": 0.028100929205672604
        },
        "macro_f1": {
          "mean": 0.7094470774429431,
          "ci95_halfwidth": 0.02767266603555746
        },
        "nll": {
          "mean": 0.5878283873948387,
          "ci95_halfwidth": 0.03448149377216802
        },
        "brier": {
          "mean": 0.3971199943309852,
          "ci95_halfwidth": 0.0262021158940619
        },
        "ece": {
          "mean": 0.11302391769506621,
          "ci95_halfwidth": 0.012643269374739046
        },
        "latency_ms": {
          "mean": 12.089748199991845,
          "ci95_halfwidth": 3.137095685929089
        },
        "dirichlet_energy": {
          "mean": 8.829541138330253,
          "ci95_halfwidth": 0.08534892306704142
        }
      },
      "Val_Selected_Sign_BBGN": {
        "accuracy": {
          "mean": 0.8133333333333332,
          "ci95_halfwidth": 0.02993949454037816
        },
        "macro_f1": {
          "mean": 0.8091895090408032,
          "ci95_halfwidth": 0.0329088042033955
        },
        "nll": {
          "mean": 0.4278197080903645,
          "ci95_halfwidth": 0.06055391932060865
        },
        "brier": {
          "mean": 0.26727038686062504,
          "ci95_halfwidth": 0.04100277629791849
        },
        "ece": {
          "mean": 0.06959273551089366,
          "ci95_halfwidth": 0.008653948105343246
        },
        "selected_gamma_R": {
          "mean": 1.0,
          "ci95_halfwidth": 0.0
        },
        "latency_ms": {
          "mean": 21.819441999991795,
          "ci95_halfwidth": 1.7050513790301998
        },
        "dirichlet_energy": {
          "mean": 8.860333138910601,
          "ci95_halfwidth": 0.17862964091929226
        }
      },
      "Learnable_Sign_BBGN": {
        "accuracy": {
          "mean": 0.7366666666666667,
          "ci95_halfwidth": 0.05206209967166349
        },
        "macro_f1": {
          "mean": 0.7303918043891159,
          "ci95_halfwidth": 0.05438991454637551
        },
        "nll": {
          "mean": 0.5194136935499409,
          "ci95_halfwidth": 0.07470180540638824
        },
        "brier": {
          "mean": 0.3468013612893535,
          "ci95_halfwidth": 0.056120979175644445
        },
        "ece": {
          "mean": 0.13121629923200823,
          "ci95_halfwidth": 0.05052645269567324
        },
        "learned_gamma_L": {
          "mean": 0.42588174107005355,
          "ci95_halfwidth": 0.15435622430019044
        },
        "learned_gamma_R": {
          "mean": 0.25907797005730904,
          "ci95_halfwidth": 0.12137696617410865
        },
        "latency_ms": {
          "mean": 762.623159199984,
          "ci95_halfwidth": 87.55288509524641
        },
        "dirichlet_energy": {
          "mean": 19.332914385999945,
          "ci95_halfwidth": 0.8959630770163826
        }
      }
    }
  },
  "depth_16": {
    "regime_A_heterophilic_exchange_odd": {
      "Fixed_Sign_BBGN": {
        "accuracy": {
          "mean": 0.62,
          "ci95_halfwidth": 0.0664668338346276
        },
        "macro_f1": {
          "mean": 0.6084249610039084,
          "ci95_halfwidth": 0.07316381797844852
        },
        "nll": {
          "mean": 0.6629557295849253,
          "ci95_halfwidth": 0.06080429938326056
        },
        "brier": {
          "mean": 0.4630522881779934,
          "ci95_halfwidth": 0.04833577833717121
        },
        "ece": {
          "mean": 0.11287016157459848,
          "ci95_halfwidth": 0.03768768033000881
        },
        "latency_ms": {
          "mean": 19.418196800006626,
          "ci95_halfwidth": 1.9091055580671006
        },
        "dirichlet_energy": {
          "mean": 0.22865802660353401,
          "ci95_halfwidth": 0.01781466095016199
        }
      },
      "Val_Selected_Sign_BBGN": {
        "accuracy": {
          "mean": 0.6266666666666667,
          "ci95_halfwidth": 0.05327772100564694
        },
        "macro_f1": {
          "mean": 0.6178234429559727,
          "ci95_halfwidth": 0.058956945033670626
        },
        "nll": {
          "mean": 0.6716060538772525,
          "ci95_halfwidth": 0.058694281463536745
        },
        "brier": {
          "mean": 0.47113202476646876,
          "ci95_halfwidth": 0.0469595771347426
        },
        "ece": {
          "mean": 0.11252411063129963,
          "ci95_halfwidth": 0.03469512146445962
        },
        "selected_gamma_R": {
          "mean": -0.2,
          "ci95_halfwidth": 0.960199979171006
        },
        "latency_ms": {
          "mean": 39.58746040000278,
          "ci95_halfwidth": 2.627472488784719
        },
        "dirichlet_energy": {
          "mean": 0.16700711172049165,
          "ci95_halfwidth": 0.08981436247265145
        }
      },
      "Learnable_Sign_BBGN": {
        "accuracy": {
          "mean": 0.6533333333333333,
          "ci95_halfwidth": 0.028100929205672556
        },
        "macro_f1": {
          "mean": 0.644110989729637,
          "ci95_halfwidth": 0.03373887867743998
        },
        "nll": {
          "mean": 0.6311078844771851,
          "ci95_halfwidth": 0.02266543795509762
        },
        "brier": {
          "mean": 0.44090403994702,
          "ci95_halfwidth": 0.021486995344057
        },
        "ece": {
          "mean": 0.08076218584382128,
          "ci95_halfwidth": 0.010842205392139969
        },
        "learned_gamma_L": {
          "mean": 0.57087579422914,
          "ci95_halfwidth": 0.3708242985738816
        },
        "learned_gamma_R": {
          "mean": -0.25453437684612534,
          "ci95_halfwidth": 0.6365740825497634
        },
        "latency_ms": {
          "mean": 984.5584505999796,
          "ci95_halfwidth": 25.833521959675583
        },
        "dirichlet_energy": {
          "mean": 0.2385850429285365,
          "ci95_halfwidth": 0.026248894100182902
        }
      }
    },
    "regime_B_homophilic_even": {
      "Fixed_Sign_BBGN": {
        "accuracy": {
          "mean": 0.47000000000000003,
          "ci95_halfwidth": 0.04431122255641842
        },
        "macro_f1": {
          "mean": 0.45761326193468027,
          "ci95_halfwidth": 0.04945195693626241
        },
        "nll": {
          "mean": 0.730581690050731,
          "ci95_halfwidth": 0.049925165780340994
        },
        "brier": {
          "mean": 0.533061637855772,
          "ci95_halfwidth": 0.042506291236539505
        },
        "ece": {
          "mean": 0.08762703343541631,
          "ci95_halfwidth": 0.08272412594381612
        },
        "latency_ms": {
          "mean": 19.944833199997447,
          "ci95_halfwidth": 1.1458136895903595
        },
        "dirichlet_energy": {
          "mean": 0.22328314443365863,
          "ci95_halfwidth": 0.018644263287499956
        }
      },
      "Val_Selected_Sign_BBGN": {
        "accuracy": {
          "mean": 0.9100000000000001,
          "ci95_halfwidth": 0.022155611278209225
        },
        "macro_f1": {
          "mean": 0.907899824153451,
          "ci95_halfwidth": 0.023812878118280992
        },
        "nll": {
          "mean": 0.2551474723446344,
          "ci95_halfwidth": 0.053816359940822914
        },
        "brier": {
          "mean": 0.14702530335505956,
          "ci95_halfwidth": 0.03040415370250762
        },
        "ece": {
          "mean": 0.05760433585934758,
          "ci95_halfwidth": 0.021412882506039968
        },
        "selected_gamma_R": {
          "mean": 1.0,
          "ci95_halfwidth": 0.0
        },
        "latency_ms": {
          "mean": 38.008339999987584,
          "ci95_halfwidth": 1.6476460016482608
        },
        "dirichlet_energy": {
          "mean": 0.12239082037415816,
          "ci95_halfwidth": 0.05722197629805793
        }
      },
      "Learnable_Sign_BBGN": {
        "accuracy": {
          "mean": 0.9066666666666666,
          "ci95_halfwidth": 0.03029382041861928
        },
        "macro_f1": {
          "mean": 0.9044618243265458,
          "ci95_halfwidth": 0.03126646158122944
        },
        "nll": {
          "mean": 0.2592760912535359,
          "ci95_halfwidth": 0.07926095524569941
        },
        "brier": {
          "mean": 0.1503902871763866,
          "ci95_halfwidth": 0.05126919378606942
        },
        "ece": {
          "mean": 0.052881078447248916,
          "ci95_halfwidth": 0.018633830283246562
        },
        "learned_gamma_L": {
          "mean": 0.9166058042516017,
          "ci95_halfwidth": 0.10321008750755242
        },
        "learned_gamma_R": {
          "mean": 0.7057620302474408,
          "ci95_halfwidth": 0.3298091342403483
        },
        "latency_ms": {
          "mean": 1028.7449254000194,
          "ci95_halfwidth": 31.62405693424801
        },
        "dirichlet_energy": {
          "mean": 0.18059543369045417,
          "ci95_halfwidth": 0.09019433345543515
        }
      }
    }
  }
}
`````


## `audits/Q6_BBGN_SIGN_STATISTICAL_AUDIT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_BBGN_SIGN_STATISTICAL_AUDIT.json · Blob SHA: `2f7d920080db4de2e0f56e7fa0665808c61f0889`

`````json
{
  "audit": "Q6_BBGN_SIGN_STATISTICAL_AUDIT",
  "anti_leakage_verification": {
    "train_val_test_disjoint_sizes": [
      120,
      60,
      60
    ],
    "learnable_params_independent_of_test": true,
    "val_sign_selection_independent_of_test": true,
    "temp_calibration_uses_val_only": true,
    "val_nll_by_sign_seed0_L16_RegimeB": {
      "1.0": 0.3128130698554835,
      "-1.0": 0.7531572021875603
    }
  },
  "parameter_cost_comparison": {
    "Fixed_Sign_BBGN": {
      "sheaf_params": 0,
      "ridge_readout_params": 512,
      "temp_params": 1,
      "total_fitted": 513
    },
    "Val_Selected_Sign_BBGN": {
      "sheaf_params": 0,
      "val_discrete_bits": 1,
      "ridge_readout_params": 512,
      "temp_params": 1,
      "total_fitted": 513
    },
    "Learnable_Sign_BBGN": {
      "sheaf_params": 4,
      "ridge_readout_params": 512,
      "temp_params": 1,
      "total_fitted": 517,
      "overhead_pct": 0.7797
    }
  },
  "depth_4_regime_A": {
    "per_seed": {
      "Fixed_Sign_BBGN": [
        {
          "seed": 202601,
          "acc": 0.8,
          "nll": 0.5089495274338887
        },
        {
          "seed": 202602,
          "acc": 0.6,
          "nll": 0.7728970421461037
        },
        {
          "seed": 202603,
          "acc": 0.6666666666666666,
          "nll": 0.620322049010542
        },
        {
          "seed": 202604,
          "acc": 0.8166666666666667,
          "nll": 0.512271079524951
        },
        {
          "seed": 202605,
          "acc": 0.6833333333333333,
          "nll": 0.5292257893381328
        }
      ],
      "Val_Selected_Sign_BBGN": [
        {
          "seed": 202601,
          "acc": 0.8,
          "nll": 0.5089495274338887
        },
        {
          "seed": 202602,
          "acc": 0.6,
          "nll": 0.7728970421461037
        },
        {
          "seed": 202603,
          "acc": 0.5833333333333334,
          "nll": 0.58127435627501
        },
        {
          "seed": 202604,
          "acc": 0.8166666666666667,
          "nll": 0.512271079524951
        },
        {
          "seed": 202605,
          "acc": 0.6833333333333333,
          "nll": 0.5292257893381328
        }
      ],
      "Learnable_Sign_BBGN": [
        {
          "seed": 202601,
          "acc": 0.7166666666666667,
          "nll": 0.6012863438526674
        },
        {
          "seed": 202602,
          "acc": 0.7166666666666667,
          "nll": 0.6053120106775595
        },
        {
          "seed": 202603,
          "acc": 0.5833333333333334,
          "nll": 0.6272809875606743
        },
        {
          "seed": 202604,
          "acc": 0.7833333333333333,
          "nll": 0.55701139358779
        },
        {
          "seed": 202605,
          "acc": 0.7166666666666667,
          "nll": 0.6199780694191972
        }
      ]
    },
    "paired_comparisons": {
      "Learnable_minus_Fixed": {
        "delta_acc_per_seed": [
          -0.083333,
          0.116667,
          -0.083333,
          -0.033333,
          0.033333
        ],
        "delta_acc_mean": -0.0099998,
        "delta_acc_t_ci95_halfwidth": 0.10612807418817947,
        "wins_acc": 2,
        "delta_nll_per_seed": [
          0.092337,
          -0.167585,
          0.006959,
          0.04474,
          0.090752
        ],
        "delta_nll_mean": 0.013440599999999997,
        "delta_nll_t_ci95_halfwidth": 0.13314440394123997,
        "wins_nll_lower": 1
      },
      "ValSelected_minus_Fixed": {
        "delta_acc_per_seed": [
          0.0,
          0.0,
          -0.083333,
          0.0,
          0.0
        ],
        "delta_acc_mean": -0.0166666,
        "delta_acc_t_ci95_halfwidth": 0.04627389999028963,
        "wins_acc": 0,
        "delta_nll_per_seed": [
          0.0,
          0.0,
          -0.039048,
          0.0,
          0.0
        ],
        "delta_nll_mean": -0.0078096,
        "delta_nll_t_ci95_halfwidth": 0.021682925693552724,
        "wins_nll_lower": 1
      },
      "Learnable_minus_ValSelected": {
        "delta_acc_per_seed": [
          -0.083333,
          0.116667,
          0.0,
          -0.033333,
          0.033333
        ],
        "delta_acc_mean": 0.0066668000000000005,
        "delta_acc_t_ci95_halfwidth": 0.09323963357050843,
        "wins_acc": 2,
        "delta_nll_per_seed": [
          0.092337,
          -0.167585,
          0.046007,
          0.04474,
          0.090752
        ],
        "delta_nll_mean": 0.021250199999999997,
        "delta_nll_t_ci95_halfwidth": 0.13417332335049023,
        "wins_nll_lower": 1
      }
    }
  },
  "depth_4_regime_B": {
    "per_seed": {
      "Fixed_Sign_BBGN": [
        {
          "seed": 202601,
          "acc": 0.7166666666666667,
          "nll": 0.5944499748721691
        },
        {
          "seed": 202602,
          "acc": 0.6833333333333333,
          "nll": 0.6295089457128904
        },
        {
          "seed": 202603,
          "acc": 0.7,
          "nll": 0.6206856370787487
        },
        {
          "seed": 202604,
          "acc": 0.7,
          "nll": 0.5514827030490258
        },
        {
          "seed": 202605,
          "acc": 0.7666666666666667,
          "nll": 0.5430146762613599
        }
      ],
      "Val_Selected_Sign_BBGN": [
        {
          "seed": 202601,
          "acc": 0.7833333333333333,
          "nll": 0.48564138436227094
        },
        {
          "seed": 202602,
          "acc": 0.8166666666666667,
          "nll": 0.44141672582630626
        },
        {
          "seed": 202603,
          "acc": 0.7833333333333333,
          "nll": 0.49173735249804296
        },
        {
          "seed": 202604,
          "acc": 0.8666666666666667,
          "nll": 0.32610604816431527
        },
        {
          "seed": 202605,
          "acc": 0.8166666666666667,
          "nll": 0.3941970296008874
        }
      ],
      "Learnable_Sign_BBGN": [
        {
          "seed": 202601,
          "acc": 0.75,
          "nll": 0.515495666279232
        },
        {
          "seed": 202602,
          "acc": 0.7,
          "nll": 0.6318578492328671
        },
        {
          "seed": 202603,
          "acc": 0.7166666666666667,
          "nll": 0.5461272878223051
        },
        {
          "seed": 202604,
          "acc": 0.8333333333333334,
          "nll": 0.39463299777023614
        },
        {
          "seed": 202605,
          "acc": 0.6833333333333333,
          "nll": 0.5089546666450647
        }
      ]
    },
    "paired_comparisons": {
      "Learnable_minus_Fixed": {
        "delta_acc_per_seed": [
          0.033333,
          0.016667,
          0.016667,
          0.133333,
          -0.083333
        ],
        "delta_acc_mean": 0.0233334,
        "delta_acc_t_ci95_halfwidth": 0.09550831262566671,
        "wins_acc": 4,
        "delta_nll_per_seed": [
          -0.078954,
          0.002349,
          -0.074558,
          -0.15685,
          -0.03406
        ],
        "delta_nll_mean": -0.06841459999999999,
        "delta_nll_t_ci95_halfwidth": 0.0738695276372539,
        "wins_nll_lower": 4
      },
      "ValSelected_minus_Fixed": {
        "delta_acc_per_seed": [
          0.066667,
          0.133333,
          0.083333,
          0.166667,
          0.05
        ],
        "delta_acc_mean": 0.1,
        "delta_acc_t_ci95_halfwidth": 0.06033406085107438,
        "wins_acc": 5,
        "delta_nll_per_seed": [
          -0.108809,
          -0.188092,
          -0.128948,
          -0.225377,
          -0.148818
        ],
        "delta_nll_mean": -0.1600088,
        "delta_nll_t_ci95_halfwidth": 0.0581501042200384,
        "wins_nll_lower": 5
      },
      "Learnable_minus_ValSelected": {
        "delta_acc_per_seed": [
          -0.033333,
          -0.116667,
          -0.066667,
          -0.033333,
          -0.133333
        ],
        "delta_acc_mean": -0.0766666,
        "delta_acc_t_ci95_halfwidth": 0.057796447126477385,
        "wins_acc": 0,
        "delta_nll_per_seed": [
          0.029854,
          0.190441,
          0.05439,
          0.068527,
          0.114758
        ],
        "delta_nll_mean": 0.091594,
        "delta_nll_t_ci95_halfwidth": 0.07861643433010185,
        "wins_nll_lower": 0
      }
    }
  },
  "depth_16_regime_A": {
    "per_seed": {
      "Fixed_Sign_BBGN": [
        {
          "seed": 202601,
          "acc": 0.6,
          "nll": 0.6262182706780366
        },
        {
          "seed": 202602,
          "acc": 0.7333333333333333,
          "nll": 0.6105862810954331
        },
        {
          "seed": 202603,
          "acc": 0.5333333333333333,
          "nll": 0.6761392057465414
        },
        {
          "seed": 202604,
          "acc": 0.65,
          "nll": 0.6231361859356058
        },
        {
          "seed": 202605,
          "acc": 0.5833333333333334,
          "nll": 0.7786987044690097
        }
      ],
      "Val_Selected_Sign_BBGN": [
        {
          "seed": 202601,
          "acc": 0.6,
          "nll": 0.6262182706780366
        },
        {
          "seed": 202602,
          "acc": 0.7333333333333333,
          "nll": 0.6105862810954331
        },
        {
          "seed": 202603,
          "acc": 0.6166666666666667,
          "nll": 0.6527865137228808
        },
        {
          "seed": 202604,
          "acc": 0.6,
          "nll": 0.6897404994209023
        },
        {
          "seed": 202605,
          "acc": 0.5833333333333334,
          "nll": 0.7786987044690097
        }
      ],
      "Learnable_Sign_BBGN": [
        {
          "seed": 202601,
          "acc": 0.65,
          "nll": 0.6467689760718998
        },
        {
          "seed": 202602,
          "acc": 0.7,
          "nll": 0.5872136633257203
        },
        {
          "seed": 202603,
          "acc": 0.6166666666666667,
          "nll": 0.6339101867594611
        },
        {
          "seed": 202604,
          "acc": 0.6333333333333333,
          "nll": 0.6530789075205609
        },
        {
          "seed": 202605,
          "acc": 0.6666666666666666,
          "nll": 0.6345676887082832
        }
      ]
    },
    "paired_comparisons": {
      "Learnable_minus_Fixed": {
        "delta_acc_per_seed": [
          0.05,
          -0.033333,
          0.083333,
          -0.016667,
          0.083333
        ],
        "delta_acc_mean": 0.0333332,
        "delta_acc_t_ci95_halfwidth": 0.06863534157701855,
        "wins_acc": 3,
        "delta_nll_per_seed": [
          0.020551,
          -0.023373,
          -0.042229,
          0.029943,
          -0.144131
        ],
        "delta_nll_mean": -0.0318478,
        "delta_nll_t_ci95_halfwidth": 0.08636227395688974,
        "wins_nll_lower": 3
      },
      "ValSelected_minus_Fixed": {
        "delta_acc_per_seed": [
          0.0,
          0.0,
          0.083333,
          -0.05,
          0.0
        ],
        "delta_acc_mean": 0.0066666,
        "delta_acc_t_ci95_halfwidth": 0.05961982286254521,
        "wins_acc": 1,
        "delta_nll_per_seed": [
          0.0,
          0.0,
          -0.023353,
          0.066604,
          0.0
        ],
        "delta_nll_mean": 0.0086502,
        "delta_nll_t_ci95_halfwidth": 0.04214038965217557,
        "wins_nll_lower": 1
      },
      "Learnable_minus_ValSelected": {
        "delta_acc_per_seed": [
          0.05,
          -0.033333,
          0.0,
          0.033333,
          0.083333
        ],
        "delta_acc_mean": 0.026666600000000002,
        "delta_acc_t_ci95_halfwidth": 0.05591290635351255,
        "wins_acc": 3,
        "delta_nll_per_seed": [
          0.020551,
          -0.023373,
          -0.018876,
          -0.036662,
          -0.144131
        ],
        "delta_nll_mean": -0.0404982,
        "delta_nll_t_ci95_halfwidth": 0.07664766439946549,
        "wins_nll_lower": 4
      }
    }
  },
  "depth_16_regime_B": {
    "per_seed": {
      "Fixed_Sign_BBGN": [
        {
          "seed": 202601,
          "acc": 0.5166666666666667,
          "nll": 0.6958562819725667
        },
        {
          "seed": 202602,
          "acc": 0.48333333333333334,
          "nll": 0.735612175985294
        },
        {
          "seed": 202603,
          "acc": 0.4166666666666667,
          "nll": 0.699732831263519
        },
        {
          "seed": 202604,
          "acc": 0.5166666666666667,
          "nll": 0.693917443302341
        },
        {
          "seed": 202605,
          "acc": 0.4166666666666667,
          "nll": 0.8277897177299347
        }
      ],
      "Val_Selected_Sign_BBGN": [
        {
          "seed": 202601,
          "acc": 0.8833333333333333,
          "nll": 0.28809625433646885
        },
        {
          "seed": 202602,
          "acc": 0.9166666666666666,
          "nll": 0.22459350400293782
        },
        {
          "seed": 202603,
          "acc": 0.9333333333333333,
          "nll": 0.32270595372748845
        },
        {
          "seed": 202604,
          "acc": 0.9333333333333333,
          "nll": 0.16517969733879478
        },
        {
          "seed": 202605,
          "acc": 0.8833333333333333,
          "nll": 0.27516195231748214
        }
      ],
      "Learnable_Sign_BBGN": [
        {
          "seed": 202601,
          "acc": 0.9,
          "nll": 0.3072424601662459
        },
        {
          "seed": 202602,
          "acc": 0.8666666666666667,
          "nll": 0.32081913602331796
        },
        {
          "seed": 202603,
          "acc": 0.8833333333333333,
          "nll": 0.3411061149963496
        },
        {
          "seed": 202604,
          "acc": 0.9333333333333333,
          "nll": 0.19203890493975592
        },
        {
          "seed": 202605,
          "acc": 0.95,
          "nll": 0.13517384014201014
        }
      ]
    },
    "paired_comparisons": {
      "Learnable_minus_Fixed": {
        "delta_acc_per_seed": [
          0.383333,
          0.383333,
          0.466667,
          0.416667,
          0.533333
        ],
        "delta_acc_mean": 0.43666659999999996,
        "delta_acc_t_ci95_halfwidth": 0.07934356012986546,
        "wins_acc": 5,
        "delta_nll_per_seed": [
          -0.388614,
          -0.414793,
          -0.358627,
          -0.501879,
          -0.692616
        ],
        "delta_nll_mean": -0.4713058,
        "delta_nll_t_ci95_halfwidth": 0.1673266831305801,
        "wins_nll_lower": 5
      },
      "ValSelected_minus_Fixed": {
        "delta_acc_per_seed": [
          0.366667,
          0.433333,
          0.516667,
          0.416667,
          0.466667
        ],
        "delta_acc_mean": 0.44000020000000006,
        "delta_acc_t_ci95_halfwidth": 0.06956522820036687,
        "wins_acc": 5,
        "delta_nll_per_seed": [
          -0.40776,
          -0.511019,
          -0.377027,
          -0.528738,
          -0.552628
        ],
        "delta_nll_mean": -0.4754344,
        "delta_nll_t_ci95_halfwidth": 0.09683831016737356,
        "wins_nll_lower": 5
      },
      "Learnable_minus_ValSelected": {
        "delta_acc_per_seed": [
          0.016667,
          -0.05,
          -0.05,
          0.0,
          0.066667
        ],
        "delta_acc_mean": -0.0033332,
        "delta_acc_t_ci95_halfwidth": 0.06103989990199678,
        "wins_acc": 2,
        "delta_nll_per_seed": [
          0.019146,
          0.096226,
          0.0184,
          0.026859,
          -0.139988
        ],
        "delta_nll_mean": 0.004128599999999999,
        "delta_nll_t_ci95_halfwidth": 0.10788443953933853,
        "wins_nll_lower": 1
      }
    }
  }
}
`````


## `audits/Q6_BINOCULAR_IMAGE_PRODUCT_AUDIT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_BINOCULAR_IMAGE_PRODUCT_AUDIT.json · Blob SHA: `1407f58323e6d65d3f14b41cb78fd71d4cd1b7b0`

`````json
{
  "ambient_product": {
    "cartesian_pairs": 64,
    "left_labels": 8,
    "right_labels": 8,
    "six_bit_states": 64,
    "status": "EXACT"
  },
  "claims_not_made": [
    "The common-input binocular map is surjective onto all 64 Q6 states.",
    "The 12/64 grid coverage is a theorem about the continuous domain.",
    "Independent left/right inputs are physiologically established."
  ],
  "common_input_grid": {
    "ambient_states": 64,
    "coverage_fraction": 0.1875,
    "grid_points": 10625,
    "joint_pairs_observed": 12,
    "left_marginal_patterns": 8,
    "right_marginal_patterns": 8,
    "status": "NUMERIC_GRID_ONLY"
  },
  "encoding": "C1_sphere",
  "execution_status": "REPRODUCIBLE_FINITE_AUDIT",
  "logical_distinction": {
    "common_input_surjectivity": "OPEN",
    "eye_specificity_implies_joint_surjectivity": false,
    "marginal_8x8_implies_common_image_64": false,
    "product_domain_surjectivity": "EXACT_IF_BOTH_COMPONENT_MAPS_SURJECTIVE"
  },
  "schema": "Q6_BINOCULAR_IMAGE_PRODUCT_AUDIT_v1",
  "source": "audits/VESICA_BINARY_COMPLETION.json"
}

`````


## `audits/Q6_BULK_BOUNDARY.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_BULK_BOUNDARY.json · Blob SHA: `9838e03e4ec84139f913599fd78304ca7a9a6ef5`

`````json
{
  "A_exactness_table": {
    "1": {
      "dim_Ck": 192,
      "rank_dk": 63,
      "dim_ker_dk": 129,
      "rank_dk1": 129,
      "betti_k": 0,
      "exact_im_dk1_eq_ker_dk": true
    },
    "2": {
      "dim_Ck": 240,
      "rank_dk": 129,
      "dim_ker_dk": 111,
      "rank_dk1": 111,
      "betti_k": 0,
      "exact_im_dk1_eq_ker_dk": true
    },
    "3": {
      "dim_Ck": 160,
      "rank_dk": 111,
      "dim_ker_dk": 49,
      "rank_dk1": 49,
      "betti_k": 0,
      "exact_im_dk1_eq_ker_dk": true
    },
    "4": {
      "dim_Ck": 60,
      "rank_dk": 49,
      "dim_ker_dk": 11,
      "rank_dk1": 11,
      "betti_k": 0,
      "exact_im_dk1_eq_ker_dk": true
    },
    "5": {
      "dim_Ck": 12,
      "rank_dk": 11,
      "dim_ker_dk": 1,
      "rank_dk1": 1,
      "betti_k": 0,
      "exact_im_dk1_eq_ker_dk": true
    },
    "6": {
      "dim_Ck": 1,
      "rank_dk": 1,
      "dim_ker_dk": 0,
      "rank_dk1": 0,
      "betti_k": 0,
      "exact_im_dk1_eq_ker_dk": true
    }
  },
  "A_annihilation": {
    "rank_d3": 111,
    "dim_ker_d2": 111,
    "d2_d3_max": 0.0,
    "im_d3_eq_ker_d2": true,
    "dim_ker_d3": 49,
    "note_49": "dim ker d3 = 160-111 = 49 == mixed sector dim of T196 (numerology, not theorem)"
  },
  "C_bulk_boundary": {
    "H2_skeleton_dim": 111,
    "H3_relative_dim": 111,
    "isomorphic": true,
    "map": "d_3: C^3 -> ker d_2 descends to iso C^3/im d_4 ~= H_2(K^2)",
    "shift": "k -> k+1 (middle-dimensional), NOT Poincare 6-k",
    "generalization": "H_k(K^2) ~= H_{k+1}(I^6,K^2): skeleton homology = relative bulk homology"
  },
  "D_hodge_laplacians": {
    "0": {
      "dim": 64,
      "min_eig": 8.36136715420821e-16,
      "max_eig": 12.000000000000002,
      "kernel_dim": 1,
      "betti_expected": 1,
      "psd": true,
      "gap_nonzero": 1.999999999999994
    },
    "1": {
      "dim": 192,
      "min_eig": 1.9999999999999982,
      "max_eig": 12.000000000000002,
      "kernel_dim": 0,
      "betti_expected": 0,
      "psd": true,
      "gap_nonzero": 1.9999999999999982
    },
    "2": {
      "dim": 240,
      "min_eig": 4.0,
      "max_eig": 12.000000000000004,
      "kernel_dim": 0,
      "betti_expected": 0,
      "psd": true,
      "gap_nonzero": 4.0
    },
    "3": {
      "dim": 160,
      "min_eig": 6.000000000000003,
      "max_eig": 12.000000000000002,
      "kernel_dim": 0,
      "betti_expected": 0,
      "psd": true,
      "gap_nonzero": 6.000000000000003
    },
    "4": {
      "dim": 60,
      "min_eig": 7.999999999999995,
      "max_eig": 11.999999999999998,
      "kernel_dim": 0,
      "betti_expected": 0,
      "psd": true,
      "gap_nonzero": 7.999999999999995
    },
    "5": {
      "dim": 12,
      "min_eig": 9.999999999999998,
      "max_eig": 12.0,
      "kernel_dim": 0,
      "betti_expected": 0,
      "psd": true,
      "gap_nonzero": 9.999999999999998
    },
    "6": {
      "dim": 1,
      "min_eig": 12.0,
      "max_eig": 12.0,
      "kernel_dim": 0,
      "betti_expected": 0,
      "psd": true,
      "gap_nonzero": 12.0
    },
    "note": "ker Delta_k = harmonic k-chains = Betti_k; full complex contractible so only k=0 has kernel 1"
  },
  "D_lefschetz_verdict": {
    "on_2skeleton": "no PD -> hard Lefschetz not formulable",
    "on_full_cube": "contractible -> HL vacuous",
    "on_boundary_S5": "odd sphere -> HL impossible",
    "on_pair": "relative Lefschetz duality holds but degenerate (single interior cell)",
    "on_1p7p7p49": "decomposition is coordinate-based; symmetry-adapted status = T199"
  }
}
`````


## `audits/Q6_CARTAN_IDENTITIES.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_CARTAN_IDENTITIES.json · Blob SHA: `bd9b51780f979aafd8b0bc25a6b964486b61663c`

`````json
{
  "A_cap_quantization": {
    "cap0": [
      {
        "face": 0,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 1,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 16,
        "angle": 2.0943951023931957,
        "axis": [
          0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 17,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 80,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 81,
        "angle": 2.0943951023931957,
        "axis": [
          0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      }
    ],
    "cap7": [
      {
        "face": 14,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 15,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 30,
        "angle": 2.0943951023931957,
        "axis": [
          0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 31,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 94,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 95,
        "angle": 2.0943951023931957,
        "axis": [
          0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      }
    ],
    "coframe_perturbation": {
      "dH_max": 0.0,
      "dT_max": 0.961908684024721,
      "dangle_max": 0.0,
      "note": "H depends on X radial links only; T depends on E coframe"
    }
  },
  "B_burgers": {
    "base_vertex_norm_spread_max": 0.44142708741340186,
    "orientation_reversal_residual_max": 9.074023399702204,
    "t_only_faces": [
      {
        "face": 124,
        "pair": [
          1,
          4
        ],
        "reps": [
          5,
          7
        ],
        "burgers": [
          2.0134830953123326,
          2.510207689358526,
          2.0134830953123344
        ],
        "burgers_norm": 3.7959677282521436
      },
      {
        "face": 125,
        "pair": [
          1,
          4
        ],
        "reps": [
          5,
          7
        ],
        "burgers": [
          2.013483095312334,
          2.5102076893585274,
          -2.0134830953123344
        ],
        "burgers_norm": 3.7959677282521453
      },
      {
        "face": 126,
        "pair": [
          1,
          4
        ],
        "reps": [
          5,
          7
        ],
        "burgers": [
          -2.0134830953123335,
          2.5102076893585252,
          2.013483095312335
        ],
        "burgers_norm": 3.7959677282521436
      },
      {
        "face": 127,
        "pair": [
          1,
          4
        ],
        "reps": [
          5,
          7
        ],
        "burgers": [
          -2.013483095312334,
          2.5102076893585252,
          -2.013483095312334
        ],
        "burgers_norm": 3.7959677282521436
      },
      {
        "face": 176,
        "pair": [
          2,
          5
        ],
        "reps": [
          0,
          4
        ],
        "burgers": [
          -0.7522473439039563,
          -3.168091707317278,
          -3.1680917073172785
        ],
        "burgers_norm": 4.5430701291478615
      },
      {
        "face": 177,
        "pair": [
          2,
          5
        ],
        "reps": [
          0,
          4
        ],
        "burgers": [
          -0.7522473439039563,
          -3.1680917073172776,
          3.1680917073172776
        ],
        "burgers_norm": 4.5430701291478615
      },
      {
        "face": 178,
        "pair": [
          2,
          5
        ],
        "reps": [
          0,
          4
        ],
        "burgers": [
          -0.7522473439039588,
          3.168091707317279,
          -3.168091707317279
        ],
        "burgers_norm": 4.543070129147863
      },
      {
        "face": 179,
        "pair": [
          2,
          5
        ],
        "reps": [
          0,
          4
        ],
        "burgers": [
          -0.7522473439039536,
          3.1680917073172776,
          3.168091707317277
        ],
        "burgers_norm": 4.543070129147861
      }
    ]
  },
  "C_polar_duality": {
    "n_pairs": 6,
    "pairs": [
      {
        "sign_pattern": [
          0,
          1,
          3,
          2
        ],
        "face0": 0,
        "face7": 14,
        "angle0": 2.0943951023931957,
        "angle7": 2.0943951023931957,
        "axis0": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "axis7": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "axis_diff": 0.0,
        "t0": 1.3080081421866594,
        "t7": 2.325897890417565
      },
      {
        "sign_pattern": [
          4,
          5,
          7,
          6
        ],
        "face0": 1,
        "face7": 15,
        "angle0": 2.0943951023931957,
        "angle7": 2.0943951023931957,
        "axis0": [
          -0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "axis7": [
          -0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "axis_diff": 0.0,
        "t0": 1.3080081421866598,
        "t7": 2.325897890417567
      },
      {
        "sign_pattern": [
          0,
          1,
          5,
          4
        ],
        "face0": 16,
        "face7": 30,
        "angle0": 2.0943951023931957,
        "angle7": 2.0943951023931957,
        "axis0": [
          0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "axis7": [
          0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "axis_diff": 0.0,
        "t0": 1.3080081421866592,
        "t7": 2.325897890417569
      },
      {
        "sign_pattern": [
          2,
          3,
          7,
          6
        ],
        "face0": 17,
        "face7": 31,
        "angle0": 2.0943951023931957,
        "angle7": 2.0943951023931957,
        "axis0": [
          -0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "axis7": [
          -0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "axis_diff": 0.0,
        "t0": 1.3080081421866598,
        "t7": 2.3258978904175676
      },
      {
        "sign_pattern": [
          0,
          2,
          6,
          4
        ],
        "face0": 80,
        "face7": 94,
        "angle0": 2.0943951023931957,
        "angle7": 2.0943951023931957,
        "axis0": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "axis7": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "axis_diff": 0.0,
        "t0": 1.3080081421866594,
        "t7": 2.3258978904175684
      },
      {
        "sign_pattern": [
          1,
          3,
          7,
          5
        ],
        "face0": 81,
        "face7": 95,
        "angle0": 2.0943951023931957,
        "angle7": 2.0943951023931957,
        "axis0": [
          0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "axis7": [
          0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "axis_diff": 0.0,
        "t0": 1.3080081421866598,
        "t7": 2.3258978904175684
      }
    ],
    "angle_diffs": [
      0.0,
      0.0,
      0.0,
      0.0,
      0.0,
      0.0
    ],
    "axis_diffs": [
      0.0,
      0.0,
      0.0,
      0.0,
      0.0,
      0.0
    ]
  }
}
`````


## `audits/Q6_CARTAN_RT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_CARTAN_RT.json · Blob SHA: `04788616a7f94687949370c03c16ef53799d14e7`

`````json
{
  "construction": "T190 sector-resolved discrete Cartan (R,T) on Q6; conventions of audit_q6_discrete_cartan",
  "class_summary": {
    "ss": {
      "n": 48,
      "E_T": 324.6851640241246,
      "mean_tnorm": 1.9867023913528146,
      "mean_holonomy_angle": 1.7418368680039975,
      "sum_holonomy_angle": 83.60816966419183,
      "share_E_T": 0.24191377646081683
    },
    "sr": {
      "n": 144,
      "E_T": 994.3477195764991,
      "mean_tnorm": 2.251186577267315,
      "mean_holonomy_angle": 0.49457930832780417,
      "sum_holonomy_angle": 71.21942039920381,
      "share_E_T": 0.7408604969091819
    },
    "rr": {
      "n": 48,
      "E_T": 23.119550933068098,
      "mean_tnorm": 0.5226444568723134,
      "mean_holonomy_angle": 0.1206624080789473,
      "sum_holonomy_angle": 5.7917955877894745,
      "share_E_T": 0.017225726630001305
    }
  },
  "per_shell_ss": {
    "0": {
      "n": 6,
      "E_T": 10.26531180015958,
      "hang_sum": 12.566370614359176,
      "mean_holonomy_angle": 2.094395102393196,
      "holonomy_all_exact_2pi3": true,
      "holonomy_min": 2.0943951023931957,
      "holonomy_max": 2.0943951023931957
    },
    "1": {
      "n": 6,
      "E_T": 73.8260295598806,
      "hang_sum": 6.925438864132008,
      "mean_holonomy_angle": 1.154239810688668,
      "holonomy_all_exact_2pi3": false,
      "holonomy_min": 0.8656798580165016,
      "holonomy_max": 1.7313597160330012
    },
    "2": {
      "n": 6,
      "E_T": 73.82602955988068,
      "hang_sum": 6.925438864132009,
      "mean_holonomy_angle": 1.1542398106886682,
      "holonomy_all_exact_2pi3": false,
      "holonomy_min": 0.8656798580165018,
      "holonomy_max": 1.7313597160330012
    },
    "3": {
      "n": 6,
      "E_T": 73.8260295598806,
      "hang_sum": 6.925438864132008,
      "mean_holonomy_angle": 1.154239810688668,
      "holonomy_all_exact_2pi3": false,
      "holonomy_min": 0.8656798580165018,
      "holonomy_max": 1.7313597160330012
    },
    "4": {
      "n": 6,
      "E_T": 20.160985854809937,
      "hang_sum": 12.566370614359165,
      "mean_holonomy_angle": 2.0943951023931944,
      "holonomy_all_exact_2pi3": false,
      "holonomy_min": 0.24135999775869268,
      "holonomy_max": 3.020912654710445
    },
    "5": {
      "n": 6,
      "E_T": 20.160985854809944,
      "hang_sum": 12.566370614359165,
      "mean_holonomy_angle": 2.0943951023931944,
      "holonomy_all_exact_2pi3": false,
      "holonomy_min": 0.24135999775869268,
      "holonomy_max": 3.020912654710445
    },
    "6": {
      "n": 6,
      "E_T": 20.160985854809937,
      "hang_sum": 12.566370614359165,
      "mean_holonomy_angle": 2.0943951023931944,
      "holonomy_all_exact_2pi3": false,
      "holonomy_min": 0.24135999775869268,
      "holonomy_max": 3.020912654710445
    },
    "7": {
      "n": 6,
      "E_T": 32.45880597989335,
      "hang_sum": 12.566370614359176,
      "mean_holonomy_angle": 2.094395102393196,
      "holonomy_all_exact_2pi3": true,
      "holonomy_min": 2.0943951023931957,
      "holonomy_max": 2.0943951023931957
    }
  },
  "cap_stats": {
    "shell0": {
      "n_faces": 6,
      "E_T": 10.26531180015958,
      "mean_tnorm": 1.3080081421866596,
      "mean_holonomy": 2.094395102393196
    },
    "shell7": {
      "n_faces": 6,
      "E_T": 32.45880597989335,
      "mean_tnorm": 2.325897890417567,
      "mean_holonomy": 2.094395102393196
    },
    "throat_mixed": {
      "n_faces": 80,
      "E_T": 256.0117389312692,
      "mean_holonomy": 0.24367291127816984
    }
  },
  "psu_at": {
    "n_complement_pairs": 120,
    "psu_half": {
      "n": 80,
      "E_T": 463.93247806441843,
      "mean_holonomy": 0.7853981670474746
    },
    "at_half": {
      "n": 80,
      "E_T": 622.2082175380034,
      "mean_holonomy": 0.9786712423141697
    },
    "mid_faces": {
      "n": 80,
      "E_T": 256.0117389312692,
      "mean_holonomy": 0.24367291127816984
    },
    "refl_dt2_mean": 7.515848807678448,
    "refl_dt2_max": 35.477081891535796,
    "refl_dhang_mean": 0.4790977980111837,
    "refl_dhang_max": 2.1552327966939435
  },
  "joint_RT_classes": {
    "TH": 232,
    "T-": 8
  },
  "totals": {
    "E_T_total": 1342.1524345336918,
    "faces_T_nonzero": 240,
    "faces_H_nonzero": 232
  }
}
`````


## `audits/Q6_CELL_HODGE.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_CELL_HODGE.json · Blob SHA: `41282c7cf2384ce234aacdca4f5a852e2a5bbdc9`

`````json
{
  "f_vector_cubical_6cube": {
    "0": 64,
    "1": 192,
    "2": 240,
    "3": 160,
    "4": 60,
    "5": 12,
    "6": 1
  },
  "euler_full": 1,
  "euler_boundary_S5": 0,
  "boundary_squared_max": 0.0,
  "ranks_dk": {
    "1": 63,
    "2": 129,
    "3": 111,
    "4": 49,
    "5": 11,
    "6": 1
  },
  "betti_full_complex": {
    "0": 1,
    "1": 0,
    "2": 0,
    "3": 0,
    "4": 0,
    "5": 0,
    "6": 0
  },
  "two_skeleton": {
    "b0": 1,
    "b1": 0,
    "b2": 111
  },
  "L0_spectrum": {
    "0": 1,
    "2": 6,
    "4": 15,
    "6": 20,
    "8": 15,
    "10": 6,
    "12": 1
  },
  "L0_expected_hypercube": {
    "0": 1,
    "2": 6,
    "4": 15,
    "6": 20,
    "8": 15,
    "10": 6,
    "12": 1
  },
  "L0_matches": true,
  "flag_complex_note": "max clique in Q6 graph = 2, so the clique/flag complex IS the graph; the cubical complex is the correct cellular structure"
}
`````


## `audits/Q6_CUP_PRODUCT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_CUP_PRODUCT.json · Blob SHA: `ddbb7eeb72d6fa1aa04cdba187c3ed1ea8683a76`

`````json
{
  "construction": "tensor product DGA (x)^6 C*(I), interval rules v0^e=e, e^v1=e, Koszul signs",
  "leibniz_max_err": 3.552713678800501e-15,
  "leibniz_holds": true,
  "betti_skeleton": {
    "0": 1,
    "1": 0,
    "2": 111
  },
  "cup_algebra_skeleton": {
    "b1": 0,
    "nontrivial_products": "none -- H^1 = 0, so the only nonzero cup products are unital; H^2 cup H^2 = 0 (no 4-cells in skeleton)",
    "cup_of_ker_d1_lands_in_im_d1_max_residual": 2.7755575615628914e-15,
    "zero_in_cohomology": true
  },
  "structural_reason": "For skeleton cocycles a,b in ker d1: d2(a^b) = da^b - a^db = 0 in the FULL complex, so a^b in ker d2 = im d1 (H^2 of ambient cube = 0, contractible).  Hence every cup product of skeleton 1-classes is already exact -- the cup algebra of K^(2) is trivial.  The T201 six-dim channel therefore CANNOT appear as a cup-product constituent on the skeleton; multiplicative structure must live in the bulk (relative cohomology or ker d3 with intersection pairing)."
}
`````


## `audits/Q6_D6_CONSTRAINED_MULTISEED.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_D6_CONSTRAINED_MULTISEED.json · Blob SHA: `6b16457e318bffd448820bf25e6ab04e4bbdd8d5`

`````json
{
  "epistemic_limits": {
    "49_sector_mechanism": "NOT_ESTABLISHED",
    "bootstrap_unit": "synthetic stimuli nested within five independently seeded datasets; this does not replace independent human participants",
    "human_eye_tracking": "NOT_USED",
    "neural_data": "NOT_USED",
    "physiological_claim": "NOT_MADE",
    "synthetic_only": true
  },
  "mean_shared_forman_frobenius_norm": 6.9277383745811605,
  "mean_test_metrics_across_seeds": {
    "direction_shared_12_parameter": {
      "test_log_rmse": 0.16936756991622084,
      "test_mean_absolute_relative_error": 0.11978840256911441,
      "test_median_absolute_relative_error": 0.08385966788959795
    },
    "edgewise_learned_384_parameter": {
      "test_log_rmse": 0.17056372622860727,
      "test_mean_absolute_relative_error": 0.12180281947679894,
      "test_median_absolute_relative_error": 0.08714168202068115
    },
    "ordinary_graph": {
      "test_log_rmse": 0.16905737649004396,
      "test_mean_absolute_relative_error": 0.11924040652358499,
      "test_median_absolute_relative_error": 0.08336306151525429
    },
    "orthogonal_spherical_sheaf": {
      "test_log_rmse": 0.16905343015479818,
      "test_mean_absolute_relative_error": 0.11924573071939948,
      "test_median_absolute_relative_error": 0.08338133659339719
    }
  },
  "per_seed": [
    {
      "candidate_validation_log_rmse": [
        {
          "regularization": 2,
          "validation_log_rmse": 0.15787880338949767
        },
        {
          "regularization": 1,
          "validation_log_rmse": 0.15792008796189574
        },
        {
          "regularization": 0.5,
          "validation_log_rmse": 0.157986911272279
        },
        {
          "regularization": 0.2,
          "validation_log_rmse": 0.15808754864712612
        },
        {
          "regularization": 0.05,
          "validation_log_rmse": 0.1581116340462536
        }
      ],
      "metrics": {
        "direction_shared_12_parameter": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.1751094209572695,
          "test_mean_absolute_relative_error": 0.1216440205477592,
          "test_median_absolute_relative_error": 0.08135599438728226,
          "validation_log_rmse": 0.15787880338949767
        },
        "edgewise_learned_384_parameter": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.17662986520145274,
          "test_mean_absolute_relative_error": 0.12340622978744521,
          "test_median_absolute_relative_error": 0.08604360381736983,
          "validation_log_rmse": 0.159883994483623
        },
        "ordinary_graph": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.17495153751087772,
          "test_mean_absolute_relative_error": 0.12139138850070738,
          "test_median_absolute_relative_error": 0.08190534861501458,
          "validation_log_rmse": 0.15760481583826985
        },
        "orthogonal_spherical_sheaf": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.17494771193870295,
          "test_mean_absolute_relative_error": 0.12139312891486145,
          "test_median_absolute_relative_error": 0.08190027681155498,
          "validation_log_rmse": 0.15760219671549272
        }
      },
      "operator": {
        "bochner_min_eigenvalue": -7.859665769012557e-15,
        "decomposition_reconstruction_error": 0,
        "direction_t_values": [
          [
            0.006558000874804348,
            0.002362065508227762
          ],
          [
            -0.046596022200732,
            -0.07466139553887158
          ],
          [
            -0.051484104888273874,
            -0.05628631805413242
          ],
          [
            0.006846501958994333,
            0.003373124767141189
          ],
          [
            -0.04493436272102769,
            -0.07422196603118913
          ],
          [
            -0.050548390936451304,
            -0.05589207157282833
          ]
        ],
        "edgewise_reference_filter_tau": 0.06394025335796329,
        "forman_frobenius_norm": 2.6422123639437554,
        "forman_nonzero_vertex_blocks": 64,
        "gain_max": 1.0746613955388715,
        "gain_min": 0.9253386044611284,
        "laplacian_max_eigenvalue": 12.034784509628606,
        "laplacian_min_eigenvalue": 6.977305959295603e-15,
        "parameter_count": 12,
        "shared_filter_tau": 0.07478322518196664
      },
      "sector_49_training_mass_fraction": 0.7841637261820749,
      "seed": 20261215,
      "selected_shared_regularization": 2,
      "selected_validation_log_rmse": 0.15787880338949767,
      "split_sizes": {
        "test": 305,
        "train": 1417,
        "validation": 303
      },
      "stimuli_skipped": 0,
      "stimuli_used": 2025,
      "training_states_observed": 58,
      "training_states_unobserved": 6
    },
    {
      "candidate_validation_log_rmse": [
        {
          "regularization": 0.05,
          "validation_log_rmse": 0.1640521321229637
        },
        {
          "regularization": 0.2,
          "validation_log_rmse": 0.16413171929585763
        },
        {
          "regularization": 0.5,
          "validation_log_rmse": 0.1642001679559672
        },
        {
          "regularization": 1,
          "validation_log_rmse": 0.16424086907368185
        },
        {
          "regularization": 2,
          "validation_log_rmse": 0.16428744650498794
        }
      ],
      "metrics": {
        "direction_shared_12_parameter": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.1717925444208376,
          "test_mean_absolute_relative_error": 0.11879121251248832,
          "test_median_absolute_relative_error": 0.07863799045681698,
          "validation_log_rmse": 0.1640521321229637
        },
        "edgewise_learned_384_parameter": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.1736295567760037,
          "test_mean_absolute_relative_error": 0.12126218617349044,
          "test_median_absolute_relative_error": 0.08878422012139428,
          "validation_log_rmse": 0.16742165777824902
        },
        "ordinary_graph": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.17138347304230628,
          "test_mean_absolute_relative_error": 0.11804602218203758,
          "test_median_absolute_relative_error": 0.07793127081623365,
          "validation_log_rmse": 0.16398846647163007
        },
        "orthogonal_spherical_sheaf": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.17137759230723562,
          "test_mean_absolute_relative_error": 0.11804430807551337,
          "test_median_absolute_relative_error": 0.07793831724477117,
          "validation_log_rmse": 0.16398698899466807
        }
      },
      "operator": {
        "bochner_min_eigenvalue": -4.884981308350689e-15,
        "decomposition_reconstruction_error": 0,
        "direction_t_values": [
          [
            0.011797419203445791,
            -0.016750060029002034
          ],
          [
            -0.19999999999999996,
            -0.19999999999999996
          ],
          [
            -0.19999999999999996,
            -0.19999999999999996
          ],
          [
            0.018083984350996174,
            -0.008591646626715743
          ],
          [
            -0.1984577161352996,
            -0.19999999999999996
          ],
          [
            -0.19999999999999996,
            -0.19999999999999996
          ]
        ],
        "edgewise_reference_filter_tau": 0.06400780044703225,
        "forman_frobenius_norm": 9.751762306669294,
        "forman_nonzero_vertex_blocks": 64,
        "gain_max": 1.2,
        "gain_min": 0.8,
        "laplacian_max_eigenvalue": 12.320708761805466,
        "laplacian_min_eigenvalue": 1.7347233998862195e-15,
        "parameter_count": 12,
        "shared_filter_tau": 0.07304774566135551
      },
      "sector_49_training_mass_fraction": 0.7894001411432604,
      "seed": 20261216,
      "selected_shared_regularization": 0.05,
      "selected_validation_log_rmse": 0.1640521321229637,
      "split_sizes": {
        "test": 305,
        "train": 1417,
        "validation": 303
      },
      "stimuli_skipped": 0,
      "stimuli_used": 2025,
      "training_states_observed": 59,
      "training_states_unobserved": 5
    },
    {
      "candidate_validation_log_rmse": [
        {
          "regularization": 0.05,
          "validation_log_rmse": 0.18159810119994624
        },
        {
          "regularization": 0.2,
          "validation_log_rmse": 0.18160485715099475
        },
        {
          "regularization": 0.5,
          "validation_log_rmse": 0.18161078499874453
        },
        {
          "regularization": 1,
          "validation_log_rmse": 0.18161465083396355
        },
        {
          "regularization": 2,
          "validation_log_rmse": 0.18162629289223126
        }
      ],
      "metrics": {
        "direction_shared_12_parameter": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.15970818251157992,
          "test_mean_absolute_relative_error": 0.11714462748308334,
          "test_median_absolute_relative_error": 0.08765873912362195,
          "validation_log_rmse": 0.18159810119994624
        },
        "edgewise_learned_384_parameter": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.1611739341514085,
          "test_mean_absolute_relative_error": 0.11814719759225523,
          "test_median_absolute_relative_error": 0.08658890558168371,
          "validation_log_rmse": 0.18292991922004312
        },
        "ordinary_graph": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.1592347976657118,
          "test_mean_absolute_relative_error": 0.11627719361689663,
          "test_median_absolute_relative_error": 0.0872631211362268,
          "validation_log_rmse": 0.18150660212370792
        },
        "orthogonal_spherical_sheaf": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.15922703373903102,
          "test_mean_absolute_relative_error": 0.11628248505328685,
          "test_median_absolute_relative_error": 0.08732518420513045,
          "validation_log_rmse": 0.18149970757207126
        }
      },
      "operator": {
        "bochner_min_eigenvalue": 5.851764385556013e-15,
        "decomposition_reconstruction_error": 0,
        "direction_t_values": [
          [
            0.012183977614866004,
            -0.01776887215486861
          ],
          [
            -0.19438868636199041,
            -0.19999999999999996
          ],
          [
            -0.19999999999999996,
            -0.19999999999999996
          ],
          [
            0.011903948637478345,
            -0.031628084239809784
          ],
          [
            -0.19999999999999996,
            -0.19999999999999996
          ],
          [
            -0.19999999999999996,
            -0.19999999999999996
          ]
        ],
        "edgewise_reference_filter_tau": 0.06337689038670237,
        "forman_frobenius_norm": 9.737737644431236,
        "forman_nonzero_vertex_blocks": 64,
        "gain_max": 1.2,
        "gain_min": 0.8,
        "laplacian_max_eigenvalue": 12.322632137060685,
        "laplacian_min_eigenvalue": -5.1041527775186485e-15,
        "parameter_count": 12,
        "shared_filter_tau": 0.07303634402046484
      },
      "sector_49_training_mass_fraction": 0.7821383203952011,
      "seed": 20261217,
      "selected_shared_regularization": 0.05,
      "selected_validation_log_rmse": 0.18159810119994624,
      "split_sizes": {
        "test": 305,
        "train": 1417,
        "validation": 303
      },
      "stimuli_skipped": 0,
      "stimuli_used": 2025,
      "training_states_observed": 59,
      "training_states_unobserved": 5
    },
    {
      "candidate_validation_log_rmse": [
        {
          "regularization": 2,
          "validation_log_rmse": 0.16173014433028204
        },
        {
          "regularization": 1,
          "validation_log_rmse": 0.1617664670108028
        },
        {
          "regularization": 0.5,
          "validation_log_rmse": 0.1618403670198487
        },
        {
          "regularization": 0.2,
          "validation_log_rmse": 0.16187253564021212
        },
        {
          "regularization": 0.05,
          "validation_log_rmse": 0.1618813718571954
        }
      ],
      "metrics": {
        "direction_shared_12_parameter": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.17232506317559595,
          "test_mean_absolute_relative_error": 0.12252295163988831,
          "test_median_absolute_relative_error": 0.08784430165816264,
          "validation_log_rmse": 0.16173014433028204
        },
        "edgewise_learned_384_parameter": {
          "selected_ridge_alpha": 0.0001,
          "test_log_rmse": 0.17258726649849165,
          "test_mean_absolute_relative_error": 0.12630632269530367,
          "test_median_absolute_relative_error": 0.09093846351185363,
          "validation_log_rmse": 0.16460641780218765
        },
        "ordinary_graph": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.17211018585454044,
          "test_mean_absolute_relative_error": 0.12220011717577302,
          "test_median_absolute_relative_error": 0.0862952900927608,
          "validation_log_rmse": 0.16121037997214638
        },
        "orthogonal_spherical_sheaf": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.17210777633843022,
          "test_mean_absolute_relative_error": 0.1222102008354071,
          "test_median_absolute_relative_error": 0.08633053314160408,
          "validation_log_rmse": 0.16119508645543015
        }
      },
      "operator": {
        "bochner_min_eigenvalue": -7.218392854555932e-15,
        "decomposition_reconstruction_error": 0,
        "direction_t_values": [
          [
            -0.00062808429376493,
            -0.0011611361917607255
          ],
          [
            -0.047720547547519254,
            -0.07850297909825565
          ],
          [
            -0.05820260110008196,
            -0.06431126679903393
          ],
          [
            -0.0009800934385748028,
            -0.0009183574347856882
          ],
          [
            -0.04574260620362297,
            -0.07481589156516039
          ],
          [
            -0.05391682229418948,
            -0.06335651655054453
          ]
        ],
        "edgewise_reference_filter_tau": 0.06405942290776392,
        "forman_frobenius_norm": 2.821092070950647,
        "forman_nonzero_vertex_blocks": 64,
        "gain_max": 1.0785029790982557,
        "gain_min": 0.9214970209017443,
        "laplacian_max_eigenvalue": 12.039824628404682,
        "laplacian_min_eigenvalue": -4.010680678517961e-15,
        "parameter_count": 12,
        "shared_filter_tau": 0.07475191938233847
      },
      "sector_49_training_mass_fraction": 0.7722371206774876,
      "seed": 20261218,
      "selected_shared_regularization": 2,
      "selected_validation_log_rmse": 0.16173014433028204,
      "split_sizes": {
        "test": 305,
        "train": 1417,
        "validation": 303
      },
      "stimuli_skipped": 0,
      "stimuli_used": 2025,
      "training_states_observed": 58,
      "training_states_unobserved": 6
    },
    {
      "candidate_validation_log_rmse": [
        {
          "regularization": 0.05,
          "validation_log_rmse": 0.1862647120702077
        },
        {
          "regularization": 0.5,
          "validation_log_rmse": 0.18628797149369522
        },
        {
          "regularization": 1,
          "validation_log_rmse": 0.1862901726125772
        },
        {
          "regularization": 0.2,
          "validation_log_rmse": 0.18629263747360753
        },
        {
          "regularization": 2,
          "validation_log_rmse": 0.1863023059627132
        }
      ],
      "metrics": {
        "direction_shared_12_parameter": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.1679026385158212,
          "test_mean_absolute_relative_error": 0.11883920066235289,
          "test_median_absolute_relative_error": 0.08380131382210587,
          "validation_log_rmse": 0.1862647120702077
        },
        "edgewise_learned_384_parameter": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.16879800851567978,
          "test_mean_absolute_relative_error": 0.11989216113550018,
          "test_median_absolute_relative_error": 0.0833532170711043,
          "validation_log_rmse": 0.18703069426189453
        },
        "ordinary_graph": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.16760688837678367,
          "test_mean_absolute_relative_error": 0.11828731114251036,
          "test_median_absolute_relative_error": 0.08342027691603567,
          "validation_log_rmse": 0.1862384968745282
        },
        "orthogonal_spherical_sheaf": {
          "selected_ridge_alpha": 0.01,
          "test_log_rmse": 0.16760703645059113,
          "test_mean_absolute_relative_error": 0.11829853071792863,
          "test_median_absolute_relative_error": 0.08341237156392523,
          "validation_log_rmse": 0.1862370636222407
        }
      },
      "operator": {
        "bochner_min_eigenvalue": 2.7478019859472624e-15,
        "decomposition_reconstruction_error": 0,
        "direction_t_values": [
          [
            -0.0059776127969402015,
            -0.008514140521948266
          ],
          [
            -0.19999999999999996,
            -0.19999999999999996
          ],
          [
            -0.19999999999999996,
            -0.19999999999999996
          ],
          [
            -0.003817114409967015,
            -0.008424070434288833
          ],
          [
            -0.19029608081260413,
            -0.19999999999999996
          ],
          [
            -0.19999999999999996,
            -0.19999999999999996
          ]
        ],
        "edgewise_reference_filter_tau": 0.06409631113577674,
        "forman_frobenius_norm": 9.685887486910868,
        "forman_nonzero_vertex_blocks": 64,
        "gain_max": 1.2,
        "gain_min": 0.8,
        "laplacian_max_eigenvalue": 12.320286911103025,
        "laplacian_min_eigenvalue": -4.155129279145699e-15,
        "parameter_count": 12,
        "shared_filter_tau": 0.07305024684034925
      },
      "sector_49_training_mass_fraction": 0.7762738179251941,
      "seed": 20261219,
      "selected_shared_regularization": 0.05,
      "selected_validation_log_rmse": 0.1862647120702077,
      "split_sizes": {
        "test": 305,
        "train": 1417,
        "validation": 303
      },
      "stimuli_skipped": 0,
      "stimuli_used": 2025,
      "training_states_observed": 58,
      "training_states_unobserved": 6
    }
  ],
  "protocol": {
    "bootstrap": "hierarchical paired bootstrap over seeds and held-out stimuli",
    "max_gain_deviation": 0.2,
    "noise_sigma_rad": 0.05,
    "observations_per_stimulus": 100,
    "readout": "same validation-selected ridge protocol as base D6 audit",
    "regularization_grid": [
      0.05,
      0.2,
      0.5,
      1,
      2
    ],
    "regularization_selection": "validation log-RMSE only",
    "restriction_fit": "training only",
    "seeds": [
      20261215,
      20261216,
      20261217,
      20261218,
      20261219
    ],
    "shared_parameterization": "six direction classes, two diagonal stalk coordinates per class; 12 total parameters",
    "split": "70/15/15 by stimulus, independently permuted for each seed",
    "stimuli_per_seed": 2025,
    "symmetric_gauge": "A_e=diag(1+t_k), B_e=diag(1-t_k)"
  },
  "q6": {
    "edges": 192,
    "partition": [
      1,
      7,
      7,
      49
    ],
    "vertices": 64
  },
  "scope": "D6 binocular synthetic observations -> Q6 local tangent features -> learned sheaf diffusion -> depth ridge readout",
  "selected_regularization_by_seed": [
    2,
    0.05,
    0.05,
    2,
    0.05
  ],
  "shared_minus_reference_relative_error": {
    "edgewise": {
      "bootstrap_replicates": 4000,
      "hierarchical_bootstrap_95_percentile_CI": [
        -0.003311737300654769,
        -0.0009783793097922957
      ],
      "mean_shared_minus_reference_relative_error": -0.0020144169076845323,
      "resampling": "seeds with replacement, then test stimuli within each sampled seed"
    },
    "graph": {
      "bootstrap_replicates": 4000,
      "hierarchical_bootstrap_95_percentile_CI": [
        0.00031878582241156233,
        0.0008015481617864923
      ],
      "mean_shared_minus_reference_relative_error": 0.0005479960455294097,
      "resampling": "seeds with replacement, then test stimuli within each sampled seed"
    },
    "spherical": {
      "bootstrap_replicates": 4000,
      "hierarchical_bootstrap_95_percentile_CI": [
        0.00030697474604598243,
        0.0008005878658216675
      ],
      "mean_shared_minus_reference_relative_error": 0.0005426718497149299,
      "resampling": "seeds with replacement, then test stimuli within each sampled seed"
    }
  },
  "status": "NUMERIC_FIVE_SEED_SYNTHETIC_BENCHMARK"
}

`````


## `audits/Q6_D6_LEARNED_BINOCULAR_SHEAF.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_D6_LEARNED_BINOCULAR_SHEAF.json · Blob SHA: `fb346e28e8dda1b4a0278d664450d9ce574ef4ea`

`````json
{
  "status": "NUMERIC_SYNTHETIC_TRAIN_ONLY_LEARNED_SHEAF_BENCHMARK",
  "scope": "D6 binocular disparity features -> learned Q6 edge restrictions -> depth readout",
  "protocol": {
    "stimuli_used": 2025,
    "stimuli_skipped_nontriangulable": 0,
    "split": "70/15/15 by stimulus; same deterministic split as base benchmark",
    "seed": 20261215,
    "restriction_fit": "training features only; one positive diagonal gain pair per edge and stalk coordinate",
    "calibration_objective": "min_t sum_train(((1+t)x_u-(1-t)x_v)^2) + 2 lambda_e t^2",
    "regularization": 0.05,
    "max_gain_deviation": 0.45,
    "learned_filter_tau": 0.06394025335796319,
    "readout": "same validation-selected ridge readout as baseline"
  },
  "q6": {
    "vertices": 64,
    "edges": 192,
    "partition": [
      1,
      7,
      7,
      49
    ],
    "training_states_observed": 58,
    "training_states_unobserved": 6,
    "sector_49_training_mass_fraction": 0.7841637261820749
  },
  "metrics": {
    "ordinary_graph_diffusion": {
      "selected_ridge_alpha": 0.01,
      "test_log_rmse": 0.17495153751087772,
      "test_mean_absolute_relative_error": 0.12139138850070738,
      "test_median_absolute_relative_error": 0.08190534861501411,
      "validation_log_rmse": 0.15760481583826988
    },
    "orthogonal_spherical_sheaf": {
      "selected_ridge_alpha": 0.01,
      "test_log_rmse": 0.17494771193870293,
      "test_mean_absolute_relative_error": 0.1213931289148615,
      "test_median_absolute_relative_error": 0.0819002768115544,
      "validation_log_rmse": 0.15760219671549272
    },
    "learned_nonorthogonal_sheaf": {
      "selected_ridge_alpha": 0.01,
      "test_log_rmse": 0.1766298652014527,
      "test_mean_absolute_relative_error": 0.12340622978744507,
      "test_median_absolute_relative_error": 0.08604360381737032,
      "validation_log_rmse": 0.15988399448362298
    }
  },
  "paired_comparisons": {
    "learned_vs_graph": {
      "mean_learned_minus_reference": 0.002014841286737703,
      "median_learned_minus_reference": 0.0006804557408347789,
      "bootstrap_95_percentile_CI_mean": [
        0.0009562440245650117,
        0.0031067374646705686
      ],
      "replicates": 2000,
      "interpretation": "LEARNED_HIGHER_ERROR_IN_THIS_SYNTHETIC_BENCHMARK"
    },
    "learned_vs_spherical": {
      "mean_learned_minus_reference": 0.0020131008725835777,
      "median_learned_minus_reference": 0.0006891830072009303,
      "bootstrap_95_percentile_CI_mean": [
        0.0009555435410845084,
        0.0031100906498174627
      ],
      "replicates": 2000,
      "interpretation": "LEARNED_HIGHER_ERROR_IN_THIS_SYNTHETIC_BENCHMARK"
    }
  },
  "learned_operator": {
    "laplacian_min_eigenvalue": 0.06062554809241239,
    "laplacian_max_eigenvalue": 14.075640191186592,
    "bochner_min_eigenvalue": -3.552713678800501e-15,
    "decomposition_reconstruction_error": 0,
    "forman_frobenius_norm": 40.1594671903704,
    "forman_nonzero_vertex_blocks": 64,
    "gain_min": 0.55,
    "gain_max": 1.45,
    "mean_absolute_edge_gain_asymmetry": 0.39397368894159007
  },
  "forman_localization_diagnostic": {
    "target": "held-out edge-consistency residual energy, attributed equally to incident vertices",
    "pearson_correlation_forman_norm_vs_heldout_residual": -0.5279321834221201,
    "spearman_correlation_forman_norm_vs_heldout_residual": -0.6887820512820512,
    "interpretation": "DESCRIPTIVE_ONLY; inverse association in this one synthetic split, not causal or physiological"
  },
  "epistemic_limits": {
    "human_validation": "NOT_PERFORMED",
    "physiological_claim": "NOT_MADE",
    "learned_restrictions": "synthetic calibration from training-only features; not learned from human eye-tracking or neural data",
    "forman_localization": "single-split descriptive correlation only",
    "sector_49_mechanism": "NOT_ESTABLISHED"
  }
}

`````


## `audits/Q6_D6_SHEAF_BENCHMARK.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_D6_SHEAF_BENCHMARK.json · Blob SHA: `b26c59a351d45e0135062ead45411da3beabfdb3`

`````json
{
  "status": "NUMERIC_SYNTHETIC_BENCHMARK",
  "scope": "D6 binocular angles -> Q6 states -> graph/sheaf diffusion",
  "protocol": {
    "stimuli_requested": 2025,
    "stimuli_used": 2025,
    "stimuli_skipped_nontriangulable": 0,
    "observations_per_stimulus": 100,
    "noise_sigma_rad": 0.05,
    "baseline_m": 0.065,
    "fixation_distance_m": 0.3,
    "seed": 20261215,
    "split": "70/15/15 by stimulus",
    "zone_edges_rad": [
      0.17213258,
      0.3258972,
      0.5186336
    ],
    "filter_tau": 0.08333333333333333,
    "features": "first-order occupancy-weighted local tangent disparity (2D)",
    "connection": "training-only state frames; spherical Levi-Civita transport",
    "readout": "ridge; alpha selected on validation set"
  },
  "q6": {
    "vertices": 64,
    "edges": 192,
    "partition": [
      1,
      7,
      7,
      49
    ],
    "training_states_observed": 58,
    "training_states_unobserved": 6,
    "sector_49_training_mass_fraction": 0.7841637261820749
  },
  "continuous_triangulation": {
    "test_median_absolute_relative_error": 0.10720391706159384,
    "test_mean_absolute_relative_error": 0.13721235384919017,
    "mean_valid_ray_fraction": 0.9751475409836066,
    "valid_stimulus_fraction": 1
  },
  "ordinary_graph_diffusion": {
    "selected_ridge_alpha": 0.01,
    "validation_log_rmse": 0.15760481583826988,
    "test_log_rmse": 0.17495153751087772,
    "test_median_absolute_relative_error": 0.08190534861501411,
    "test_mean_absolute_relative_error": 0.12139138850070738
  },
  "spherical_sheaf_diffusion": {
    "selected_ridge_alpha": 0.01,
    "validation_log_rmse": 0.15760219671549272,
    "test_log_rmse": 0.17494771193870293,
    "test_median_absolute_relative_error": 0.0819002768115544,
    "test_mean_absolute_relative_error": 0.1213931289148615
  },
  "paired_sheaf_minus_graph_relative_error": {
    "mean_difference": 0.00000174041415412468,
    "median_difference": 0.0000036390567142718933,
    "bootstrap_95_percentile_CI_mean": [
      -0.0000062366367874073215,
      0.000008983812512102059
    ],
    "bootstrap_replicates": 2000,
    "interpretation": "NO_DEMONSTRATED_SHEAF_ADVANTAGE"
  },
  "sheaf_without_49_sector": {
    "selected_ridge_alpha": 0.0001,
    "validation_log_rmse": 0.24588405259842225,
    "test_log_rmse": 0.2713100221045861,
    "test_median_absolute_relative_error": 0.14623463129155995,
    "test_mean_absolute_relative_error": 0.20035116565924568
  },
  "sheaf_connection": {
    "curvature_energy": 0.05088896161167552,
    "laplacian_min_eigenvalue": 0.00005252601707148578,
    "laplacian_max_eigenvalue": 11.999947473982928,
    "energy_identity": "L=delta*delta by construction"
  },
  "epistemic_limits": {
    "human_validation": "NOT_PERFORMED",
    "physiological_claim": "NOT_MADE",
    "deep_end_to_end_training": "NOT_IMPLEMENTED",
    "49_sector_mechanism": "NOT_ESTABLISHED"
  }
}

`````


## `audits/Q6_DEGREE_ONE_CUBICAL_WEITZENBOECK.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_DEGREE_ONE_CUBICAL_WEITZENBOECK.json · Blob SHA: `143207ac5acc02fea05c7a4cb3359af0bf492444`

`````json
{
  "cases": {
    "flat": {
      "bochner_min_eigenvalue": -1.4210854715202004e-14,
      "cube_face_incidence_count": 960,
      "d0_shape": [
        384,
        128
      ],
      "d1_shape": [
        480,
        384
      ],
      "d1d0_fro": 0.0,
      "d1d0_holonomy_match_fro": 0.0,
      "decomposition_error_fro": 0.0,
      "degree_one_laplacian_shape": [
        384,
        384
      ],
      "every_face_in_four_cubes": true,
      "face_cube_incidence_count": 960,
      "face_holonomy_defect_fro": 0.0,
      "forman_fro": 39.191835884530846,
      "forman_min_eigenvalue": 2.0,
      "incidence_balance": true,
      "interpretation": {
        "bochner_forman": "exact block-operator decomposition of the degree-one Laplacian",
        "cartan_identification": "NOT_ESTABLISHED",
        "covariant_bianchi_on_3_cells": "see cubical_bianchi audit; lattice identity only",
        "d1d0": "curvature/holonomy obstruction; zero iff this connection is flat on every square"
      },
      "laplacian_min_eigenvalue": 1.9999999999999898,
      "n_cubes": 160,
      "n_edges": 192,
      "n_faces": 240,
      "n_vertices": 64,
      "scope": "rank-two orthogonal edge connection on the Q6 cubical 2-skeleton",
      "status": "NUMERIC_COVARIANT_DEGREE_ONE_AUDIT"
    },
    "generic_curved": {
      "bochner_min_eigenvalue": 1.2039809948654856,
      "cube_face_incidence_count": 960,
      "d0_shape": [
        384,
        128
      ],
      "d1_shape": [
        480,
        384
      ],
      "d1d0_fro": 16.909960478653595,
      "d1d0_holonomy_match_fro": 0.0,
      "decomposition_error_fro": 0.0,
      "degree_one_laplacian_shape": [
        384,
        384
      ],
      "every_face_in_four_cubes": true,
      "face_cube_incidence_count": 960,
      "face_holonomy_defect_fro": 16.909960478653595,
      "forman_fro": 19.55257988585561,
      "forman_min_eigenvalue": -2.0404365167625578,
      "incidence_balance": true,
      "interpretation": {
        "bochner_forman": "exact block-operator decomposition of the degree-one Laplacian",
        "cartan_identification": "NOT_ESTABLISHED",
        "covariant_bianchi_on_3_cells": "see cubical_bianchi audit; lattice identity only",
        "d1d0": "curvature/holonomy obstruction; zero iff this connection is flat on every square"
      },
      "laplacian_min_eigenvalue": 1.5847625203072628,
      "n_cubes": 160,
      "n_edges": 192,
      "n_faces": 240,
      "n_vertices": 64,
      "scope": "rank-two orthogonal edge connection on the Q6 cubical 2-skeleton",
      "status": "NUMERIC_COVARIANT_DEGREE_ONE_AUDIT"
    }
  },
  "cubical_bianchi": {
    "cases": {
      "flat_so2": {
        "construction": "six adjacent-swap face loops of the coordinate permutohedron, each holonomy conjugated to the cube lower vertex by P^{-1} H P",
        "cubes_over_tolerance": 0,
        "identity_status": "lattice groupoid Bianchi identity; exact for any invertible edge links, verified numerically",
        "max_residual": 0.0,
        "mean_residual": 0.0,
        "n_cubes": 160,
        "not_identified_with": [
          "continuum Bianchi identity D_nabla F = 0",
          "Cartan torsion or curvature",
          "flatness of the connection"
        ],
        "stalk_dimension": 2,
        "tolerance": 1e-09,
        "worst_cube_axes": [
          0,
          1,
          2
        ],
        "worst_cube_base": 56
      },
      "generic_curved_so2": {
        "construction": "six adjacent-swap face loops of the coordinate permutohedron, each holonomy conjugated to the cube lower vertex by P^{-1} H P",
        "cubes_over_tolerance": 0,
        "identity_status": "lattice groupoid Bianchi identity; exact for any invertible edge links, verified numerically",
        "max_residual": 1.787596980229968e-15,
        "mean_residual": 5.229090778236472e-16,
        "n_cubes": 160,
        "not_identified_with": [
          "continuum Bianchi identity D_nabla F = 0",
          "Cartan torsion or curvature",
          "flatness of the connection"
        ],
        "stalk_dimension": 2,
        "tolerance": 1e-09,
        "worst_cube_axes": [
          0,
          1,
          5
        ],
        "worst_cube_base": 24
      },
      "generic_so3": {
        "construction": "six adjacent-swap face loops of the coordinate permutohedron, each holonomy conjugated to the cube lower vertex by P^{-1} H P",
        "cubes_over_tolerance": 0,
        "identity_status": "lattice groupoid Bianchi identity; exact for any invertible edge links, verified numerically",
        "max_residual": 3.3408176689739725e-15,
        "mean_residual": 2.0018788368220824e-15,
        "n_cubes": 160,
        "not_identified_with": [
          "continuum Bianchi identity D_nabla F = 0",
          "Cartan torsion or curvature",
          "flatness of the connection"
        ],
        "stalk_dimension": 3,
        "tolerance": 1e-09,
        "worst_cube_axes": [
          0,
          3,
          5
        ],
        "worst_cube_base": 0
      }
    },
    "status": "NUMERIC_LATTICE_BIANCHI_ALL_160_CUBES"
  },
  "status": "NUMERIC_AUDIT_WITH_EXACT_INCIDENCE_COUNTS"
}

`````


## `audits/Q6_DIRAC_INDEX.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_DIRAC_INDEX.json · Blob SHA: `c3277e50ade871f609cf3d070fb15b15e432af5d`

`````json
{
  "e1_chirality": {
    "cold": 0.0,
    "pure_gauge": 0.0,
    "hot": 0.0,
    "hot_sym": 0.0
  },
  "e3_J1_A1U": {
    "cold": {
      "commutator": 15.737282468149493,
      "relative": 0.11398663135684856
    },
    "pure_gauge": {
      "commutator": 90.08798535656553,
      "relative": 0.643960077554851
    },
    "hot": {
      "commutator": 105.43927651568222,
      "relative": 0.7270612321578996
    },
    "hot_sym": {
      "commutator": 100.48793361722561,
      "relative": 0.6996403066046917
    }
  },
  "e4_e5_dirac": {
    "cold": {
      "small_eigs": [
        1.054811085820274,
        1.0548110858202748,
        1.0548110858202748,
        1.054811085820275,
        1.0548110858202753,
        1.0548110858202753,
        1.0548110858202753,
        1.0548110858202755
      ],
      "chirality_weights_small": [
        1.682681771697503e-16,
        3.86843335142828e-16,
        6.42715047849407e-16,
        4.225135866176011e-16,
        2.5760643618255585e-16,
        6.483528991463317e-16,
        1.3444106938820255e-16,
        4.3042826247674526e-16
      ],
      "supertrace_t0.5": -1.7474702146535204e-15,
      "supertrace_t2.0": 1.0912651150240913e-16,
      "supertrace_t8.0": 6.346997606383427e-19
    },
    "pure_gauge": {
      "small_eigs": [
        1.2247448713915838,
        1.2247448713915852,
        1.2247448713915852,
        1.2247448713915852,
        1.2247448713915854,
        1.2247448713915856,
        1.2247448713915856,
        1.2247448713915856
      ],
      "chirality_weights_small": [
        3.157196726277789e-16,
        1.1345091532888318e-15,
        -4.198030811863873e-16,
        -5.0133508455729725e-16,
        6.418476861114186e-17,
        1.061650767297806e-15,
        8.153200337090993e-17,
        3.365363543395006e-16
      ],
      "supertrace_t0.5": 1.0994127470054104e-15,
      "supertrace_t2.0": 1.1587725100780062e-16,
      "supertrace_t8.0": 1.4300388844976234e-20
    },
    "hot": {
      "small_eigs": [
        0.022013529150718227,
        0.0220135291507186,
        0.02201352915071869,
        0.022013529150718754,
        0.022013529150718768,
        0.022013529150718796,
        0.022013529150718844,
        0.022013529150718896
      ],
      "chirality_weights_small": [
        -4.0245584642661925e-15,
        1.7014167852380524e-14,
        2.2239154962022667e-15,
        7.91033905045424e-16,
        -5.835609773185979e-15,
        -1.426636586643326e-14,
        -3.4555691641457997e-15,
        4.98212582300539e-15
      ],
      "supertrace_t0.5": -4.841175915226607e-15,
      "supertrace_t2.0": -2.053002638216695e-15,
      "supertrace_t8.0": 1.0570118028701717e-15
    },
    "hot_sym": {
      "small_eigs": [
        0.07029595516539455,
        0.07029595516539518,
        0.0702959551653952,
        0.07029595516539523,
        0.07029595516539534,
        0.07029595516539534,
        0.07029595516539537,
        0.07029595516539543
      ],
      "chirality_weights_small": [
        -3.382710778154774e-16,
        1.3877787807814457e-16,
        -2.732189474663471e-16,
        -2.1096405872222945e-15,
        1.9567680809018384e-15,
        2.2551405187698492e-15,
        -2.1076890233118206e-15,
        1.7555401576885288e-15
      ],
      "supertrace_t0.5": -1.834613699422837e-15,
      "supertrace_t2.0": -1.764380173634846e-18,
      "supertrace_t8.0": 2.7759891392722444e-15
    }
  },
  "e6_dt": {
    "cold": {
      "n_nonzero": 0,
      "histogram": {
        "0": 160
      }
    },
    "pure_gauge": {
      "n_nonzero": 0,
      "histogram": {
        "0": 160
      }
    },
    "hot": {
      "n_nonzero": 82,
      "histogram": {
        "-2": 2,
        "-1": 39,
        "0": 78,
        "1": 37,
        "2": 4
      }
    },
    "hot_sym": {
      "n_nonzero": 54,
      "histogram": {
        "-2": 1,
        "-1": 26,
        "0": 106,
        "1": 26,
        "2": 1
      }
    }
  }
}

`````


## `audits/Q6_DISCRETE_CARTAN_AUDIT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_DISCRETE_CARTAN_AUDIT.json · Blob SHA: `40a6bd036826abfaf42051c84c787e831212d879`

`````json
{
  "status": "FINITE_SPATIAL_DISCRETE_CARTAN_CANDIDATE_GAUGE_COVARIANCE_AUDITED",
  "origin": {
    "carrier": "64 six-bit I Ching hexagrams",
    "adjacency": "single-line flip / Hamming distance one",
    "vertices": 64,
    "edges": 192,
    "degree": 6,
    "square_faces": 240,
    "seed_sha256": "6a158cb30a671a5c994d8ab223e9283b57ac703808041d46e67f286126e419cf",
    "edge_sha256": "da7854ca655577b629dc508208918326fde1d50563485f953ea0fdc1b2fb78e8"
  },
  "discrete_geometry": {
    "coframe": "theta_(g->h) = E_g (X_h-X_g), source orthonormal frame",
    "connection": "U_(g->h) = shortest SO(3) radial rotation",
    "face_torsion": "developed boundary closure defect sum_i P_i^{-1} theta_i",
    "face_curvature": "ordered face holonomy U_3 U_2 U_1 U_0",
    "link_orthogonality_max": 2.0890611678812595e-15,
    "link_determinant_residual_max": 1.4432899320127035e-15,
    "torsion_norm": {
      "mean": 1.8525813160054148,
      "rms": 2.364804814473499,
      "max": 5.957710833788747,
      "p95": 5.095047299270552
    },
    "curvature_angle_radians": {
      "mean": 0.6692474408678497,
      "rms": 1.0062929279515107,
      "max": 3.020912654710447,
      "p95": 2.1407209800090423
    },
    "faces_with_both_nonzero": 236
  },
  "gauge_covariance": {
    "deterministic_seed": 20261127,
    "torsion_covariance_max": 5.760335218184685e-15,
    "curvature_conjugation_max": 2.1652469311575958e-15
  },
  "epistemic_limits": [
    "finite spatial SO(3) construction only",
    "no Lorentzian Spin(1,3) or physical time leg",
    "no teleparallel flat representative",
    "no discrete non-Abelian cube Bianchi audit",
    "no common variational action",
    "no continuum Cartan or Mosco convergence theorem"
  ],
  "ci": {
    "workflow": "Q6 face-cochain Green-Kubo audit",
    "run_number": 43,
    "run_id": 46059768375,
    "conclusion": "success",
    "url": "https://github.com/fabianleonaressi95/theorem/actions/runs/46059768375"
  }
}

`````


## `audits/Q6_FULL_CUBICAL_HODGE_AUDIT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_FULL_CUBICAL_HODGE_AUDIT.json · Blob SHA: `7ab147d8f10ae3897307d6b9736d00d246519c55`

`````json
{
  "model": "standard cubical 6-cube",
  "convention": "D_k: C^k -> C^(k+1); rows=(k+1)-cells, columns=k-cells",
  "cell_dimensions": [
    64,
    192,
    240,
    160,
    60,
    12,
    1
  ],
  "coboundary_shapes": {
    "0": [
      192,
      64
    ],
    "1": [
      240,
      192
    ],
    "2": [
      160,
      240
    ],
    "3": [
      60,
      160
    ],
    "4": [
      12,
      60
    ],
    "5": [
      1,
      12
    ]
  },
  "coboundary_ranks": {
    "1": 63,
    "2": 129,
    "3": 111,
    "4": 49,
    "5": 11,
    "6": 1
  },
  "D_squared_zero": {
    "D2D1": true,
    "D3D2": true,
    "D4D3": true,
    "D5D4": true,
    "D6D5": true
  },
  "betti_numbers": [
    1,
    0,
    0,
    0,
    0,
    0,
    0
  ],
  "hodge_decomposition": {
    "1": {
      "spectrum": {
        "2": 6,
        "4": 30,
        "6": 60,
        "8": 60,
        "10": 30,
        "12": 6
      },
      "exact_dimension": 63,
      "coexact_dimension": 129,
      "harmonic_dimension": 0
    },
    "2": {
      "spectrum": {
        "4": 15,
        "6": 60,
        "8": 90,
        "10": 60,
        "12": 15
      },
      "exact_dimension": 129,
      "coexact_dimension": 111,
      "harmonic_dimension": 0
    },
    "3": {
      "spectrum": {
        "6": 20,
        "8": 60,
        "10": 60,
        "12": 20
      },
      "exact_dimension": 111,
      "coexact_dimension": 49,
      "harmonic_dimension": 0
    },
    "4": {
      "spectrum": {
        "8": 15,
        "10": 30,
        "12": 15
      },
      "exact_dimension": 49,
      "coexact_dimension": 11,
      "harmonic_dimension": 0
    },
    "5": {
      "spectrum": {
        "10": 6,
        "12": 6
      },
      "exact_dimension": 11,
      "coexact_dimension": 1,
      "harmonic_dimension": 0
    }
  },
  "metric": "unit weights; cubical cells orthonormal",
  "status": {
    "incidence_and_ranks": "EXACT",
    "unit_weight_hodge_spectra": "EXACT (product formula)",
    "PSU_geometric_identification": "OPEN",
    "Lorentzian_or_physical_Hodge_star": "OPEN",
    "gauge_covariant_C2_C3_extension": "OPEN",
    "PSU_AntiTwin_throat_matching": "OPEN"
  }
}

`````


## `audits/Q6_HODGE_DIRAC.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_HODGE_DIRAC.json · Blob SHA: `f67d8e481d63b75981e101950d8403ba335968a6`

`````json
{
  "hot": {
    "A_Mselfadj": 5.5460184095895265e-17,
    "comm_JD": 1.3927025723184423,
    "anti_JD": 1.4354022241370503,
    "intertwine_conj": 1.4091413578807346
  },
  "hot_sym": {
    "A_Mselfadj": 5.858825218223747e-17,
    "comm_JD": 1.4692386216277644,
    "anti_JD": 1.3569590534416804,
    "intertwine_conj": 1.4692386216277644
  },
  "cold": {
    "A_Mselfadj": 5.546668197108337e-17,
    "comm_JD": 0.15111903374164184,
    "anti_JD": 1.9942825872079886,
    "intertwine_conj": 0.14139597567931814
  },
  "B_gauge_cov": 2.4652202419521425e-16
}

`````


## `audits/Q6_KERNEL_MIXED.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_KERNEL_MIXED.json · Blob SHA: `06060ac11b7b1de7d36be256f70714ccfa236f93`

`````json
{
  "group_order": 4608,
  "ker_d3_dim": 49,
  "V11_dim": 49,
  "sample_invariance_errs": [
    1.0477729794899915e-15,
    1.0477729794899915e-15
  ],
  "dim_Hom_G(V11, ker_d3)": {
    "trivial": -1.6190752442450199e-16,
    "det6": -1.2335811384723961e-17,
    "perm6_sign": 1.0,
    "swap_parity": -1.249000902703301e-16,
    "det6_x_swap": 1.0
  },
  "isomorphic_as_G_reps": false,
  "isomorphic_up_to_twist": {
    "det6": false,
    "perm6_sign": true,
    "swap_parity": false,
    "det6_x_swap": true
  },
  "note": "Hom-dim 1 => unique intertwiner up to scale; 0 => different representations; >1 => multiplicity."
}
`````


## `audits/Q6_KT_GRADED_CLIFFORD_FANO_AUDIT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_KT_GRADED_CLIFFORD_FANO_AUDIT.json · Blob SHA: `ee58d466a75584879a82a8f2e10d0309a3b6ccd5`

`````json
{
  "audit": "Q6_KT_GRADED_CLIFFORD_FANO_AUDIT",
  "status": "EXACT_CERTIFICATE (Q6 K_T) / NUMERIC (B7 Cartan comparison)",
  "graded_sectors": {
    "sector_0_3_6": {
      "dim": 22,
      "rank": 4,
      "nullity": 18,
      "trace_squared": 8.0,
      "spectrum": {
        "-1.414214": 2,
        "0.0": 18,
        "1.414214": 2
      }
    },
    "sector_1_4": {
      "dim": 21,
      "rank": 12,
      "nullity": 9,
      "trace_squared": 12.0,
      "spectrum": {
        "-1.0": 6,
        "0.0": 9,
        "1.0": 6
      }
    },
    "sector_2_5": {
      "dim": 21,
      "rank": 12,
      "nullity": 9,
      "trace_squared": 12.0,
      "spectrum": {
        "-1.0": 6,
        "0.0": 9,
        "1.0": 6
      }
    }
  },
  "algebraic_identities": {
    "eps_H_squared_frobenius": 0.0,
    "H_tau_wedge_H_tau_zero": true,
    "KT_squared_on_Lambda0_and_Lambda6": [
      2.0,
      2.0
    ],
    "minimal_polynomial": "K_T * (K_T^2 - I) * (K_T^2 - 2*I) = 0",
    "minimal_polynomial_error": 0.0
  },
  "fano_bigraded_ker_theorem": {
    "ker_K_T_exact_dim": 36,
    "ker_K_T_characterization": "Lambda^{1,2}(V_L) tensor Lambda^{1,2}(V_R), dim = 6 x 6 = 36",
    "active_complement_dim": 28,
    "active_complement_characterization": "(p in {0,3} or q in {0,3}), dim = 64 - 36 = 28",
    "active_block_spectrum": {
      "dim": 28,
      "rank": 28,
      "nullity": 0,
      "trace_squared": 32.0,
      "spectrum": {
        "-1.414214": 2,
        "-1.0": 12,
        "1.0": 12,
        "1.414214": 2
      }
    }
  },
  "b7_clifford_analogue": {
    "space": "Lambda*(R^2), dim = 4 per face",
    "clifford_identity": "K(T_t)^2 = ||T_t||^2 * I_4 on Lambda^0 + Lambda^1 + Lambda^2? Wait: on R^2, eps(v)+eps(v)^* squares to ||v||^2 I_4",
    "bgtd_lc_mean_face_norm": 0.17922309573719145
  }
}
`````


## `audits/Q6_KT_STABILITY_PERTURBATIONS_AUDIT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_KT_STABILITY_PERTURBATIONS_AUDIT.json · Blob SHA: `fc1e429d7b8159186eb6134447cefb44409f1bb3`

`````json
{
  "audit": "Q6_KT_STABILITY_PERTURBATIONS_AUDIT",
  "tau_scaling": {
    "tau=-2.0": {
      "dim": 64,
      "rank": 28,
      "nullity": 36,
      "trace_squared": 128.0,
      "spectrum": {
        "-2.828427": 2,
        "-2.0": 12,
        "-0.0": 36,
        "2.0": 12,
        "2.828427": 2
      },
      "S_anticomm_err": 0.0
    },
    "tau=-1.0": {
      "dim": 64,
      "rank": 28,
      "nullity": 36,
      "trace_squared": 32.0,
      "spectrum": {
        "-1.414214": 2,
        "-1.0": 12,
        "-0.0": 36,
        "1.0": 12,
        "1.414214": 2
      },
      "S_anticomm_err": 0.0
    },
    "tau=0.0": {
      "dim": 64,
      "rank": 0,
      "nullity": 64,
      "trace_squared": 0.0,
      "spectrum": {
        "0.0": 64
      },
      "S_anticomm_err": 0.0
    },
    "tau=0.5": {
      "dim": 64,
      "rank": 28,
      "nullity": 36,
      "trace_squared": 8.0,
      "spectrum": {
        "-0.707107": 2,
        "-0.5": 12,
        "0.0": 36,
        "0.5": 12,
        "0.707107": 2
      },
      "S_anticomm_err": 0.0
    },
    "tau=1.0": {
      "dim": 64,
      "rank": 28,
      "nullity": 36,
      "trace_squared": 32.0,
      "spectrum": {
        "-1.414214": 2,
        "-1.0": 12,
        "0.0": 36,
        "1.0": 12,
        "1.414214": 2
      },
      "S_anticomm_err": 0.0
    },
    "tau=3.0": {
      "dim": 64,
      "rank": 28,
      "nullity": 36,
      "trace_squared": 288.0,
      "spectrum": {
        "-4.242641": 2,
        "-3.0": 12,
        "0.0": 36,
        "3.0": 12,
        "4.242641": 2
      },
      "S_anticomm_err": 0.0
    }
  },
  "perturbations": {
    "base_H_tau_(1,-1)": {
      "dim": 64,
      "rank": 28,
      "nullity": 36,
      "trace_squared": 32.0,
      "spectrum": {
        "-1.414214": 2,
        "-1.0": 12,
        "0.0": 36,
        "1.0": 12,
        "1.414214": 2
      },
      "S_anticomm_err": 0.0,
      "min_poly_K_K2_1_K2_2_err": 0.0
    },
    "typeI_asymmetric_(1,-2)": {
      "dim": 64,
      "rank": 28,
      "nullity": 36,
      "trace_squared": 80.0,
      "spectrum": {
        "-2.236068": 2,
        "-2.0": 6,
        "-1.0": 6,
        "0.0": 36,
        "1.0": 6,
        "2.0": 6,
        "2.236068": 2
      },
      "S_anticomm_err": 5.656854249492381,
      "min_poly_K_K2_1_K2_2_err": 67.88225099390856
    },
    "typeI_symmetric_(1,+1)": {
      "dim": 64,
      "rank": 28,
      "nullity": 36,
      "trace_squared": 32.0,
      "spectrum": {
        "-1.414214": 2,
        "-1.0": 12,
        "0.0": 36,
        "1.0": 12,
        "1.414214": 2
      },
      "S_anticomm_err": 11.313708498984761,
      "min_poly_K_K2_1_K2_2_err": 0.0
    },
    "typeI_degenerate_(1,0)": {
      "dim": 64,
      "rank": 16,
      "nullity": 48,
      "trace_squared": 16.0,
      "spectrum": {
        "-1.0": 8,
        "0.0": 48,
        "1.0": 8
      },
      "S_anticomm_err": 5.656854249492381,
      "min_poly_K_K2_1_K2_2_err": 0.0
    },
    "typeII_mixed_single_0.25_e013": {
      "dim": 64,
      "rank": 28,
      "nullity": 36,
      "trace_squared": 33.0,
      "spectrum": {
        "-1.436141": 2,
        "-1.132782": 2,
        "-1.030776": 4,
        "-1.0": 4,
        "-0.882782": 2,
        "0.0": 36,
        "0.882782": 2,
        "1.0": 4,
        "1.030776": 4,
        "1.132782": 2,
        "1.436141": 2
      },
      "S_anticomm_err": 1.4142135623730951,
      "min_poly_K_K2_1_K2_2_err": 0.7094442594218114
    },
    "typeII_mixed_exch_odd_0.25_(e013-e034)": {
      "dim": 64,
      "rank": 28,
      "nullity": 36,
      "trace_squared": 34.0,
      "spectrum": {
        "-1.457738": 2,
        "-1.148997": 4,
        "-1.06066": 2,
        "-1.0": 2,
        "-0.89711": 4,
        "0.0": 36,
        "0.89711": 4,
        "1.0": 2,
        "1.06066": 2,
        "1.148997": 4,
        "1.457738": 2
      },
      "S_anticomm_err": 0.0,
      "min_poly_K_K2_1_K2_2_err": 1.0357383386985344
    }
  },
  "o6_symmetry_actions": {
    "SO3_x_SO3_action_on_H": {
      "012": 1.0,
      "345": -1.0
    },
    "O3minus_x_O3minus_action_on_H": {
      "012": -1.0,
      "345": 1.0
    },
    "S_comp_O3minus_x_O3minus_action_on_H": {
      "012": 1.0,
      "345": -1.0
    }
  },
  "b7_2d_clifford_comparison": {
    "dim": 4,
    "rank": 4,
    "K2_equals_norm2_I4_err": 1.6930901125533637e-18,
    "norm2": 0.0306
  }
}
`````


## `audits/Q6_POSITIVITY.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_POSITIVITY.json · Blob SHA: `013e66af65e05ba8c0bcf2714bebd57ee8748e3c`

`````json
{
  "n_vertices": 64,
  "n_edges": 192,
  "edge_length": 1.0,
  "degree": {
    "min": 6,
    "max": 6,
    "uniform": true
  },
  "laplacian_spectrum": {
    "min": 8.36136715420821e-16,
    "lambda2_gap": 1.999999999999994,
    "max": 12.000000000000002,
    "distinct": [
      0.0,
      2.0,
      4.0,
      6.0,
      8.0,
      10.0,
      12.0
    ]
  },
  "dirichlet_form": {
    "definition": "E(f)=sum_edges (f_u-f_v)^2 = f^T L f",
    "psd": true,
    "poincare_constant": 1.999999999999994,
    "kernel_dim": 1
  },
  "sector_dirichlet": {
    "00": {
      "dim": 1,
      "min_eig": -7.320533068622124e-16,
      "max_eig": -7.320533068622124e-16,
      "psd": true
    },
    "10": {
      "dim": 7,
      "min_eig": 1.9999999999999991,
      "max_eig": 6.0,
      "psd": true
    },
    "01": {
      "dim": 7,
      "min_eig": 1.9999999999999984,
      "max_eig": 6.0,
      "psd": true
    },
    "11": {
      "dim": 49,
      "min_eig": 3.999999999999996,
      "max_eig": 12.000000000000007,
      "psd": true
    }
  },
  "diameter": 6,
  "ollivier_ricci": {
    "edges": 192,
    "min": 0.2857142857142858,
    "max": 0.2857142857142858,
    "mean": 0.28571428571428575,
    "all_positive": true,
    "nan_count": 0
  },
  "bonnet_myers": {
    "bound_if_kappa_min_pos": 6.999999999999997,
    "actual_diameter": 6,
    "consistent": true
  }
}
`````


## `audits/Q6_QUADRATIC_TORSION_KT_AUDIT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_QUADRATIC_TORSION_KT_AUDIT.json · Blob SHA: `d48800a1cbb9373fc0cf0c0860d1ff9ccb2a8780`

`````json
{
  "audit": "Q6_QUADRATIC_TORSION_KT_AUDIT",
  "status": "EXACT_CERTIFICATE (Q6 cycle, torsion, K_T) / NUMERIC (B7 Cartan comparison)",
  "q6_cycle_and_quadratic_torsion": {
    "cycle_z": {
      "d2_z_zero": true,
      "Sz_equals_minus_z": true,
      "supp_z_size": 12,
      "supp_z_inter_C_supp_z_size": 0
    },
    "quadratic_observables": {
      "E_T_global_Q6": 96,
      "E_T_z": 12,
      "O6_gauge_invariance_error": 1.7763568394002505e-15,
      "G_T_z_S_even": true,
      "M_T_z_S_odd": true,
      "G_T_z_trace": 12,
      "M_T_z_trace": 0,
      "G_T_z_eigenvalues": [
        2.0,
        2.0,
        2.0,
        2.0,
        2.0,
        2.0
      ],
      "M_T_z_eigenvalues": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    }
  },
  "kt_exterior_operator": {
    "symmetric": true,
    "S_anticommutation_error": 0.0,
    "rank_K_T": 28,
    "trace_K_T_squared": 32.0,
    "spectrum_multiplicities": {
      "-1.414214": 2,
      "-1.0": 12,
      "0.0": 36,
      "1.0": 12,
      "1.414214": 2
    }
  },
  "b7_quadratic_comparison": {
    "pure_hinge_eta": {
      "E_T_B7_total": 0.0
    },
    "bgtd_levi_civita": {
      "E_T_B7_total": 0.449693
    },
    "bgtd_plus_apex_antisym": {
      "E_T_B7_total": 2.176617
    }
  }
}
`````


## `audits/Q6_RETINAL_SPECTRAL_AUDIT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_RETINAL_SPECTRAL_AUDIT.json · Blob SHA: `ef40da7cd7a07f8577e4f493b9f5c5514f998e77`

`````json
{
  "metadata": {
    "classification": "NUMERIC synthetic audit + EXACT algebraic parity",
    "angular_samples": 2048,
    "radial_samples": 96,
    "maximum_angular_order_reported": 12,
    "controlled_interocular_shift_rad": 0.037,
    "synthetic_modes": [
      1,
      2,
      3,
      4,
      5,
      8
    ],
    "retinal_inversion_convention": "I_ret(r,theta)=I_obj(r,theta+pi)",
    "warning": "not physiological; no retinal sampling, measured data, or neural processing"
  },
  "retinal_inversion": {
    "left_max_coefficient_error": 0,
    "right_max_coefficient_error": 0,
    "law": "c_ret,m(r)=(-1)^m c_obj,m(r)",
    "passed": true
  },
  "binocular_cross_spectrum": {
    "both_eyes_inverted_max_error": 0,
    "one_eye_only_inverted_max_error_vs_parity_law": 0,
    "both_eye_inversion_invariant": true,
    "one_eye_only_parity_law_passed": true,
    "interpretation": "common inversion cancels in S_LR; one-channel inversion multiplies it by (-1)^m"
  },
  "controlled_phase": {
    "expected_relation": "arg(S_LR,m)=m*DELTA modulo 2pi",
    "modes": [
      {
        "m": 1,
        "observed_phase_rad": 0.037,
        "expected_phase_rad": 0.037,
        "wrapped_error_rad": -6.94e-18
      },
      {
        "m": 2,
        "observed_phase_rad": 0.074,
        "expected_phase_rad": 0.074,
        "wrapped_error_rad": -2.08e-16
      },
      {
        "m": 3,
        "observed_phase_rad": 0.111,
        "expected_phase_rad": 0.111,
        "wrapped_error_rad": -2.36e-16
      },
      {
        "m": 4,
        "observed_phase_rad": 0.148,
        "expected_phase_rad": 0.148,
        "wrapped_error_rad": -3.61e-16
      },
      {
        "m": 5,
        "observed_phase_rad": 0.185,
        "expected_phase_rad": 0.185,
        "wrapped_error_rad": -5.83e-16
      },
      {
        "m": 8,
        "observed_phase_rad": 0.296,
        "expected_phase_rad": 0.296,
        "wrapped_error_rad": -6.66e-16
      }
    ],
    "max_abs_wrapped_error_rad": 6.66e-16
  },
  "zernike_parity": {
    "modes_tested": 28,
    "max_abs_error": 7.93246387593538e-15,
    "all_within_tolerance": true
  },
  "verdict": {
    "ideal_inversion_parity": "EXACT identity; NUMERIC implementation check",
    "common_binocular_inversion": "EXACT cancellation with matched coordinates",
    "single_channel_inversion": "EXACT (-1)^m factor",
    "controlled_phase_recovery": "NUMERIC synthetic check",
    "physiological_calibration": "OPEN",
    "Fibonacci_or_Zeckendorf_spectral_preference": "OPEN; not assumed"
  }
}

`````


## `audits/Q6_SYMMETRY_REP.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_SYMMETRY_REP.json · Blob SHA: `52062380c76d2e354dcee371e42b8ec8828a7d73`

`````json
{
  "B3_candidates_preserved": 48,
  "exact_isometry_group_order": 48,
  "extra_isometries_beyond_B3": 0,
  "missing_B3_elements": 0,
  "group_equals_B3_order48": true,
  "orbits": [
    {
      "size": 8,
      "shells": [
        0
      ]
    },
    {
      "size": 24,
      "shells": [
        1,
        2,
        3
      ]
    },
    {
      "size": 24,
      "shells": [
        4,
        5,
        6
      ]
    },
    {
      "size": 8,
      "shells": [
        7
      ]
    }
  ],
  "num_orbits": 4,
  "anova": {
    "V10_rep_only": {
      "own_sectors": [
        0,
        1
      ],
      "elements_adding_foreign_sector": 0,
      "invariant": true
    },
    "V01_sign_only": {
      "own_sectors": [
        0,
        2
      ],
      "elements_adding_foreign_sector": 0,
      "invariant": true
    },
    "V11_mixed": {
      "own_sectors": [
        3
      ],
      "elements_adding_foreign_sector": 0,
      "invariant": true
    },
    "V10b_rep_only": {
      "own_sectors": [
        0,
        1
      ],
      "elements_adding_foreign_sector": 0,
      "invariant": true
    }
  },
  "class_sizes": {
    "cls0_eps1": 1,
    "cls2_eps-1": 3,
    "cls2_eps1": 3,
    "cls0_eps-1": 1,
    "cls1_eps-1": 6,
    "cls4_eps1": 6,
    "cls1_eps1": 6,
    "cls4_eps-1": 6,
    "cls3_eps1": 8,
    "cls3_eps-1": 8
  },
  "perm_character_by_class": {
    "cls0_eps1": 64.0,
    "cls2_eps-1": 0.0,
    "cls2_eps1": 0.0,
    "cls0_eps-1": 0.0,
    "cls1_eps-1": 16.0,
    "cls4_eps1": 0.0,
    "cls1_eps1": 0.0,
    "cls4_eps-1": 0.0,
    "cls3_eps1": 4.0,
    "cls3_eps-1": 0.0
  },
  "irrep_decomposition": {
    "1x+": 4.0,
    "1'x-": 4.0,
    "2x+": 2.0,
    "2x-": 2.0,
    "3x+": 6.0,
    "3x-": 2.0,
    "3'x+": 2.0,
    "3'x-": 6.0
  },
  "decomp_dim_check": 64.0,
  "note_49": "B3=S4xZ2 has NO 7-dim irrep (dims 1,1,2,3,3 x +/-): the 1+7+7+49 sectors cannot be isotypic components of the isometry group"
}
`````


## `audits/Q6_T201_VERIFICATION.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_T201_VERIFICATION.json · Blob SHA: `4d2fa9023456c908149e0530f1f617c51f5545f3`

`````json
{
  "group_order": 4608,
  "G0_order": 2304,
  "sign_character_homomorphism_violations": 0,
  "sign_character_is_homomorphism": true,
  "intertwiner": {
    "rank": 6,
    "ker_residual": 2.680147770384167e-16,
    "nonzero_sv": [
      0.14564513880294386,
      0.14564513880294366,
      0.14564513880294358,
      0.14564513880294358,
      0.14564513880294355,
      0.1456451388029434
    ]
  },
  "V11_isotypic_G0": {
    "1x- (x) 1'x-": -0.0,
    "1x- (x) 2x-": -0.0,
    "1x- (x) 3x+": -0.0,
    "1x- (x) 3'x+": -0.0,
    "1x- (x) 3'x-": -0.0,
    "1'x- (x) 1x-": 0.0,
    "1'x- (x) 1'x-": 1.0,
    "1'x- (x) 3x+": 1.0,
    "1'x- (x) 3'x-": 1.0,
    "2x- (x) 1x-": -0.0,
    "2x- (x) 2x-": -0.0,
    "2x- (x) 3'x+": 0.0,
    "3x+ (x) 1x-": -0.0,
    "3x+ (x) 1'x-": 1.0,
    "3x+ (x) 3x+": 1.0,
    "3x+ (x) 3'x-": 1.0,
    "3'x+ (x) 1x-": -0.0,
    "3'x+ (x) 2x-": 0.0,
    "3'x+ (x) 3'x+": 0.0,
    "3'x- (x) 1x-": -0.0,
    "3'x- (x) 1'x-": 1.0,
    "3'x- (x) 3x+": 1.0,
    "3'x- (x) 3'x-": 1.0
  },
  "ker_isotypic_G0": {
    "1x- (x) 1'x-": 1.0,
    "1x- (x) 2x-": 1.0,
    "1x- (x) 3x+": 1.0,
    "1x- (x) 3'x+": 1.0,
    "1x- (x) 3'x-": 1.0,
    "1'x- (x) 1x-": 1.0,
    "1'x- (x) 1'x-": -0.0,
    "1'x- (x) 3x+": -0.0,
    "1'x- (x) 3'x-": -0.0,
    "2x- (x) 1x-": 1.0,
    "2x- (x) 2x-": 1.0,
    "2x- (x) 3'x+": 1.0,
    "3x+ (x) 1x-": 1.0,
    "3x+ (x) 1'x-": -0.0,
    "3x+ (x) 3x+": -0.0,
    "3x+ (x) 3'x-": 0.0,
    "3'x+ (x) 1x-": 1.0,
    "3'x+ (x) 2x-": 1.0,
    "3'x+ (x) 3'x+": 1.0,
    "3'x- (x) 1x-": 1.0,
    "3'x- (x) 1'x-": -0.0,
    "3'x- (x) 3x+": -0.0,
    "3'x- (x) 3'x-": 0.0
  },
  "chi_arrays_saved": "audits/Q6_T201_characters.npz"
}
`````


## `audits/Q6_TWO_CIRCLE_INDEPENDENT_INPUT_AUDIT.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_TWO_CIRCLE_INDEPENDENT_INPUT_AUDIT.json · Blob SHA: `b96ec28254bfd37d10a0e7b1e121467a42e4dc0f`

`````json
{
  "schema": "Q6_TWO_CIRCLE_INDEPENDENT_INPUT_AUDIT_v1",
  "geometry": {
    "left": "C_L(theta_L)=(cos(theta_L), sin(theta_L))",
    "right": "C_R(theta_R)=(cos(theta_R), sin(theta_R))",
    "domain": "S1 x S1 (product torus)",
    "independent_parameters": [
      "theta_L",
      "theta_R"
    ],
    "sector_partition": "8 half-open arcs per circle",
    "sector_label": "3-bit binary expansion of k in {0,...,7}"
  },
  "exact_counts": {
    "left_labels": 8,
    "right_labels": 8,
    "product_cells": 64,
    "distinct_Q6_states": 64,
    "status": "EXACT_CONSTRUCTION"
  },
  "limitations": [
    "The eight-sector code is an explicit abstract encoding, not a derived neural code.",
    "No identification of these circles with the original Vesica/Vieth-Muller geometry is proved.",
    "No physiological independence of the two channels is established.",
    "This does not change the C1 common-input grid result (12 of 64 observed pairs)."
  ],
  "epistemic_status": {
    "abstract_product_circle_partition": "EXACT_CONSTRUCTION",
    "physical_optical_realization": "OPEN",
    "physiological_independence": "OPEN",
    "common_input_vesica_surjectivity": "OPEN"
  }
}

`````


## `audits/T007_Q6_REAL_MATRIX_CERTIFICATE.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/T007_Q6_REAL_MATRIX_CERTIFICATE.json · Blob SHA: `b1a08ded2a95043daa17f7923e3cbaa567f5fe00`

`````json
{
  "audit": "T006_T007_Q6_REAL_MATRIX_EXACT_AUDIT",
  "status": "EXACT_CERTIFICATE",
  "base_field": "Q (integer input matrices; exact rational nullspace/rank)",
  "q6": {
    "vertices": 64,
    "edges": 192,
    "square_faces": 240,
    "D1_shape": [
      240,
      192
    ],
    "rank_D0": 63,
    "rank_D1": 129,
    "D1_D0_zero_exact": true,
    "D0_cochain_shape": [
      192,
      64
    ],
    "D0_boundary_shape": [
      64,
      192
    ],
    "boundary_annihilates_cycle_basis_exact": true
  },
  "cycle_lattice": {
    "basis_shape": [
      129,
      192
    ],
    "rank": 129,
    "integer_gauss_law_exact": true,
    "fundamental_chord_block_identity": true,
    "rank_Z1": 129,
    "basis_sha256": "756aeb270c45f8c24932fe8b056b11ecde4b03a3d3d3579495fb11eb875d44a0",
    "Z1_saturated_in_Z192": true
  },
  "d5_mode_map": {
    "operator": "D1^T D1",
    "eigenvalue": 12,
    "eigenspace_dimension_exact": 5,
    "eigen_equation_exact": true,
    "contained_in_cycle_space_exact": true,
    "cycle_to_mode_matrix_shape": [
      129,
      5
    ],
    "cycle_to_mode_rank_Q": 5,
    "integer_kernel_rank": 124,
    "integer_kernel_witnesses_annihilated_exact": true,
    "kernel_saturated": true,
    "quotient_rank": 5,
    "quotient_torsion_free": true,
    "mode_map_sha256": "9173b9624074541976cb7fe3761de7e2196e62b6d0105b5c0d5bded20af486b0",
    "interpretation": "Z^129/K_Z embeds as a rank-five subgroup of Q^5; the annihilator quotient H_L/G is therefore a connected 5-torus.",
    "L_saturated_in_Z192": true
  },
  "scope": {
    "certified": [
      "exact Q6 real/integer incidence matrices and ranks",
      "exact 12-eigenspace dimension five over Q",
      "exact cycle-to-mode rank five",
      "exact rational kernel dimension 124",
      "full integral fundamental cycle basis",
      "saturation and torsion-freeness by kernel argument"
    ],
    "not_certified": [
      "numerical evaluation of the complete rank-124 Wilson fibre sum",
      "a Wilson-to-Hua/Bergman density limit",
      "a physical 3+1-dimensional reduction"
    ]
  },
  "provenance": {
    "reconstructed_from_main_sources": [
      "src/rgs_q6_equivariant_cochains.py",
      "src/rgs_q6_u1_character_electric_flux.py",
      "src/rgs_q6_d5_integer_fiber_quotient.py"
    ],
    "method": "Independent exact SymPy reconstruction in this session; the local commit 0797ff0d was not available from the remote repository.",
    "matrix_convention": "Repository cochain convention: D0_cochain is 192x64; the vertex-edge boundary matrix used in T006/T007 is D0_boundary = D0_cochain^T, 64x192.",
    "saturation_argument": "Z1 is the kernel of the integer boundary map Z^192 -> Z^64, hence saturated; the fundamental-cycle matrix identifies Z^129 with Z1. K_Z is the kernel of the rational mode map Z^129 -> Q^5, hence saturated. Therefore L=K_Z*C is saturated in Z^192."
  }
}

`````


## `audits/T148_ORIGINAL_Q6_PLAQUETTE_CURVATURE_2026-12-23.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/T148_ORIGINAL_Q6_PLAQUETTE_CURVATURE_2026-12-23.json · Blob SHA: `d77f7908becd85ec11227b41e4e3b79c3bf6f192`

`````json
{
  "status": "ORIGINAL_ARCHIVE_Q6_PLAQUETTE_CURVATURE_MEASURED",
  "workflow_run_id": 51362442420,
  "source": "data/psu_fibre_connection_matrices.npz",
  "flat_tolerance": 1e-10,
  "face_count": 240,
  "SO3_rotation_angle_radians": {
    "flat_count": 24,
    "min": 1.6730591099963093e-16,
    "median": 0.4737621441612968,
    "mean": 0.6692474379429243,
    "max": 3.0209126547104455,
    "rms": 1.0062929279515103
  },
  "SU2_lift_angle_radians": {
    "flat_count": 24,
    "min": 0.0,
    "median": 0.23688107208064818,
    "mean": 0.36987954241038196,
    "max": 2.275912795573293,
    "rms": 0.6032543411557643
  },
  "SU2_projective_rotation_angle_radians": {
    "flat_count": 24,
    "min": 0.0,
    "median": 0.23688107208064818,
    "mean": 0.33462371897146215,
    "max": 1.5104563273552227,
    "rms": 0.5031464639757551
  },
  "central_SU2_minus_identity_count": 0,
  "antitwin_face_holonomy": {
    "SO3_matrix_max_frobenius_residual": 0.0,
    "SU2_matrix_direct_max_frobenius_residual": 0.0,
    "SO3_angle_max_difference": 0.0,
    "SU2_lift_angle_max_difference": 0.0
  },
  "SO3_SU2_double_cover_angle_relation_max_residual": 8.881784197001252e-16,
  "checks": {
    "all_240_faces": true,
    "antitwin_SO3_equivariant": true,
    "antitwin_SU2_direct_equivariant": true,
    "double_cover_angle_relation": true
  },
  "checks_pass": true,
  "epistemic_status": "NUMERIC archive measurements; combinatorial face enumeration exact"
}

`````


## `audits/TETRAKTYS_FANO.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/TETRAKTYS_FANO.json · Blob SHA: `9d05ba78eed1e65905914d5bee3d53818197c8c8`

`````json
{
  "tetraktys_model": "T_4 triangular lattice, 10 points",
  "line_spectrum": {
    "2": 18,
    "3": 3,
    "4": 3
  },
  "num_distinct_lines": 24,
  "num_collinear_triples": 15,
  "exhaustive_7subsets": 120,
  "fano_7subsets_found": 0,
  "fano_examples": [],
  "best_7subset_score": 8,
  "best_7subset": {
    "S": [
      [
        0,
        0
      ],
      [
        0,
        1
      ],
      [
        0,
        2
      ],
      [
        0,
        3
      ],
      [
        1,
        0
      ],
      [
        2,
        0
      ],
      [
        3,
        0
      ]
    ],
    "triples": [
      [
        [
          0,
          0
        ],
        [
          0,
          1
        ],
        [
          0,
          2
        ]
      ],
      [
        [
          0,
          0
        ],
        [
          0,
          1
        ],
        [
          0,
          3
        ]
      ],
      [
        [
          0,
          0
        ],
        [
          0,
          2
        ],
        [
          0,
          3
        ]
      ],
      [
        [
          0,
          0
        ],
        [
          1,
          0
        ],
        [
          2,
          0
        ]
      ],
      [
        [
          0,
          0
        ],
        [
          1,
          0
        ],
        [
          3,
          0
        ]
      ],
      [
        [
          0,
          0
        ],
        [
          2,
          0
        ],
        [
          3,
          0
        ]
      ],
      [
        [
          0,
          1
        ],
        [
          0,
          2
        ],
        [
          0,
          3
        ]
      ],
      [
        [
          1,
          0
        ],
        [
          2,
          0
        ],
        [
          3,
          0
        ]
      ]
    ]
  },
  "fano_any_subset_size": [],
  "verdict": "NO 7-subset of the Tetraktys lattice realizes the Fano plane under lattice collinearity",
  "downstream_status": {
    "zeckendorf": "coding layer, independent of the geometry; needs an explicit state->integer map",
    "zernike": "optical mode basis; PR #1346 showed 7 modes is not a natural truncation",
    "leibniz": "d(ab)=a db + b da IS the product rule underlying the tensor decomposition C[T]^2 = (2*1+V6) (x) (2*1+V6): the 49 mixed sector is literally the Leibniz cross-term structure -- this link survives independent of the Tetraktys"
  },
  "fano_q6_hilbert_extension": {
    "audit_name": "Vesica-Tetraktys-Fano-Q6 Hilbert representation audit",
    "epistemic_status": {
      "T1_fano_incidence": "EXACT",
      "T2_three_qubit_operator_representation": "EXACT",
      "T3_two_fano_sectors_in_Q6": "EXACT",
      "vesica_to_tetraktys_geometric_derivation": "OPEN",
      "classical_T4_tetraktys_lattice_contains_fano": "REFUTED by existing exhaustive audit",
      "physical_interpretation_PSU_AntiTwin": "CONDITIONAL / OPEN"
    },
    "T1": {
      "status": "EXACT",
      "field": "F_2",
      "points_nonzero_vectors": [
        1,
        2,
        3,
        4,
        5,
        6,
        7
      ],
      "lines_as_xor_triples": [
        [
          1,
          2,
          3
        ],
        [
          1,
          4,
          5
        ],
        [
          1,
          6,
          7
        ],
        [
          2,
          4,
          6
        ],
        [
          2,
          5,
          7
        ],
        [
          3,
          4,
          7
        ],
        [
          3,
          5,
          6
        ]
      ],
      "point_count": 7,
      "line_count": 7,
      "points_per_line": 3,
      "lines_per_point": 3,
      "each_pair_on_exactly_one_line": true
    },
    "T2": {
      "status": "EXACT",
      "hilbert_space": "C^8 = (C^2) tensor 3",
      "operator_family": "P_x = tensor_j Z^(x_j), x in F_2^3",
      "operator_properties": [
        "Hermitian",
        "unitary",
        "pairwise commuting"
      ],
      "multiplication_law": "P_x P_y = P_(x+y)",
      "fano_line_identity": "P_a P_b P_(a+b) = I",
      "multiplication_checks": 64,
      "fano_line_product_checks": 7,
      "hilbert_schmidt_orthogonality_checks": 64,
      "hilbert_schmidt_rule": "Tr(P_x^* P_y) = 8 delta_(x,y)",
      "warning": "This is a commuting diagonal operator representation of the F_2^3 group law and Fano line triples; it is not ordinary complex projective collinearity."
    },
    "T3": {
      "status": "EXACT",
      "binary_label_space": "F_2^3 direct_sum F_2^3",
      "hilbert_space": "C^64 = (C^2) tensor 6",
      "partition": {
        "zero": 1,
        "left_fano_nonzero": 7,
        "right_fano_nonzero": 7,
        "mixed": 49
      },
      "partition_total": 64,
      "left_family": "P_(x,0) = Z^x tensor I^tensor3",
      "right_family": "P_(0,y) = I^tensor3 tensor Z^y",
      "cross_commutation_checks": 64,
      "left_fano_line_product_checks": 7,
      "right_fano_line_product_checks": 7,
      "full_diagonal_character_hs_checks": 4096,
      "full_family_hilbert_schmidt_rule": "Tr(P_(x,y)^* P_(x',y')) = 64 delta_(x,x') delta_(y,y')",
      "scope_warning": "The 64 operators span the diagonal algebra on C^64, not the full 4096-dimensional matrix algebra M_64(C). The 49 mixed labels are tensor-product/cross-sector labels, not a third Fano plane."
    },
    "interpretation_boundary": "T1-T3 prove finite algebraic/operator representations. They do not prove that Vesica geometry generates the Tetraktys, that the classical Tetraktys lattice contains Fano incidence, or that the construction is a physical model."
  },
  "fano_q6_gap_representation_bridge": {
    "status": "EXACT_FINITE_CHECKS_PASS",
    "GL3_2_order": 168,
    "direct_product_order": 28224,
    "fano_line_preservation_checks": 1176,
    "pauli_conjugation_identity": "U_A P_x U_A^-1 = P_(A^-T x)",
    "pauli_conjugation_exponent_checks": 10752,
    "q6_label_orbits": [
      1,
      7,
      7,
      49
    ],
    "mixed_sector_tensor_expansion": "(1 + A6_L) tensor (1 + A6_R) = 1 + A6_L + A6_R + (A6_L tensor A6_R)",
    "mixed_sector_dimensions": [
      1,
      6,
      6,
      36
    ],
    "full_permutation_module_profile": [
      1,
      1,
      1,
      1,
      6,
      6,
      6,
      6,
      36
    ],
    "orbit_constant_submodule_dimension": 4,
    "quotient_profile": [
      6,
      6,
      6,
      6,
      36
    ],
    "quotient_dimension": 60,
    "prior_gap_composition_factor_profile": {
      "dimension_3_absolute_simple_factors": 8,
      "dimension_9_absolute_simple_factors": 4,
      "total": 60
    },
    "interpretation": "The Pauli-character permutation module over C, reduced modulo 2 at the level of its permutation matrices, is the GAP permutation module R64. The 36D tensor block is the tensor product of the two 6D augmentation modules.",
    "limitations": [
      "This finite audit script does not rerun MeatAxe or verify the archived 36x36 intertwiner matrix equations.",
      "A fully self-contained, pinned GAP/MeatAxe replay bundle with all module constructors and source checksums remains open.",
      "No derivation from classical Vesica/Tetraktys geometry and no physical PSU/Anti-Twin claim is established."
    ],
    "replay": "python3 scripts/audits/q6_fano_pauli_gap_bridge.py",
    "nine_dimensional_tensor_identification": {
      "status": "RECORDED_GAP_HOM_ISOMORPHISM_CHECKS",
      "candidate_order": [
        "natL tensor natR",
        "natL tensor dualR",
        "dualL tensor natR",
        "dualL tensor dualR"
      ],
      "hom_dimension_matrix": [
        [
          0,
          0,
          0,
          1
        ],
        [
          0,
          1,
          0,
          0
        ],
        [
          0,
          0,
          1,
          0
        ],
        [
          1,
          0,
          0,
          0
        ]
      ],
      "isomorphism_checks": [
        [
          1,
          4,
          9,
          true
        ],
        [
          2,
          2,
          9,
          true
        ],
        [
          3,
          3,
          9,
          true
        ],
        [
          4,
          1,
          9,
          true
        ]
      ],
      "factor_identifications": [
        "dualL tensor dualR",
        "natL tensor dualR",
        "dualL tensor natR",
        "natL tensor natR"
      ],
      "interpretation": "All four 9D composition factors are absolutely irreducible and are matched to the four natural/dual tensor products. These are composition factors, not a semisimple direct-sum decomposition."
    }
  }
}

`````


## `audits/VESICA_TETRAKTYS_FANO_Q6_COMMUTATIVE.json`

Sorgente: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/VESICA_TETRAKTYS_FANO_Q6_COMMUTATIVE.json · Blob SHA: `de786b22fe2207d8a055233880aa271b9ae15da0`

`````json
{
  "claims_not_made": [
    "The Vesica canonically generates F_2^3.",
    "The classical Euclidean Tetraktys is a Fano plane.",
    "A geometric Vesica-to-Tetraktys map is established.",
    "The PSU/Anti-Twin physical interpretation is proved."
  ],
  "fano": {
    "lines": 7,
    "pairs_on_exactly_one_line": true,
    "points": 7,
    "three_lines_through_each_point": true
  },
  "q6": {
    "orbit_profile": {
      "left_only": 7,
      "mixed": 49,
      "right_only": 7,
      "zero_zero": 1
    },
    "partition": [
      1,
      7,
      7,
      49
    ],
    "states": 64
  },
  "schema": "VESICA_TETRAKTYS_FANO_Q6_COMMUTATIVE_AUDIT_v1",
  "status": {
    "classical_tetraktys_to_fano": "OBSTRUCTED",
    "fano_incidence": "EXACT",
    "fano_to_q6_product": "EXACT",
    "global_geometric_commutativity": "OPEN",
    "vesica_to_binary_completion": "CONDITIONAL"
  },
  "tetraktys": {
    "collinear_triples": 15,
    "fano_subsets_found": 0,
    "points": 10,
    "seven_subsets_checked": 120
  },
  "vesica_control": {
    "edges": 5,
    "graph": "K4-e",
    "vertices": 4
  }
}

`````
