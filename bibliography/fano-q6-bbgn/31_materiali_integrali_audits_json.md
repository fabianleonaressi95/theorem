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
