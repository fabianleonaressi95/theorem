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
