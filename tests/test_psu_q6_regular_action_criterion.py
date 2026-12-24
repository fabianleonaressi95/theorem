from scripts.audit_psu_q6_regular_action_criterion import (
    LABELS,
    audit,
    complement,
    exchange_trigrams,
    orbit_partition,
    regular_word_images,
)
from itertools import product


def test_known_label_involutions_have_twenty_orbits():
    result = audit()
    assert result["label_group_order_CT"] == 4
    assert result["label_orbit_count_CT"] == 20
    assert result["label_orbit_sizes_CT"] == {2: 8, 4: 12}


def test_sheet_exchange_is_on_doubled_carrier_not_q6_labels():
    result = audit()
    assert result["doubled_state_count"] == 128
    assert result["doubled_group_order_JCT"] == 8
    assert result["doubled_orbit_count_JCT"] == 20


def test_complement_and_trigram_exchange_are_involutions_and_commute():
    for label in LABELS:
        assert complement(complement(label)) == label
        assert exchange_trigrams(exchange_trigrams(label)) == label
        assert complement(exchange_trigrams(label)) == exchange_trigrams(complement(label))


def test_regular_action_requires_64_distinct_word_images():
    cube = tuple(product((0, 1), repeat=6))
    flips = tuple(
        (lambda x, i=i: tuple(bit ^ (1 if j == i else 0)
                              for j, bit in enumerate(x)))
        for i in range(6)
    )
    images = regular_word_images((0, 0, 0, 0, 0, 0), flips)
    assert len(set(images)) == 64
    assert set(images) == set(cube)


def test_theorem_reference_model_is_regular_but_not_claimed_physical():
    result = audit()
    assert result["canonical_reference_group_order"] == 64
    assert result["canonical_reference_orbit_count"] == 1
    assert result["canonical_reference_distinct_word_images"] == 64
