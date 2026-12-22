import pytest
from Task9 import word_frequency

@pytest.fixture
def sample_texts():
    return {
        "mixed": "Fox, FOX! A fox ran past the fox.",
        "empty": "",
        "only_punct": "... ??? !!!",
    }

def test_cases(sample_texts):
    assert word_frequency(sample_texts["mixed"]) == {
        "fox": 4,
        "a": 1,
        "ran": 1,
        "past": 1,
        "the": 1,
    }
    assert word_frequency(sample_texts["empty"]) == {}
    assert word_frequency(sample_texts["only_punct"]) == {}