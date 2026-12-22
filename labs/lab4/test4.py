from Task4 import is_pangram

def test_cases():
    assert is_pangram("Sphinx of black quartz, judge my vow") is True
    assert is_pangram("Waltz, bad nymph, for quick jigs vex! 42") is True
    assert is_pangram("Sphinx of black arts, judge my vw") is False
    assert is_pangram("") is False
    assert is_pangram("98765, ??? ***") is False