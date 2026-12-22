from Task7 import is_strong_password

def test_cases():
    assert is_strong_password("M1nt#Leaf9") is True
    assert is_strong_password("M1#Leaf") is False
    assert is_strong_password("MintLeaf#") is False
    assert is_strong_password("m1nt#leaf9") is False
    assert is_strong_password("M1NT#LEAF9") is False
    assert is_strong_password("MintLeaf9") is False