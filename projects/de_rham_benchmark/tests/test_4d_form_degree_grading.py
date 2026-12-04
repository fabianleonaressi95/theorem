import numpy as np

from ddr.feec_study import default_test_forms
from ddr.kforms import combos


def test_four_dimensional_test_forms_have_correct_degree_and_component_count():
    forms = default_test_forms(4)
    assert set(forms) == {0, 1, 2, 3, 4}
    for k, entries in forms.items():
        for name, form in entries:
            assert form.k == k, (name, form.k, k)
            x = np.full((7, 4), 0.37)
            values = form.eval(x)
            assert values.shape == (7, len(combos(4, k)))
            assert np.all(np.isfinite(values))


def test_four_dimensional_degree_three_forms_are_not_top_forms():
    forms = default_test_forms(4)
    for _, form in forms[3]:
        assert form.k == 3
        assert form.eval(np.full((2, 4), 0.2)).shape == (2, 4)
    for _, form in forms[4]:
        assert form.k == 4
        assert form.eval(np.full((2, 4), 0.2)).shape == (2, 1)
