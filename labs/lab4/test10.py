import pytest
from Task10 import divide_elements

def test_cases():
    assert divide_elements([15, 45, 75], 5) == pytest.approx([3.0, 9.0, 15.0])
    assert divide_elements([-12, 24, -36], -6) == pytest.approx([2.0, -4.0, 6.0])
    assert divide_elements([1.2, 3.6, 0.0], 0.4) == pytest.approx([3.0, 9.0, 0.0])

    with pytest.raises(ValueError):
        divide_elements([1, 2, 3], 0)